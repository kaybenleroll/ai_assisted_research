import os
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from textwrap import fill

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LogisticRegression

KEY = ["customer_id", "feature_month"]
PREDICTORS = ["orders", "revenue"]
CHURN = 1
SCORE_DATE = pd.Timestamp("2025-03-01", tz="UTC")
SCORING_MONTH = SCORE_DATE - pd.offsets.MonthBegin(1)
TRAINING_MONTH = pd.Timestamp("2024-12-01", tz="UTC")


def example_inputs():
    # A missing outcome means the next month has yet to unfold.
    customers = pd.DataFrame([
        (1, "2024-12-01", "A", 0),
        (2, "2024-12-01", "A", 1),
        (3, "2024-12-01", "A", 0),
        (4, "2024-12-01", "A", 1),
        (5, "2025-02-01", "A", None),
        (6, "2025-02-01", "A", None),
        (7, "2024-12-01", "B", 0),
        (8, "2025-02-01", "B", None),
    ], columns=KEY + ["segment", "churned"])
    customers["feature_month"] = pd.to_datetime(customers["feature_month"], utc=True)

    # Each record carries the customer's ID, UTC date and amount in currency units.
    txns = pd.DataFrame([
        (1, "2024-12-01", 10.0),
        (2, "2024-12-01", 30.0),
        (3, "2024-12-01", 20.0),
        (4, "2024-12-01", 40.0),
        (5, "2025-02-01", 15.0),
        (6, "2025-02-01", 35.0),
        (7, "2024-12-01", 12.0),
        (8, "2025-02-01", 22.0),
    ], columns=["customer_id", "txn_date", "amount"])
    txns["txn_date"] = pd.to_datetime(txns["txn_date"], utc=True)
    return customers, txns


def aggregate_transactions(txns):
    if txns[["customer_id", "txn_date", "amount"]].isna().any().any():
        raise ValueError("missing transaction ID, date or amount")

    month = pd.to_datetime(txns["txn_date"].dt.strftime("%Y-%m-01"), utc=True)
    dated = txns.assign(feature_month=month)
    if dated.duplicated(KEY).any():
        raise ValueError("expected one transaction per customer-month")

    return (
        dated.groupby(KEY, as_index=False)
        .agg(orders=("amount", "size"), revenue=("amount", "sum"),
             avg_basket=("amount", "mean"))
    )


def prepare(customers, txns):
    if customers[KEY + ["segment"]].isna().any().any():
        raise ValueError("missing customer ID, feature month or segment")
    if customers.duplicated(KEY).any():
        raise ValueError("duplicate customer-month")

    features = aggregate_transactions(txns)
    joined = customers.merge(features, on=KEY, how="outer",
                             validate="one_to_one", indicator=True)
    unmatched = joined.loc[joined["_merge"] != "both", KEY + ["_merge"]]
    if not unmatched.empty:
        raise ValueError(f"unmatched customer-months\n{unmatched.to_string(index=False)}")

    # The fixture admits just two feature windows, each with a distinct job.
    rows = joined.drop(columns="_merge")
    train = rows.loc[rows["feature_month"] == TRAINING_MONTH].copy()
    scoring = rows.loc[rows["feature_month"] == SCORING_MONTH].drop(columns="churned")
    if len(train) + len(scoring) != len(rows) or scoring.empty:
        raise ValueError("expected December training and February scoring rows")
    if not train["churned"].isin([0, CHURN]).all():
        raise ValueError("training requires observed binary outcomes")
    return train, scoring


def score_segment(train, scoring):
    if train["churned"].nunique() != 2:
        raise ValueError("training needs both outcome classes")

    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(train[PREDICTORS], train["churned"])
    positive = list(model.classes_).index(CHURN)
    risk = model.predict_proba(scoring[PREDICTORS])[:, positive]
    return scoring.assign(churn_risk=risk)


def run_tasks(train, scoring):
    # Keep the identity in the parent even when a worker raises.
    outcomes = {}
    with ProcessPoolExecutor(max_workers=2) as pool:
        pending = {}
        for segment, group in scoring.groupby("segment"):
            task_id = f"{SCORE_DATE.date()}/{segment}"
            training = train.loc[train["segment"] == segment]
            try:
                future = pool.submit(score_segment, training, group)
            except Exception as exc:
                outcomes[task_id] = (None, f"{type(exc).__name__}: {exc}")
            else:
                pending[future] = task_id

        for future in as_completed(pending):
            task_id = pending[future]
            try:
                outcomes[task_id] = (future.result(), None)
            except Exception as exc:
                outcomes[task_id] = (None, f"{type(exc).__name__}: {exc}")
    return outcomes


