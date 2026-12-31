import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

KEY = ["customer_id", "as_of_date"]
CUT = pd.Timestamp("2025-01-01", tz="UTC")
BANDS = ["[0, 0.2]", "(0.2, 0.4]", "(0.4, 0.6]", "(0.6, 0.8]", "(0.8, 1]"]


def require_keys(frame):
    if frame[KEY].isna().any().any() or frame.duplicated(KEY).any():
        raise ValueError("customer and scoring instant must identify each row")
    if str(frame["as_of_date"].dt.tz) != "UTC":
        raise ValueError("use UTC scoring instants")


def split(model_df):
    require_keys(model_df)
    train = model_df.loc[model_df["as_of_date"] < CUT].copy()
    test = model_df.loc[model_df["as_of_date"] >= CUT].copy()
    if test.empty or not test["churned"].isin([0, 1]).all():
        raise ValueError("evaluation needs observed binary outcomes")
    return train, test


def score_holdout(model, test, predictors):
    # The fitted model receives only the predictors for these held-out keys.
    churn = list(model.classes_).index(1)
    scores = model.predict_proba(test[predictors])[:, churn]
    return test[KEY].assign(score=scores)


def align_scores(test, scores):
    require_keys(scores)
    if len(test) != len(scores):
        raise ValueError("score count differs from test population")
    if not scores["score"].between(0, 1).fillna(False).all():
        raise ValueError("scores must be finite probabilities")

    joined = test.merge(scores[KEY + ["score"]], on=KEY, how="outer",
                        validate="one_to_one", indicator=True)
    unmatched = joined.loc[joined["_merge"] != "both", KEY + ["_merge"]]
    if not unmatched.empty:
        raise ValueError(f"unmatched evaluation keys\n{unmatched.to_string(index=False)}")
    return joined.drop(columns="_merge")


def segment_bands(evaluation):
    bands = pd.cut(evaluation["score"], bins=[0, 0.2, 0.4, 0.6, 0.8, 1],
                   labels=BANDS, include_lowest=True)
    grouped = evaluation.assign(band=bands).groupby(
        ["segment", "band"], observed=True, dropna=False, as_index=False
    )
    report = grouped.agg(rate=("churned", "mean"), n=("churned", "size"))
    if report["n"].sum() != len(evaluation):
        raise ValueError("segment counts do not reconcile")
    return report


def monthly_auc(evaluation):
    months = evaluation["as_of_date"].dt.strftime("%Y-%m")
    rows = []
    for month, group in evaluation.groupby(months):
        positive = int(group["churned"].sum())
        negative = len(group) - positive
        if positive and negative:
            auc = roc_auc_score(group["churned"], group["score"])
            reason = "both classes"
        else:
            auc = np.nan
            reason = "no positives" if not positive else "no negatives"
        rows.append({"month": month, "n": len(group), "positive": positive,
                     "negative": negative, "auc": auc, "reason": reason})
    report = pd.DataFrame(rows)
    if report["n"].sum() != len(evaluation):
        raise ValueError("monthly counts do not reconcile")
    return report


# Frozen scores let us exercise the boundaries without fitting a model.
model_df = pd.DataFrame([
    (10, "2024-12-31T23:59:59Z", "A", 0),
    (11, "2025-01-01T00:00:00Z", "A", 0),
    (12, "2025-01-15T00:00:00Z", "A", 1),
    (13, "2025-01-31T00:00:00Z", None, 1),
    (14, "2025-02-01T00:00:00Z", "A", 1),
    (15, "2025-02-02T00:00:00Z", "B", 1),
    (16, "2025-02-10T00:00:00Z", "A", 1),
], columns=KEY + ["segment", "churned"])
scores = pd.DataFrame([
    (11, "2025-01-01T00:00:00Z", 0.0),
    (12, "2025-01-15T00:00:00Z", 0.2),
    (13, "2025-01-31T00:00:00Z", 0.4),
    (14, "2025-02-01T00:00:00Z", 0.6),
    (15, "2025-02-02T00:00:00Z", 0.8),
    (16, "2025-02-10T00:00:00Z", 1.0),
], columns=KEY + ["score"])
for frame in (model_df, scores):
    frame["as_of_date"] = pd.to_datetime(frame["as_of_date"], utc=True)

train, test = split(model_df)
evaluation = align_scores(test, scores)
bands = segment_bands(evaluation)
months = monthly_auc(evaluation)
print(bands.to_string(index=False, na_rep="missing"))
print(months.to_string(index=False, na_rep="undefined"))


# Verification
assert train["customer_id"].tolist() == [10]
assert test["customer_id"].tolist() == [11, 12, 13, 14, 15, 16]
assert test.loc[test["customer_id"] == 11, "as_of_date"].item() == CUT
assert bands.set_index("band")["n"].to_dict() == dict(zip(BANDS, [2, 1, 1, 1, 1]))
assert bands.loc[bands["segment"].isna(), "n"].item() == 1
assert bands.loc[bands["band"] == BANDS[0], "rate"].item() == 0.5
assert months[["positive", "negative"]].values.tolist() == [[2, 1], [3, 0]]
assert months["auc"].iloc[0] == 1 and np.isnan(months["auc"].iloc[1])
assert months["reason"].tolist() == ["both classes", "no negatives"]

from sklearn.linear_model import LogisticRegression

# Independent fit for checking keyed prediction, outside the frozen fixture.
history = pd.DataFrame({"orders": [1, 2, 3, 4], "churned": [0, 0, 1, 1]})
model = LogisticRegression().fit(history[["orders"]], history["churned"])
held_out = test.assign(orders=[2, 3, 1, 4, 1, 2])
predictions = score_holdout(model, held_out, ["orders"])
reversed_rows = score_holdout(model, held_out.iloc[::-1], ["orders"])
pd.testing.assert_frame_equal(
    align_scores(held_out, predictions), align_scores(held_out, reversed_rows)
)
assert predictions.loc[predictions["customer_id"] == 14, "score"].item() > 0.5
assert predictions.loc[predictions["customer_id"] == 13, "score"].item() < 0.5

for population, predictions in ((test.iloc[::-1], scores), (test, scores.iloc[::-1])):
    pd.testing.assert_frame_equal(align_scores(population, predictions), evaluation)
shifted = scores.copy()
shifted.loc[shifted["customer_id"] == 12, "score"] = 0.21
changed = segment_bands(align_scores(test, shifted))
assert changed.loc[changed["band"] == BANDS[0], "n"].item() == 1
assert changed.loc[changed["band"] == BANDS[1], "n"].sum() == 2
assert changed["n"].sum() == len(test)
print("After 0.20 to 0.21")
print(changed.to_string(index=False, na_rep="missing"))

negatives = evaluation.assign(churned=0)
assert monthly_auc(negatives)["reason"].eq("no positives").all()
assert monthly_auc(negatives)["auc"].isna().all()
tie = evaluation.copy()
tie.loc[tie["customer_id"] == 11, "score"] = 0.2
# One tied pair and one correctly ranked pair give (0.5 + 1) / 2.
assert monthly_auc(tie).loc[0, "auc"] == 0.75

for invalid in (
    scores.iloc[:-1], scores.assign(customer_id=99),
    scores.assign(customer_id=None), scores.assign(as_of_date=pd.NaT),
    scores.assign(as_of_date=scores["as_of_date"] + pd.Timedelta(days=1)),
    scores.assign(score=np.nan), scores.assign(score=np.inf),
    scores.assign(score=-0.1), scores.assign(score=1.1),
):
    try:
        align_scores(test, invalid)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid score population accepted")

wrong_key = scores.copy()
wrong_key.loc[wrong_key["customer_id"] == 11, "customer_id"] = 99
try:
    align_scores(test, wrong_key)
except ValueError as exc:
    assert "unmatched evaluation keys" in str(exc)
else:
    raise AssertionError("same-length key mismatch accepted")

for invalid in (model_df.assign(customer_id=None), pd.concat([model_df, model_df])):
    try:
        split(invalid)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid observation keys accepted")