def report(outcomes, eligible, output):
    failed = []
    successful = []
    for task_id, (result, error) in sorted(outcomes.items()):
        if error is None:
            successful.append(result)
            print(task_id, "scored", len(result))
        else:
            failed.append(task_id)
            print(task_id, "failed", error)
    if not successful:
        raise RuntimeError("no segment was scored")

    scored = pd.concat(successful, ignore_index=True)
    monthly_kpi = (
        scored.groupby("feature_month", as_index=False)
        .agg(mean_risk=("churn_risk", "mean"), customers=("customer_id", "size"))
    )
    disclosure = (f"Scored {len(scored)} of {eligible} eligible customer-month rows. "
                  f"Failed tasks: {', '.join(failed) or 'none'}.")
    print(monthly_kpi.to_string(index=False))
    print(disclosure)

    labels = monthly_kpi["feature_month"].dt.strftime("%Y-%m")
    ax = monthly_kpi.assign(feature_month=labels).plot(
        x="feature_month", y="mean_risk", marker="o", legend=False, rot=0
    )
    ax.set(title=f"Predicted March churn risk on {SCORE_DATE.date()}",
           xlabel="Feature month", ylabel="Mean risk among scored customers", ylim=(0, 1))
    ax.figure.text(0.02, 0.02, fill(disclosure, width=75), fontsize=9)
    ax.figure.tight_layout(rect=(0, 0.12, 1, 1))
    ax.figure.savefig(output)
    plt.close(ax.figure)
    return scored, monthly_kpi, disclosure


def main():
    customers, txns = example_inputs()
    train, scoring = prepare(customers, txns)
    outcomes = run_tasks(train, scoring)
    output = Path(os.environ.get("EXAMPLE_OUT", ".")) / "retention-risk.png"
    return report(outcomes, len(scoring), output)


if __name__ == "__main__":
    baseline = main()


# Verification

def verify(baseline):
    scored, kpi, disclosure = baseline
    customers, txns = example_inputs()
    train, scoring = prepare(customers, txns)
    assert train.groupby("segment").size().to_dict() == {"A": 4, "B": 1}
    assert set(scoring["customer_id"]) == {5, 6, 8}
    assert "churned" not in scoring
    assert set(scored["customer_id"]) == {5, 6}
    assert kpi["customers"].item() == 2
    assert abs(kpi["mean_risk"].item() - 0.5) < 1e-5
    assert "Scored 2 of 3" in disclosure and "2025-03-01/B" in disclosure
    folder = Path(os.environ["EXAMPLE_OUT"])
    assert (folder / "retention-risk.png").stat().st_size > 0

    for changed_customers, changed_txns in (
        (customers.iloc[::-1], txns),
        (customers, txns.iloc[::-1]),
        (customers.assign(churned=customers["churned"].fillna(1)), txns),
    ):
        new_train, new_scoring = prepare(changed_customers, changed_txns)
        pd.testing.assert_frame_equal(new_train, train)
        pd.testing.assert_frame_equal(new_scoring, scoring)

    increased = txns.copy()
    increased.loc[increased["customer_id"] == 5, "amount"] = 30.0
    new_train, new_scoring = prepare(customers, increased)
    pd.testing.assert_frame_equal(new_train, train)
    changed = run_tasks(new_train, new_scoring)
    assert changed["2025-03-01/B"][1] == "ValueError: training needs both outcome classes"
    risk = changed["2025-03-01/A"][0].set_index("customer_id")["churn_risk"]
    original = scored.set_index("customer_id")["churn_risk"]
    assert risk[5] > original[5] and risk[6] == original[6]
    print("Customer 5 risk", original[5], "to", risk[5], "new mean", risk.mean())

    moved = txns.copy()
    moved.loc[moved["customer_id"] == 5, "txn_date"] = SCORE_DATE - pd.Timedelta(days=1)
    pd.testing.assert_frame_equal(prepare(customers, moved)[1], scoring)
    moved.loc[moved["customer_id"] == 5, "txn_date"] = SCORE_DATE

    for bad_customers, bad_txns, message in (
        (customers, moved, "unmatched"),
        (customers.iloc[:-1], txns, "unmatched"),
        (customers, txns.iloc[:-1], "unmatched"),
        (pd.concat([customers, customers.iloc[:1]]), txns, "duplicate"),
        (customers, pd.concat([txns, txns.iloc[:1]]), "one transaction"),
        (customers.assign(customer_id=None), txns.assign(customer_id=None), "missing"),
        (customers.assign(segment=None), txns, "missing"),
        (customers, txns.assign(amount=None), "missing"),
        (customers, txns.assign(txn_date=None), "missing"),
        (customers.assign(churned=None), txns, "binary outcomes"),
    ):
        try:
            prepare(bad_customers, bad_txns)
        except ValueError as exc:
            assert message in str(exc)
        else:
            raise AssertionError(f"accepted invalid inputs: {message}")

    all_failed = run_tasks(train.assign(churned=0), scoring)
    assert set(all_failed) == {"2025-03-01/A", "2025-03-01/B"}
    assert all(result is None for result, error in all_failed.values())
    output = folder / "all-failed.png"
    try:
        report(all_failed, len(scoring), output)
    except RuntimeError as exc:
        assert str(exc) == "no segment was scored"
    else:
        raise AssertionError("all-fail report accepted")
    assert not output.exists()


if __name__ == "__main__" and "EXAMPLE_OUT" in os.environ:
    verify(baseline)
