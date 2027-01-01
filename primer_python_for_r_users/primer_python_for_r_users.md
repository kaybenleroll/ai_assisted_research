# Python for Expert R Users: A Practical Migration Primer

## How to Use This Primer

This primer is written for experienced R users, especially people who already think in tidyverse verbs, purrr composition, and furrr execution plans. If that is your background, you do not need a generic beginner tutorial. You need a translation guide that respects what you already know, highlights where Python behaves differently, and gives you realistic patterns you can use in production.

You can read this document linearly, but many people use it by chapter:

- If you are struggling with day-to-day wrangling translation, start with the wrangling chapter.
- If your biggest fear is losing your functional coding style, read the functional chapter first.
- If your current bottleneck is parallel execution, go straight to the multicore chapter.
- If your anxiety centres on charting quality, the visualisation chapter is where you should spend time.

Read each chapter as a decision aid, not a syntax catalogue: preserve the analytical contract, identify where Python defaults differ, and choose the simplest implementation that remains testable and operable.

### Migration Philosophy: Keep Your Standards, Change Your Surface Area

The most common mistake in R-to-Python migration is treating it as a literal syntax conversion project. The temptation is understandable: find the Python equivalent of each R function, port line by line, and call it done. In practice, that usually produces code that feels awkward, is hard to maintain, and does not feel native in either ecosystem.

A better framing is this: keep your standards and migrate your surface area.

Your standards include:

- clear, auditable transformation logic
- predictable missing-data behaviour
- composable functional abstractions
<!-- vale House.Filler = NO -->
- robust execution with explicit error handling
<!-- vale House.Filler = YES -->
- communication-quality visual output
- reproducibility across machines and teammates

These are not style preferences. They are system-level quality properties. Teams that preserve these properties during migration usually ship faster and with fewer incidents, even if the first Python version looks more verbose than the original R version. Teams that optimise mostly for quick translation often get a short-term speed boost followed by slow, expensive cleanup when implicit assumptions begin to fail in production.

Those standards transfer directly to Python. What changes is the shape of the tooling and the places where explicitness is expected.

This primer covers the migration decisions that most affect analytical work: data frames and missing values, functional composition, parallel execution, statistical models, visualisation, performance, reliability, and team delivery. It assumes that you already know R syntax and core tidyverse, purrr, and furrr ideas. It does not teach Python from first principles, survey every package, or replace package documentation and statistical texts. Use the examples as durable patterns and decision tests, not as a promise of one-to-one API equivalence.

*Primary-source checks for this revision covered the retention, modelling, and evaluation examples. The executable fixtures and their limits are identified in the text.*

### Why Python Feels Different Even When Capability Is Similar

R with tidyverse gives you an unusually coherent grammar. The verbs feel unified, naming is consistent, and data-first pipelines are strongly reinforced by community style. Python gives you extraordinary breadth and depth, but less stylistic centralisation. Instead of one dominant grammar layer, you often compose specialised tools.

That can feel fragmented at first. Over time, most advanced users discover it can be a strength. You can work at a high abstraction level for speed, then drop to lower-level APIs when you need control. The trade-off is that you must make more explicit decisions earlier.

### A Practical Default Stack for Experienced R Users

If you want a stable migration baseline, this stack works well for most analytics teams:

- pandas for default table workflows
- polars as a performance-oriented alternative when needed
- numpy for numeric primitives
- seaborn plus matplotlib for most static charts
- plotnine when grammar continuity with ggplot2 is strategically useful
- altair for interaction-first browser outputs
- scikit-learn and statsmodels for modelling pipelines
- concurrent.futures as a first-line parallel primitive

Do not treat this as a law. Treat it as a starting point with good operational ergonomics.

Choose a stack that is easy to run, debug, review, and operate during an incident.

## Python and R Differ in Core Defaults

Many migration frustrations are not about missing features. They are about default assumptions. This section covers the defaults that most often surprise expert R users.

### Object Identity, Mutation, and Copy Boundaries

In tidyverse workflows, users often experience pipelines as value-like transformations. Python makes object identity and mutation more visible much earlier. Two names can reference the same object; mutation through one name affects the other.

That is powerful when intentional and dangerous when accidental. For table workflows, explicit copy boundaries are one of the highest-value habits you can adopt.

```python
active = df.loc[df["status"] == "active", ["id", "value"]].copy()
active["value_norm"] = active["value"] / active["value"].max()
```

The `.copy()` call is not only for technical correctness. It is also documentation. It says, "this branch is intentionally independent". That simple signal prevents many subtle bugs.

### Missing Data Semantics: NA vs NaN, None, and Nullable `dtypes`

R users are used to a coherent `NA` story. Python historically had multiple null-like values (`None`, `NaN`) and now has improved consistency through nullable dtypes. If you ignore this topic, you will eventually get surprising behaviour in joins, groupby operations, and type coercion.

A good baseline policy is:

- adopt nullable dtypes where nulls are expected
- centralise missing-value handling rules
- avoid direct equality checks for null logic

```python
df = df.astype({
    "customer_id": "Int64",
    "segment": "string",
    "is_active": "boolean",
})
missing = df["segment"].isna()
```

The earlier you standardise this, the less cleanup you do later.

### Index Behaviour and Output Shapes

Tibbles de-emphasise row names. Pandas makes index state central. This is useful, but it creates output-shape surprises if you are not watching carefully.

When translating dplyr pipelines, a reliable pattern is to keep keys as explicit columns and opt out of index-heavy outputs unless needed:

```python
summary = (
    df.groupby(["region", "quarter"], as_index=False)
      .agg(revenue=("revenue", "sum"), customers=("customer_id", "nunique"))
)
```

This yields table-shaped outputs that are easier to reason about and easier to merge into downstream steps.

### Selection and Assignment Are More Explicit in Python

Tidyselect is compact and expressive. Python selection with `.loc` and `.iloc` is usually more explicit. Many migrating users perceive this as verbosity. In mature codebases, that explicitness usually pays for itself in readability and debuggability.

```python
mask = (df["status"] == "active") & (df["score"] > 0)
df.loc[mask, "score_z"] = (
    (df.loc[mask, "score"] - df.loc[mask, "score"].mean()) /
    df.loc[mask, "score"].std()
)
```

The intent is visible on the surface: row condition, target column, transformation.

### Joins and Validation Contracts

One underused Python feature that R users often appreciate once they discover it is join validation.

```python
enriched = orders.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one",
)
```

If cardinality assumptions are wrong, the merge fails early instead of silently multiplying rows. This is exactly the kind of operational guard that helps migration projects avoid long debugging loops.

### Strings, Paths, and I/O Pragmatics

In Python, path and I/O handling is usually more explicit than in readr-first workflows. Explicitness here is good. It reduces ambiguity and improves portability.

```python
from pathlib import Path

base = Path("data")
raw = pd.read_csv(base / "transactions.csv", parse_dates=["txn_date"])
raw.to_parquet(base / "transactions.parquet", index=False)
```

Think of this style as "boring and durable". In production analytics, boring and durable wins.

## Translating Tidyverse Workflows in Practice

A translation table is useful, but workflow examples teach more. This chapter focuses on realistic side-by-side patterns.

As you read these examples, resist the urge to score them by line count alone. Some Python equivalents are longer, but they often expose assumptions that were implicit in the R version. That explicitness improves testability and incident response. A good migration mindset is to ask, for each translation: does this version make null handling, shape behaviour, and join assumptions easier to verify?

### Example 1: Grouped Summary With Explicit Null Policy

**R:**

```r
summary_tbl <- sales %>%
  mutate(across(c(region, quarter), ~ replace(.x, is.na(.x), NA))) %>%
  group_by(region, quarter) %>%
  summarise(
    revenue = sum(revenue, na.rm = TRUE),
    margin = mean(margin, na.rm = TRUE),
    customers = n_distinct(replace(customer_id, is.na(customer_id), NA)),
    .groups = "drop"
  )
```

**Python:**

```python
summary_tbl = (
    sales
    .groupby(["region", "quarter"], as_index=False, dropna=False)
    .agg(
        revenue=("revenue", "sum"),
        margin=("margin", "mean"),
        customers=("customer_id", lambda ids: ids.nunique(dropna=True) + int(ids.isna().any())),
    )
)
```

Discussion:

Both versions retain groups with missing keys and count a missing customer ID as one distinct value per group. The R expressions replace missing grouping keys and IDs, including numeric `NaN`, with `NA` before grouping and counting. The Python expression counts distinct nonmissing IDs and adds one when any are missing, so `None` and `NaN` also count together as one missing ID in object-typed columns. Without these explicit rules, R can distinguish `NA` from `NaN`; pandas drops missing group keys by default and `nunique()` excludes missing IDs by default. Both sums ignore missing revenue and both means ignore missing margin. Choose this policy deliberately; if a missing ID must not count as a customer, use `n_distinct(customer_id, na.rm = TRUE)` in R and `ids.nunique(dropna=True)` in Python.

For a check, use four rows with `region` values `a`, `a`, `a`, missing; `quarter` values all `Q1`; customer IDs `1`, missing, missing, `2` (in R use both `NA_real_` and `NaN`; in Python use both `None` and `NaN` in an object-typed ID column); revenue `10`, missing, missing, `20`; and margin `0.1`, `0.3`, missing, `0.5`. Both versions return an `a` group with revenue 10, margin 0.2 and two distinct IDs, and a missing-region group with revenue 20, margin 0.5 and one distinct ID. Counting a missing ID is a technical convention, not evidence of a known customer. Test the chosen convention against the R baseline and define what an all-missing group should mean for the downstream report.

### Example 2: `case_when` Style Feature Engineering

**R:**

```r
scored <- scored %>%
  mutate(
    risk_band = case_when(
      churn_risk >= 0.80 ~ "critical",
      churn_risk >= 0.50 ~ "high",
      churn_risk >= 0.20 ~ "moderate",
      TRUE ~ "low"
    )
  )
```

**Python:**

```python
conditions = [
    (scored["churn_risk"] >= 0.80).fillna(False).to_numpy(dtype=bool),
    (scored["churn_risk"] >= 0.50).fillna(False).to_numpy(dtype=bool),
    (scored["churn_risk"] >= 0.20).fillna(False).to_numpy(dtype=bool),
]
choices = ["critical", "high", "moderate"]

scored = scored.assign(risk_band=np.select(conditions, choices, default="low"))
```

Discussion:

Both examples classify missing risk as `low`: R falls through to `TRUE`, while Python fills missing conditions with false before converting nullable Boolean arrays for NumPy. For example, `0.7` and a missing value give `high` and `low`. This is a deliberate fallback, not an estimate of missing risk; use an explicit missing category or reject missing inputs if the analysis requires it. The condition arrays can also be inspected and tested independently.

### Example 3: Grouped Lag and Rolling Features

**R:**

```r
features <- txns %>%
  mutate(customer_id = replace(customer_id, is.na(customer_id), NA)) %>%
  group_by(customer_id) %>%
  arrange(txn_date, .by_group = TRUE) %>%
  mutate(
    revenue_lag1 = lag(revenue, 1),
    revenue_roll3 = slider::slide_dbl(revenue, mean, .before = 2, .complete = TRUE)
  ) %>%
  ungroup()
```

**Python:**

```python
features = txns.sort_values(["customer_id", "txn_date"], kind="stable").copy()
groups = features.groupby("customer_id", dropna=False, observed=True)["revenue"]
features["revenue_lag1"] = groups.shift(1)
features["revenue_roll3"] = groups.transform(
    lambda values: values.rolling(window=3, min_periods=3).mean()
)
```

Discussion:

Both versions treat missing customer IDs as one group, including mixed missing sentinels; this is a technical grouping convention, not proof those rows describe the same customer. For IDs `a`, missing, missing, missing, dates in ascending order and revenues `5`, `10`, `20`, `30`, the missing-ID lags are missing, `10`, `20`, and its three-row rolling mean is `20` only on the final row. Use nonmissing dates and a unique ordering key for ties when order matters. Both rolling means require three observations and return missing when any value in the window is missing; R `mean` does not remove missing values here. Pandas retains missing groups with `dropna=False`, and `observed=True` avoids creating unused categorical groups. Reset to a unique index first if the input index is duplicated; the transform returns results aligned to the sorted rows.

### Example 4: Pivot and Reshape Equivalents

**R:**

```r
wide <- long_tbl %>%
  pivot_wider(names_from = metric, values_from = value)

long2 <- wide %>%
  pivot_longer(cols = starts_with("kpi_"), names_to = "metric", values_to = "value")
```

**Python:**

```python
wide = long_tbl.pivot(index="id", columns="metric", values="value").reset_index()

long2 = wide.melt(
    id_vars=["id"],
    value_vars=[c for c in wide.columns if c.startswith("kpi_")],
    var_name="metric",
    value_name="value",
)
```

Discussion:

Reshaping in Python is straightforward but expects explicit column lists more often. Many teams wrap common reshape patterns in helper functions to reduce repetition.

### Example 5: Join With Diagnostics

R workflows often check row counts after joins. In Python, combine the merge with diagnostic columns.

```python
joined = left.merge(
    right,
    on="customer_id",
    how="left",
    validate="one_to_one",
    indicator=True,
)

coverage = joined["_merge"].value_counts(dropna=False)
```

Discussion:

This gives immediate visibility into matched and unmatched records and helps prevent silent data quality regressions.

### Example 6: Nested Data and List-Column Style Work

R users often use list-columns with nested frames and map operations. Python can do similar work with object columns and helper functions.

```python
def summarize_frame(frame):
    return {
        "n": len(frame),
        "avg": frame["value"].mean(),
        "sd": frame["value"].std(),
    }

nested["summary"] = nested["data"].map(summarize_frame)
```

Discussion:

This pattern is perfectly viable, but for large workloads, many teams prefer explicit dictionary-of-dataframes or grouped iteration for clarity.

## Functional Programming: Deep Translation From `purrr` to Python

For many advanced R users, this is the heart of the migration. You are not just translating one-liners. You are translating an entire way of structuring code.

That is why this chapter should be read as architecture guidance, not as a collection of isolated language tricks. The core goal is to preserve the compositional confidence you get from purrr while adopting Python patterns that remain clear under scale, refactoring, and team handoff. If a functional pattern is clever but hard to test or difficult for teammates to reason about, it is usually the wrong pattern for migration work.

### Mental Model Shift: One Curated Namespace vs Distributed Primitives

Purrr gives a very elegant curated namespace for map-style programming. Python gives equivalent power through distributed primitives: comprehensions, built-in functions, itertools, functools, and local utilities.

This can feel less elegant at first. The key insight is that Python expects you to compose your own small local functional vocabulary. Once you do that, ergonomics improve dramatically.

### Mapping Family Equivalents With Real Patterns

Basic map-like operations:

```python
values = [1, 2, 3, 4]
squared = [x * x for x in values]
```

`map2` style:

```python
a = [1, 2, 3]
b = [10, 20, 30]
out = [x + y for x, y in zip(a, b, strict=True)]
```

Python’s default `zip` stops at the shortest input, silently discarding the remainder. By contrast, purrr `map2` recycles a length-one input and otherwise requires compatible lengths. Here `strict=True` (Python 3.10+) enforces equal lengths and raises `ValueError` during iteration if they differ. If singleton recycling is intended, expand that input explicitly before strict pairing; do not assume `zip` performs it. For iterators with side effects, strict checking can discover a mismatch only after earlier pairs have already been consumed.

`pmap` style with dictionaries:

```python
rows = [
    {"x": 2, "y": 5},
    {"x": 3, "y": 7},
]
prod = [r["x"] * r["y"] for r in rows]
```

`reduce` and `accumulate`:

```python
from functools import reduce
from itertools import accumulate

vals = [1, 2, 3, 4]
total = reduce(lambda a, b: a + b, vals, 0)
running_total = list(accumulate(vals))
```

### Designing `possibly` and `safely` Equivalents Properly

A minimal wrapper is useful. A production wrapper is better. In production, capture context too.

```python
def safely_with_context(fn):
    def wrapped(*args, **kwargs):
        try:
            return {
                "ok": True,
                "result": fn(*args, **kwargs),
                "error": None,
                "args": args,
                "kwargs": kwargs,
            }
        except Exception as exc:
            return {
                "ok": False,
                "result": None,
                "error": str(exc),
                "args": args,
                "kwargs": kwargs,
            }
    return wrapped
```

This mirrors the spirit of purrr's safety helpers but adds operational details teams usually need when debugging distributed or batch failures.

### Closures as First-Class Architecture Tools

Closures are not only syntax tricks. They are a serious way to build configurable, testable behaviour.

Parameterizing transforms:

```python
def make_winsorizer(lower_q=0.01, upper_q=0.99):
    def transform(series):
        lo = series.quantile(lower_q)
        hi = series.quantile(upper_q)
        return series.clip(lower=lo, upper=hi)
    return transform

winsorize_2pct = make_winsorizer(0.02, 0.98)
df["revenue_clipped"] = winsorize_2pct(df["revenue"])
```

Stateful metric accumulator:

```python
def make_metric_tracker():
    state = {"calls": 0, "errors": 0}

    def record(ok=True):
        nonlocal state
        state["calls"] += 1
        if not ok:
            state["errors"] += 1
        return state.copy()

    return record

tracker = make_metric_tracker()
tracker(ok=True)
tracker(ok=False)
```

Discussion:

R users already use this style implicitly in function factories. In Python, the same pattern helps enforce explicit configuration and local state without global variables.

### Higher-Order Functions in Data Pipelines

Higher-order functions become especially useful when applying repeated but parameterized logic.

```python
def apply_to_columns(columns, fn):
    def wrapped(df):
        out = df.copy()
        for c in columns:
            out[c] = fn(out[c])
        return out
    return wrapped

standardize_num = apply_to_columns(["x1", "x2", "x3"], lambda s: (s - s.mean()) / s.std())
clean = standardize_num(raw)
```

This gives you composable building blocks similar in spirit to tidyverse pipelines with custom verbs.

### Decorators for Cross-Cutting Concerns

Decorators are how Python often handles cross-cutting concerns that would otherwise be copy-pasted.

Timing decorator:

```python
import time
from functools import wraps


def timed(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        t0 = time.perf_counter()
        out = fn(*args, **kwargs)
        dt = time.perf_counter() - t0
        print(f"{fn.__name__} took {dt:.3f}s")
        return out
    return wrapped
```

Use bounded retries for a read that is safe to repeat. Here the caller supplies the task ID on every attempt. Keep the attempt number separate so a subsequent failure still identifies the original task.

```python
import time
from functools import wraps


def retry(max_attempts=3, delay=0.5):
    if max_attempts < 1:
        raise ValueError("at least one attempt required")

    def deco(fn):
        @wraps(fn)
        def wrapped(task_id, *args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return fn(task_id, *args, **kwargs)
                except (TimeoutError, ConnectionError):
                    if attempt == max_attempts:
                        raise
                    print(task_id, "retry after attempt", attempt)
                    time.sleep(delay)
        return wrapped
    return deco
```

A deterministic input error propagates immediately. A timeout followed by success takes two attempts with one wait. There is no wait after the last failure. Do not retry a write unless you can guarantee that repeating it will not duplicate its effect.

These patterns help move exploratory notebook code into services that handle failures explicitly.

### Generators and Lazy Pipelines

Generators are a major memory and architecture tool in Python. They let you stream data through stages instead of materialising everything at once.

```python
def read_json_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)


def keep_active(records):
    for r in records:
        if r.get("status") == "active":
            yield r


def project_fields(records):
    for r in records:
        yield {"id": r.get("id"), "score": r.get("score")}

stream = project_fields(keep_active(read_json_lines("events.jsonl")))
```

Discussion:

If you come from tibble-first pipelines, this may initially feel lower-level. For large event streams, it is often exactly what you want.

### Context Managers and Resource Safety

Context managers make lifecycle boundaries explicit and safe.

```python
from contextlib import contextmanager


@contextmanager
def db_session(engine):
    conn = engine.connect()
    tx = conn.begin()
    try:
        yield conn
        tx.commit()
    except Exception:
        tx.rollback()
        raise
    finally:
        conn.close()
```

This style avoids leaked connections and partial writes. It is especially valuable in data engineering pipelines.

### Function Composition and Pipeline Builders

One reason purrr feels so productive is that it encourages a compositional style where each function does one clear thing and can be chained with confidence. Python can absolutely support this, but many teams do not codify it early enough.

A simple pattern is to define composable transformation functions and run them through an explicit pipeline executor.

```python
def drop_invalid_rows(df):
    return df.loc[df["customer_id"].notna()].copy()


def add_revenue_per_order(df):
    out = df.copy()
    out["rev_per_order"] = out["revenue"] / out["orders"].clip(lower=1)
    return out


def cap_extremes(df):
    out = df.copy()
    q01 = out["rev_per_order"].quantile(0.01)
    q99 = out["rev_per_order"].quantile(0.99)
    out["rev_per_order"] = out["rev_per_order"].clip(q01, q99)
    return out


def run_pipeline(df, steps):
    cur = df
    for step in steps:
        cur = step(cur)
    return cur


steps = [drop_invalid_rows, add_revenue_per_order, cap_extremes]
clean = run_pipeline(raw, steps)
```

The pipeline drops rows without a customer ID before calculating revenue per order. The denominator floor of one is an explicit convention for zero orders. The transformation preserves the original count. A true average over zero orders is undefined. In the two-row test below, both customers have revenue 10 and their order counts are zero and two. The output of `add_revenue_per_order` is 10 and 5. The final step, `cap_extremes`, clips those values to the first and 99th percentiles. Linear interpolation gives 9.95 and 5.05 in `clean`. The two order counts remain zero and two. This convention belongs to this transformation. The retention fixture requires one recorded order per key.

### Partial Application and Configurable Verb Families

In R, you may use closures and anonymous functions to specialise behaviour. In Python, `functools.partial` is often a clean way to produce configurable "verb families" without introducing framework complexity.

```python
from functools import partial


def winsorize(series, lower_q, upper_q):
    lo = series.quantile(lower_q)
    hi = series.quantile(upper_q)
    return series.clip(lower=lo, upper=hi)


winsorize_light = partial(winsorize, lower_q=0.01, upper_q=0.99)
winsorize_strict = partial(winsorize, lower_q=0.05, upper_q=0.95)
```

When teams adopt this style intentionally, you get reusable building blocks that remain easy to test and reason about.

### Testing Functional Units the Way You Test `dplyr` Verbs

One migration anti-pattern is writing larger, stateful Python functions and then struggling to test them. If you keep transformation functions small and mostly pure, tests become straightforward and mirror how many R users mentally validate pipelines.

```python
def test_add_revenue_per_order_handles_zero_orders():
    sample = pd.DataFrame([
        {"customer_id": 1, "orders": 0, "revenue": 10},
        {"customer_id": 2, "orders": 2, "revenue": 10},
    ])
    original = sample.copy()
    out = add_revenue_per_order(sample)
    assert out["rev_per_order"].tolist() == [10, 5]
    assert out["orders"].tolist() == [0, 2]
    pd.testing.assert_frame_equal(sample, original)
```

The deeper point is architectural: functional decomposition is not only style. It is the easiest path to reliable test coverage in production analytics code.

### Practical Functional Style Guidelines

Prefer pure functions for transformation logic where feasible, and push side effects to named boundaries such as I/O, logging, and persistence layers. Use closures for configuration and local state instead of scattering mutable globals through a codebase. Use decorators for cross-cutting concerns so behaviour stays consistent across call sites and does not degrade into wrapper copy-paste. When a helper appears in multiple workflows, promote it into a shared module with tests and a short docstring contract. The deeper pattern is consistency: functional style helps most when it is applied as a team-level operating language rather than as a personal preference.

## Multicore and Parallelism: A Deep `furrr-to-Python` Guide

This chapter is intentionally detailed because multicore behaviour is where many migrations either succeed brilliantly or become brittle.

Before diving into tools, anchor on one reality: parallelism is not a direct substitute for good workload design. It is a multiplier. If the underlying task boundary is clean and data movement is controlled, parallelism multiplies throughput. If boundaries are muddy and payloads are oversized, parallelism multiplies complexity and failure noise. Keep this framing in mind while reading every subsection below.

Use this sequence as your first-pass executor chooser:

1. Identify the dominant bottleneck. For CPU-bound work, vectorize first, then ask whether tasks are independent and heavy. On a standard GIL-enabled CPython build, start with `ProcessPoolExecutor` or `joblib` for Python-heavy tasks; benchmark threads when native code releases the GIL or you use a compatible free-threaded build.
2. For I/O-bound work, use `ThreadPoolExecutor` or `asyncio` when concurrency justifies it.
3. If memory is the constraint, use `dask` or a partition-by-file pipeline. If none of these constraints dominates, stay sequential and optimise the measured hotspots.
4. Add `ray` only when you need distributed, stateful orchestration. Otherwise keep the process-based design simple.

### Start With Workload Taxonomy

Before selecting tools, classify workload shape:

- CPU-bound numeric or model computation
- I/O-bound network or filesystem activity
- mixed workload with both heavy compute and external waits
- distributed stateful workflows

This classification determines execution model more than package preference.

In practice, most migration errors happen when a workflow is mislabeled here. A pipeline that appears CPU-bound may actually be dominated by serialisation and file I/O once you instrument it. A workflow that appears I/O-bound may include one expensive transformation that determines end-to-end runtime. Treat taxonomy as an empirical classification step, not a guess. Run a quick stage-level profile, then choose execution strategy.

### The GIL in Practical Terms

In the standard CPython build, the global interpreter lock (GIL) limits parallel execution of Python bytecode in threads. Thread pools work well for waiting-heavy tasks and can also parallelize native computation that releases the GIL. Process pools remain a useful baseline for independent, Python-heavy CPU tasks.

As of 7 October 2026, Python 3.14's [free-threaded build is officially supported but still optional](https://docs.python.org/3.14/whatsnew/3.14.html#free-threaded-python-is-officially-supported). With the GIL disabled, Python threads can run on multiple cores. Check dependency compatibility and benchmark your workload: an extension without free-threading support can re-enable the GIL, and shared mutable state still needs synchronisation. After importing your dependencies, use `sys._is_gil_enabled()` to check the running process; [Python's free-threading guide](https://docs.python.org/3.14/howto/free-threading-python.html) explains the build and runtime checks. Installing Python 3.14 alone does not remove the GIL.

### `ProcessPoolExecutor` as a Baseline

```python
from concurrent.futures import ProcessPoolExecutor


def heavy_transform(chunk):
    out = chunk.copy()
    out["score"] = out["x"] * out["y"]
    out["score2"] = out["score"] ** 0.5
    return out


if __name__ == "__main__":
    # Load df here in a script, then partition it for the workers.
    chunks = [g for _, g in df.groupby("segment")]
    with ProcessPoolExecutor(max_workers=8) as ex:
        parts = list(ex.map(heavy_transform, chunks, chunksize=2))
    result = pd.concat(parts, ignore_index=True)
```

Key details that matter in real code:

- Task functions must be top-level importable functions for process pools.
- Large object transfer is expensive; chunk size selection is a performance lever.
- Worker startup overhead can dominate tiny tasks.

Run process-pool examples from a script with importable worker functions. Keep data loading and pool startup under the `if __name__ == "__main__":` guard, including in the later examples; functions defined only in a notebook or interactive session are not a portable worker setup.

### `ThreadPoolExecutor` for I/O Bound Tasks

```python
from concurrent.futures import ThreadPoolExecutor


def fetch_json(url):
    return requests.get(url, timeout=20).json()


with ThreadPoolExecutor(max_workers=32) as ex:
    payloads = list(ex.map(fetch_json, urls))
```

Discussion:

For API harvesting, this pattern is often both faster and simpler than multiprocessing.

### `as_completed` for Control, Progress, and Partial Results

`map` is concise. `as_completed` gives more control for production behaviour.

```python
from concurrent.futures import ProcessPoolExecutor, as_completed
from tqdm.auto import tqdm


def safe_heavy_transform(task_id, chunk):
    try:
        return {"task_id": task_id, "ok": True, "data": heavy_transform(chunk)}
    except Exception as exc:
        return {"task_id": task_id, "ok": False, "error": str(exc)}


if __name__ == "__main__":
    # A single snapshot with nonmissing segment keys.
    results = []
    with ProcessPoolExecutor(max_workers=8) as ex:
        pending = {}
        for segment, chunk in df.groupby("segment"):
            try:
                future = ex.submit(safe_heavy_transform, segment, chunk)
            except Exception as exc:
                results.append({"task_id": segment, "ok": False, "error": str(exc)})
            else:
                pending[future] = segment
        for future in tqdm(as_completed(pending), total=len(pending)):
            try:
                results.append(future.result())
            except Exception as exc:
                results.append({"task_id": pending[future], "ok": False,
                                "error": str(exc)})
```

The parent keeps the future-to-segment mapping because a process failure can prevent the worker from returning its own record. If B fails, its ID survives even when A finishes first. Load `df` inside the main guard and validate the segment keys before grouping.

This allows:

- real-time progress
- partial completion handling
- explicit collection of failures

### Serialisation and Data Movement Costs

Multiprocessing speedups can collapse if each task ships large DataFrames between processes. This is one of the most common surprises for furrr users migrating to Python.

Mitigation strategies:

- pass task descriptors (IDs, file paths), not full objects
- partition data to files and parallelize by partition
- use memory-mapped arrays when appropriate
- benchmark granularity before increasing worker count

### Start Method Differences and Platform Behaviour

Python multiprocessing can use different start methods (`fork`, `spawn`, `forkserver`). In [Python 3.14](https://docs.python.org/3.14/library/multiprocessing.html#contexts-and-start-methods), the defaults changed:

- On eligible POSIX platforms such as Linux, the default is normally `forkserver`. From Python 3.14.9, if no writable temporary directory is available, the default is `spawn`; in Python 3.14.0–3.14.8, starting a forkserver process in that situation fails with `OSError`. A read-only container can still have a writable temporary mount: check the actual environment.
- macOS and Windows default to `spawn`.
- `fork` is no longer the default on any platform. Request it explicitly only when your application requires it; forking a multithreaded process is problematic.

For portable code, use patterns compatible with both `spawn` and `forkserver`:

- top-level functions
- import-safe module initialisation
- an `if __name__ == "__main__":` guard around data loading and pool startup
- picklable task arguments and results

Inspect `multiprocessing.get_start_method()` rather than inferring the method from the operating system alone. When you need an explicit choice, pass `mp_context=multiprocessing.get_context("spawn")` (or another supported method) to [`ProcessPoolExecutor`](https://docs.python.org/3.14/library/concurrent.futures.html#concurrent.futures.ProcessPoolExecutor); reusable libraries should let callers supply the context.

### `joblib`: Excellent Midpoint for Model Loops

```python
from joblib import Parallel, delayed


def fit_one(segment, seg_df):
    model = LogisticRegression(max_iter=200)
    x = seg_df[["x1", "x2"]]
    y = seg_df["y"]
    model.fit(x, y)
    return segment, model.coef_


coefs = dict(Parallel(n_jobs=8, backend="loky")(
    delayed(fit_one)(segment, group) for segment, group in df.groupby("segment")
))
```

joblib is often the fastest path from sequential loops to stable multicore behaviour in analytics code.

### `dask`: Scaling DataFrame Workloads

```python
import dask.dataframe as dd


ddf = dd.from_pandas(df, npartitions=24)
summary = (
    ddf.groupby("segment")
       .agg({"revenue": "mean", "orders": "sum"})
       .compute()
)
```

Dask is useful when:

- data does not fit comfortably in memory
- you need parallel execution graphs
- you want pandas-like API continuity

### `ray`: Distributed Stateful Orchestration

```python
import ray

ray.init()

@ray.remote
def score_partition(path):
    part = pd.read_parquet(path)
    return part.assign(score=part["x"] * part["y"])

futs = [score_partition.remote(p) for p in partition_paths]
parts = ray.get(futs)
out = pd.concat(parts, ignore_index=True)
```

Ray is valuable when workload complexity starts to resemble distributed systems, not only parallel loops.

### Async I/O vs Thread Pools

For high-concurrency network workloads, async I/O can outperform thread pools with lower overhead. For many analytics teams, thread pools are easier to maintain. Choose based on complexity tolerance and required concurrency.

Minimal async example:

```python
import asyncio
import httpx


async def fetch_one(client, url):
    r = await client.get(url, timeout=20)
    return r.json()


async def fetch_all(urls):
    async with httpx.AsyncClient() as client:
        tasks = [fetch_one(client, u) for u in urls]
        return await asyncio.gather(*tasks)
```

### Cancellation, Timeouts, and Failure Budgets

Production parallel systems need explicit failure policy:

- task-level timeout
- retry policy for transient failures
- global failure budget threshold
- cancellation policy when downstream usefulness drops

Example pattern:

```python
from concurrent.futures import TimeoutError

try:
    value = future.result(timeout=30)
except TimeoutError:
    # mark task timed out and continue or abort per policy
    pass
```

A timeout limits the caller’s wait; it does not stop the work. `future.cancel()` can cancel a pending call, but returns `False` once it is running or finished. A running task may still change external state after the timeout, and leaving an executor’s `with` block waits for its workers. Design side effects to be idempotent and signal long-running work to stop cooperatively, checking the signal at safe points. If a hard deadline is required, isolate work in a supervised process with an explicit termination and cleanup policy; account for partial writes and shared resources. See the [Python futures documentation](https://docs.python.org/3/library/concurrent.futures.html).

### Reproducibility in Parallel Contexts

Set deterministic seeds per task rather than relying on global random state.

```python
def task_seed(base_seed, task_idx):
    return base_seed + task_idx
```

Use this seed inside each worker for reproducible simulation or model initialisation.

### Parallel Benchmarking Methodology

When comparing strategies, benchmark with discipline:

1. Measure sequential baseline first.
2. Vary worker counts and chunk sizes.
3. Separate serialisation overhead from compute time.
4. Measure memory footprint and wall-clock time together.
5. Repeat runs to control variance.

This avoids false conclusions such as "parallel is slower" when the real issue is task granularity.

### Decision Framework You Can Apply Quickly

Start with sequential vectorized code and prove correctness first. Then move to process pools for CPU-heavy independent Python tasks on a GIL-enabled build, where each unit of work is large enough to amortise overhead. Benchmark threads for native code that releases the GIL or a compatible free-threaded build. Use thread pools or async for high-latency I/O where waiting dominates compute. Adopt joblib when the workflow is mostly model loops and you want straightforward ergonomics with stable defaults. Adopt dask when dataframe size or execution graph complexity pushes beyond comfortable single-process operation. Adopt ray when your problem stops looking like "parallel loops" and starts looking like distributed orchestration with persistent state and richer scheduling concerns.

The most useful habit is to write down the reason for each escalation. A one-sentence note such as "moved from sequential to process pool because stage X consumed 82% runtime and each partition takes >2s" creates accountability and helps future maintainers avoid accidental over-engineering.

This progression keeps complexity proportional to actual need.

### Advanced Multicore Pattern: Partition-by-File Instead of Partition-by-Object

A lot of process-pool disappointment comes from serialising large in-memory DataFrames into worker processes. Partition once to Parquet and parallelize by file path. That design usually transfers less data between processes and is easier to resume after failures.

```python
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd

INPUT_ROOT = Path("input").resolve()
OUTPUT_ROOT = Path("output").resolve()


def score_partition_file(relative_name):
    relative = Path(relative_name)
    if relative.is_absolute() or ".." in relative.parts or not relative.parts:
        raise ValueError("expected a relative partition path without '..'")
    if (INPUT_ROOT == OUTPUT_ROOT or INPUT_ROOT in OUTPUT_ROOT.parents
            or OUTPUT_ROOT in INPUT_ROOT.parents):
        raise ValueError("input and output roots must be separate")
    source = (INPUT_ROOT / relative).resolve(strict=True)
    destination = OUTPUT_ROOT / relative
    if destination.is_symlink() or destination.exists():
        raise FileExistsError(destination)
    if (not source.is_relative_to(INPUT_ROOT)
            or not destination.resolve().is_relative_to(OUTPUT_ROOT)):
        raise ValueError("partition path escapes its root")
    part = pd.read_parquet(source)
    part["score"] = part["x"] * part["y"]
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation refuses an existing file, including a hard link to an input.
    with destination.open("xb") as output:
        part.to_parquet(output, index=False)
    return destination


if __name__ == "__main__":
    input_paths = [p.relative_to(INPUT_ROOT) for p in INPUT_ROOT.rglob("*.parquet")]
    with ProcessPoolExecutor(max_workers=8) as ex:
        done_paths = list(ex.map(score_partition_file, input_paths, chunksize=4))
```

This mirrors how many mature distributed data systems work: push partitions through deterministic workers, persist outputs, and compose the final dataset afterwards. Install a Parquet engine such as `pyarrow` and run from a directory containing separate `input` and `output` roots. The relative paths preserve nested partitions; an existing destination causes a failure instead of an overwrite. Inspect and remove a partial output before retrying a failed write. These path checks assume the roots and their directories are not changed concurrently by an untrusted process; they are not a defence against filesystem races.

### Advanced Multicore Pattern: Two-Stage Pipelines

In real workloads, tasks are often mixed: a high-latency fetch stage and a CPU-heavy transform stage. A two-stage approach can outperform one generic executor.

```python
with ThreadPoolExecutor(max_workers=32) as io_pool:
    payloads = list(io_pool.map(fetch_json, urls))

chunks = materialize_chunks(payloads)
with ProcessPoolExecutor(max_workers=8) as cpu_pool:
    features = list(cpu_pool.map(extract_features, chunks, chunksize=2))
```

Why this is often better than one pool for everything:

- threads hide I/O latency efficiently
- processes exploit multicore CPU for heavy transforms
- failure behaviour is easier to localise by stage

### Advanced Multicore Pattern: Failure Bucketing and Retry Classes

Not all failures should be retried equally. Treating every exception as retryable leads to noisy and expensive pipelines.

```python
RETRYABLE = (TimeoutError, ConnectionError)


def run_task_with_policy(task_id, max_attempts=3):
    if max_attempts < 1:
        raise ValueError("at least one attempt required")

    for attempt in range(1, max_attempts + 1):
        try:
            value = do_task(task_id)
        except RETRYABLE as exc:
            if attempt < max_attempts:
                time.sleep(0.5 * attempt)
                continue
            return {"task_id": task_id, "ok": False, "payload": None,
                    "error": str(exc), "retry": True, "attempts": attempt}
        except Exception as exc:
            return {"task_id": task_id, "ok": False, "payload": None,
                    "error": str(exc), "retry": False, "attempts": attempt}
        return {"task_id": task_id, "ok": True, "payload": value,
                "error": None, "retry": False, "attempts": attempt}
```

Here `do_task` is a repeatable read and `time` is imported. The flag identifies a transient final failure for investigation. The attempt budget still applies. A successful retry keeps the original ID, reports the number of attempts and sets `retry=False`.

This lets you separate transient operational failures from deterministic logic/data failures and makes reruns much more efficient.

### Advanced Multicore Pattern: Instrumentation You Can Trust

For migration projects, performance claims should be evidence-based. Add lightweight instrumentation to every production parallel path:

- wall-clock runtime per stage
- task success and failure counts
- queue wait time if relevant
- bytes read and written per stage

Even simple CSV or JSONL run logs make postmortems dramatically faster and prevent debate about where runtime is actually going.

## Statistical Modelling in Python for R Users

For many R users, modelling is where migration confidence can either accelerate or stall. The good news is that Python has strong equivalents for both inference-first and prediction-first workflows. The key is understanding which stack maps to which R habit.

At a high level:

- if your current workflow looks like `lm()`, `glm()`, `summary()`, and coefficient interpretation, start with `statsmodels`
- if your workflow is primarily predictive and cross-validation-first, use `scikit-learn`
- if you want R-like formula notation in Python, use `statsmodels` formula API (built on `patsy`)

The migration risk in modelling is rarely that Python cannot fit the same model. The risk is that teams accidentally change split policy, null treatment, encoding choices, or threshold logic while focusing only on estimator syntax. Treat those surrounding decisions as first-class model components and parity becomes much more reliable.

If you are skimming this chapter under time pressure, use this route: start with the decision table below, jump to the `lm()` and `glm()` sections for formula parity, then read the validation and calibration sections before touching deployment.

### The Two Modelling Cultures in Python

R users often conflate "modelling" as one thing because base and tidy modelling workflows feel cohesive. In Python, there is a clearer split:

- `statsmodels` is inference-oriented: formula syntax, rich summaries, standard errors, hypothesis tests, confidence intervals
- `scikit-learn` is prediction-oriented: estimator API consistency, pipelines, preprocessing integration, model selection workflows

Neither is better in general. They are better for different intents.

### Not Everything Is `scikit-learn`: The Wider Modelling Ecosystem

This distinction is important enough to call out directly. Statistical modelling in Python is not all done through `scikit-learn`, and many teams get better outcomes when they choose libraries by modelling intent rather than by brand familiarity.

Use `scikit-learn` when your primary goal is prediction workflows: preprocessing pipelines, cross-validation, hyperparameter tuning, and consistent deployment interfaces. Use `statsmodels` when your primary goal is inference and interpretation: explicit formulas, standard errors, p-values, confidence intervals, and classical diagnostics.

Then layer in specialised libraries when the problem demands it. For Bayesian workflows, many teams use `PyMC` (or a Stan interface) to express hierarchical priors and full posterior uncertainty. For survival analysis, `lifelines` and `scikit-survival` cover common time-to-event patterns such as Cox models and competing-risk style workflows. For panel and econometric settings, `linearmodels` adds fixed-effects, random-effects, IV, and related estimators that are awkward to reproduce cleanly with generic ML tools.

The practical takeaway is simple: Python is an ecosystem, not one modelling package. `scikit-learn` is central for predictive engineering, but it is only one part of the modelling stack. If your work looks more like classical statistics or domain-specific inference, you should reach for the tool that preserves the right assumptions and diagnostics rather than forcing everything into one API.

Quick chooser by question type:

| Primary Question | First Library to Reach For | Why |
|---|---|---|
| "What is the estimated effect, and how certain are we?" | `statsmodels` | Built-in inference outputs: SEs, p-values, confidence intervals, diagnostics |
| "Which model predicts best on holdout data?" | `scikit-learn` | Pipeline-first CV, metrics, tuning, and production interfaces |
| "What is full uncertainty under hierarchical assumptions?" | `PyMC` (or Stan interface) | Posterior inference, priors, and hierarchical model structure |
| "What is time-to-event risk and hazard behaviour?" | `lifelines` or `scikit-survival` | Survival-specific estimators and evaluation tools |
| "How do we model panel/econometric structures?" | `linearmodels` | Fixed effects, random effects, IV, and panel-oriented estimators |

### `lm()` Equivalent: OLS With Formula Notation

**R:**

```r
fit <- lm(y ~ x1 + x2 + group, data = df)
summary(fit)
```

**Python (statsmodels):**

```python
import statsmodels.formula.api as smf

fit = smf.ols("y ~ x1 + x2 + C(group)", data=df).fit()
print(fit.summary())
```

Key notes for formula users:

- `C(group)` marks a categorical variable explicitly
- an intercept is included by default, similar to R
- `- 1` removes intercept just like in R formulas

Extracting tidy-like outputs:

```python
coef_tbl = (
    fit.params.rename("estimate")
    .to_frame()
    .join(fit.bse.rename("std_error"))
    .join(fit.pvalues.rename("p_value"))
    .join(fit.conf_int().rename(columns={0: "conf_low", 1: "conf_high"}))
)
```

That table is close to what many users expect from `broom::tidy()`.

### Formula Syntax Parity and Differences

Common formula translations:

- interaction: `x1 * x2` in both ecosystems
- pure interaction only: `x1:x2`
- remove intercept: `y ~ x1 + x2 - 1`
- transformed terms: `I(x ** 2)` in Python formulas

**R:**

```r
fit2 <- lm(y ~ x1 * x2 + poly(age, 2), data = df)
```

**Python:**

```python
fit2 = smf.ols("y ~ x1 * x2 + age + I(age ** 2)", data=df).fit()
```

Both formulas include an intercept, the linear and quadratic age terms, and the same interaction terms. R’s `poly(age, 2)` uses an orthogonal polynomial basis by default; the Python formula uses raw powers. With the same complete rows and a full-rank design, these bases span the same model space, so fitted values and predictions agree up to numerical precision, but their polynomial coefficients are not directly comparable. For directly comparable raw-power coefficients, use `poly(age, 2, raw = TRUE)` in R.

For new data, use the fitted model’s prediction method: `predict(fit2, newdata = new_df)` in R and `fit2.predict(new_df)` for the formula-fitted Python model. R retains the training basis for its orthogonal `poly` transformation; do not independently recompute `poly` on the new ages. If constructing design matrices manually, retain and reuse the training transformation and column order rather than fitting a new basis on prediction data.

If you need spline-style terms, `patsy` and related libraries can cover most of that territory, but syntax is less unified than the R spline ecosystem.

Two practical cautions are worth making explicit. First, formulas can silently drop rows with missing values in referenced columns, so parity checks should compare effective training row counts between R and Python fits. Second, category reference levels can differ if preprocessing steps reorder labels or coerce types differently. During migration reviews, include a short "design-matrix sanity" check that verifies number of rows, number of generated columns, and key term names before interpreting coefficient differences.

When formulas become too contorted, stop early and move part of feature engineering upstream into explicit dataframe transforms. That usually improves readability and debugging, especially for teams sharing models across analyst and engineering roles.

### `glm()` Equivalent: Binomial, Poisson, and Beyond

The binomial fits below use the same complete rows, with churn coded as 0 or 1. Treat `segment` as a factor in R and a categorical predictor in Python. Use the same reference level and treatment contrasts, and compare the design columns before comparing coefficients.

**R:**

```r
fit_glm <- glm(churned ~ orders + revenue + segment, data = df, family = binomial())
summary(fit_glm)
```

**Python:**

```python
import statsmodels.api as sm
import statsmodels.formula.api as smf

fit_glm = smf.glm(
    "churned ~ orders + revenue + C(segment)",
    data=df,
    family=sm.families.Binomial(),
).fit()

print(fit_glm.summary())
```

Poisson example:

```python
fit_pois = smf.glm(
    "claims ~ age + vehicle_power + C(region)",
    data=df,
    family=sm.families.Poisson(),
).fit()
```

The modelling ergonomics are very similar to R once you adopt formula syntax consistently.

### Offsets, Exposure, and Weights in GLM

Many applied modelling workflows in R rely on offsets/exposure terms (especially counts/rates). Python supports this too.

```python
fit_rate = smf.glm(
    "claims ~ age + C(region)",
    data=df,
    family=sm.families.Poisson(),
    exposure=df["policy_years"],
).fit()
```

Equivalent conceptual pattern to modelling rates rather than raw counts.

### Prediction Workflows and Probability Outputs

For inference models in `statsmodels`, prediction is direct:

```python
pred = fit_glm.get_prediction(new_df).summary_frame()
```

For prediction-focused workflows, `scikit-learn` often gives cleaner production ergonomics:

```python
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

num_cols = ["orders", "revenue"]
cat_cols = ["segment"]

pre = ColumnTransformer([
    ("num", "passthrough", num_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
])

clf = Pipeline([
    ("pre", pre),
    ("model", LogisticRegression(max_iter=500)),
])

clf.fit(train_df[num_cols + cat_cols], train_df["churned"])
churn = list(clf.classes_).index(1)
p = clf.predict_proba(test_df[num_cols + cat_cols])[:, churn]
```

This is where Python shines operationally: explicit preprocessing + model object + reproducible pipeline behaviour.

### Mixed Effects Models (`lmer`-style) in Python

If you rely on mixed models in R, `statsmodels` has a mixed linear model implementation.

**R:**

```r
# lme4
fit_mixed <- lmer(y ~ x1 + x2 + (1 | group_id), data = df)
```

**Python:**

```python
fit_mixed = smf.mixedlm("y ~ x1 + x2", data=df, groups=df["group_id"]).fit()
print(fit_mixed.summary())
```

Coverage is good for many common patterns, but ecosystem breadth differs from R's mixed-model tooling. It is worth validating complex random-effect structures carefully.

### Model Diagnostics and Residual Workflows

If you are used to diagnostic plotting in R, keep that discipline in Python.

```python
resid = fit.resid
fitted = fit.fittedvalues

ax = sns.scatterplot(x=fitted, y=resid)
ax.axhline(0.0, linestyle="--", alpha=0.6)
ax.set_title("Residuals vs Fitted")
```

You can pair this with heteroskedasticity-robust covariance estimation when needed:

```python
fit_robust = fit.get_robustcov_results(cov_type="HC3")
```

### Formula Notation in `scikit-learn` Workflows

`scikit-learn` does not use formula syntax natively, but you can still bridge formula-based design matrices when you need compatibility with R-style modelling specs.

```python
from patsy import dmatrices
from sklearn.linear_model import LinearRegression

y, X = dmatrices("y ~ x1 + x2 + C(group)", data=df, return_type="dataframe")
reg = LinearRegression().fit(X, y.values.ravel())
```

This gives formula-driven feature construction with sklearn estimator APIs.

### Practical Modelling Guidance for Migration Teams

1. Start inference-heavy porting with `statsmodels` formulas to minimise conceptual friction.
2. Keep categorical treatment explicit (`C(...)`) and document reference-level choices.
3. Build tidy-like coefficient tables early so analysts can review models in familiar form.
4. Move prediction and deployment-oriented models into sklearn pipelines once parity is verified.
5. Keep a shared model-validation checklist across R and Python implementations.

If you follow this flow, modelling migration becomes a controlled engineering process rather than an endless argument about package preferences.

### Model Validation Workflow: R Habits to Python Equivalents

If you come from `rsample`, `yardstick`, `caret`, or `tidymodels`, the biggest migration question is often not fitting a model. It is preserving a rigorous validation workflow with reproducible folds, metric tracking, and honest holdout performance.

In Python, this is usually implemented with `scikit-learn` model-selection primitives and explicit metric functions.

```python
from sklearn.metrics import mean_absolute_error, roc_auc_score
from sklearn.model_selection import KFold, cross_val_predict


cv = KFold(n_splits=5, shuffle=True, random_state=42)
proba_oof = cross_val_predict(
    clf,
    train_df[num_cols + cat_cols],
    train_df["churned"],
    cv=cv,
    method="predict_proba",
)[:, 1]

auc_oof = roc_auc_score(train_df["churned"], proba_oof)
```

The shuffled folds assume independent observations, numeric churn labels 0 and 1, and both classes in each training fold. The second probability column, at index 1, then gives the probability of churn.

The important migration principle is to separate:

- model definition
- split strategy
- metric computation
- model selection policy

R ecosystems often make this separation feel implicit through workflow tooling. In Python, you typically define it more explicitly, which can improve auditability when experiments become numerous.

### Calibration and Threshold Policy

Many teams migrating logistic models discover an important operational gap: a model with a good AUC may still produce poorly calibrated probabilities for decision-making.

Python has strong calibration tooling for this:

```python
from sklearn.calibration import CalibratedClassifierCV


calibrated = CalibratedClassifierCV(clf, method="isotonic", cv=5)
calibrated.fit(train_df[num_cols + cat_cols], train_df["churned"])
churn = list(calibrated.classes_).index(1)
p_cal = calibrated.predict_proba(test_df[num_cols + cat_cols])[:, churn]
```

The [isotonic calibration method](https://scikit-learn.org/stable/modules/calibration.html) fits a flexible monotone mapping. It can overfit a small sample and introduce ties. Here each fold comes from the training set. Reserve the test set for assessing the probabilities. Choose a threshold using business costs and capacity on separate validation evidence. The following threshold is illustrative.

```python
threshold = 0.35
pred_label = (p_cal >= threshold).astype(int)
```

This maps well to mature R workflows where operating thresholds are policy decisions, not model defaults.

### Regularisation Equivalents (`glmnet` Mindset)

In [scikit-learn 1.10](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), `l1_ratio=1.0` selects the L1 penalty. The search uses the earlier `num_cols` and `cat_cols` and fits the scaler and encoder within each fold.

```python
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

pre_regularised = ColumnTransformer([
    ("num", StandardScaler(), num_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
])
regularised = Pipeline([
    ("pre", pre_regularised),
    ("model", LogisticRegression(l1_ratio=1.0, solver="saga", max_iter=5000,
                                 random_state=42)),
])
folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
reg = GridSearchCV(regularised, {"model__alpha": np.logspace(-3, 3, 20)},
                   scoring="roc_auc", cv=folds, refit=True)
reg.fit(train_df[num_cols + cat_cols], train_df["churned"])
print(reg.best_params_, reg.best_score_)
```

Larger `alpha` gives stronger shrinkage. For an older scikit-learn setting of `C=0.25`, use `alpha=1/C=4`. In [`glmnet`](https://glmnet.stanford.edu/articles/glmnet.html), `alpha` sets the penalty mix and `lambda` controls its strength on a different scale. Compare preprocessing, intercept and penalty conventions, tuning grids and predictions before claiming parity.

Use at least five rows per class for these folds. For dependent observations, split by group or time. After selection, `refit=True` fits the chosen pipeline on all training rows. Keep the test set for final evaluation. For linear regression regularisation, consider `LassoCV`, `RidgeCV`, or `ElasticNetCV`, again keeping learned preprocessing inside validation.

### Robust and Clustered Standard Errors

For inference-heavy teams, robust uncertainty estimates are often non-negotiable. `statsmodels` supports robust and clustered covariance settings.

```python
fit_cluster = smf.ols("y ~ x1 + x2 + C(region)", data=df).fit(
    cov_type="cluster",
    cov_kwds={"groups": df["customer_id"]},
)
```

This is especially important when panel-like dependence structures exist. The migration message is: do not stop at coefficient parity; carry over your inferential assumptions too.

### Classification Reports and Error Slicing

Advanced modelling workflows should include segment-level error analysis rather than only global metrics.

```python
import numpy as np
from sklearn.metrics import classification_report


print(classification_report(test_df["churned"], pred_label, zero_division=np.nan))

segment_report = (
    test_df.assign(pred=pred_label)
    .groupby("segment", as_index=False, dropna=False, observed=True)
    .agg(
        base_rate=("churned", "mean"),
        pred_rate=("pred", "mean"),
        n=("pred", "size"),
    )
)
```

Here the predictions follow the same rows used to construct the report. If the rows have been reordered or saved separately, first match them by business key. The report retains missing segments. A class with no predicted positives has undefined precision. A class with no actual positives has undefined recall. The [classification report](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html) uses `NaN` for these cases when you set `zero_division=np.nan`.

### Time-Aware Validation for Sequential Data

If your modelling data has temporal dependence, random folds can overstate performance.

```python
from sklearn.model_selection import TimeSeriesSplit


tscv = TimeSeriesSplit(n_splits=5)
```

Then evaluate only forward-in-time splits. This is analogous to disciplined rolling-origin validation in R forecasting workflows.

### Recommended Modelling Review Checklist

Before accepting parity between R and Python implementations, verify:

1. feature construction parity
2. categorical encoding parity
3. train/test split policy parity
4. metric definition parity
5. threshold policy parity
6. calibration quality parity
7. subgroup error behaviour parity

Treat this checklist as part of migration quality assurance, not optional polish.

## Visualisation Migration for ggplot2-Heavy Workflows

Visualisation is often the emotional centre of migration. The concern is legitimate: ggplot2 is exceptionally coherent. The good news is that Python can meet very high visual standards if you choose a layered strategy intentionally.

The practical mistake to avoid is treating plotting migration as a purely aesthetic task. Visualisation parity is a decision-quality task. If axis transforms, faceting logic, and uncertainty communication drift during migration, business decisions drift too. That is why this section focuses on chart contracts and validation habits in addition to code snippets.

### Why One-to-One Replacement Is Usually the Wrong Goal

Trying to force one Python library to replace all ggplot2 use cases creates unnecessary frustration. Different chart classes and audiences benefit from different tools.

Choose the plotting tool by the kind of chart and output you need:

- plotnine for grammar continuity
- seaborn for rapid statistical plotting
- matplotlib for precision control
- altair for interactive storytelling

### Side-by-Side Examples With Commentary

Scatter with grouping. Treat cylinder counts as categories in both languages. If the colours must match, fix the category order and supply the same colour for each level in both plotting libraries.

**R:**

```r
ggplot(df, aes(mpg, hp, color = factor(cyl))) +
  geom_point(size = 2.5, alpha = 0.8)
```

**Python:**

```python
cars = df.assign(cyl=df["cyl"].astype("category"))
sns.scatterplot(data=cars, x="mpg", y="hp", hue="cyl", s=55, alpha=0.8)
```

Faceted line chart: plot the mean of non-missing values for each region, group and date. Drop rows with missing keys or values; show no uncertainty band.

**R:**

```r
line_data <- df %>%
  filter(!is.na(region), !is.na(group), !is.na(date), !is.na(value)) %>%
  group_by(region, group, date) %>%
  summarise(value = mean(value), .groups = "drop")
ggplot(line_data, aes(date, value, color = group)) +
  geom_line() +
  facet_wrap(~ region)
```

**Python:**

```python
line_data = (
    df.dropna(subset=["region", "group", "date", "value"])
    .groupby(["region", "group", "date"], as_index=False, observed=True)["value"]
    .mean()
)
sns.relplot(
    data=line_data, x="date", y="value", hue="group", col="region",
    kind="line", col_wrap=3, estimator=None, errorbar=None,
)
```

Aggregating explicitly makes repeated dates comparable and disables seaborn’s default estimation and confidence interval. If uncertainty matters, define and calculate it explicitly in both versions.

Box plus jitter. Use the same category order in each implementation. Jitter shows individual observations, so the exact offsets can differ between runs.

**R:**

```r
ggplot(df, aes(group, value)) +
  geom_boxplot(outlier.shape = NA) +
  geom_jitter(width = 0.15, alpha = 0.4)
```

**Python:**

```python
ax = sns.boxplot(data=df, x="group", y="value", showfliers=False)
sns.stripplot(data=df, x="group", y="value", alpha=0.4, jitter=0.15, ax=ax)
```

Heatmap of counts from raw observations: count rows for each observed pair of non-missing keys. Unobserved combinations are blank, rather than asserted to be zero.

**R:**

```r
df %>%
  filter(!is.na(row_key), !is.na(col_key)) %>%
  count(row_key, col_key) %>%
  ggplot(aes(col_key, row_key, fill = n)) +
  geom_tile()
```

**Python:**

```python
counts = (
    df.dropna(subset=["row_key", "col_key"])
    .groupby(["row_key", "col_key"], observed=True).size()
)
pivot = counts.unstack("col_key")
sns.heatmap(pivot, cmap="Blues")
```

Both start with raw rows, not a pre-counted `n` column. If missing combinations should represent zero, complete the same key grid and fill zeros in both implementations.

Interactive tooltip chart:

```python
import altair as alt

chart = alt.Chart(df).mark_point(size=70).encode(
    x="x:Q",
    y="y:Q",
    color="group:N",
    tooltip=["name:N", "x:Q", "y:Q"],
)
```

### Rebuilding Team Plot Style Consistency

A shared style module in matplotlib is the closest equivalent to team-wide ggplot themes.

```python
import matplotlib as mpl


def apply_house_style():
    mpl.rcParams.update({
        "figure.figsize": (8.5, 5.25),
        "figure.dpi": 120,
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "grid.alpha": 0.25,
        "font.family": "DejaVu Sans",
    })
```

This is where you preserve brand voice and reporting consistency across all Python charts.

To make that consistency durable, treat style as a tested dependency rather than an optional helper. In other words, call your house-style function in one place near workflow entry, and assert critical settings in lightweight tests so regressions are caught early.

```python
def test_house_style_has_expected_defaults():
    apply_house_style()
    assert mpl.rcParams["axes.spines.top"] is False
    assert mpl.rcParams["axes.spines.right"] is False
    assert tuple(mpl.rcParams["figure.figsize"]) == (8.5, 5.25)
```

Another high-value pattern is chart contracts. A chart contract is a short artefact that defines input schema, metric definitions, grouping policy, and formatting rules for one chart family. If you review contracts instead of ad-hoc screenshots, chart migration moves faster and disagreement drops.

```python
def validate_monthly_churn_contract(frame):
    required = {"month", "segment", "churn_rate", "churn_lo", "churn_hi"}
    missing = required.difference(frame.columns)
    assert not missing, f"missing columns: {sorted(missing)}"
    assert frame["churn_rate"].between(0, 1).all()
    assert (frame["churn_lo"] <= frame["churn_rate"]).all()
    assert (frame["churn_rate"] <= frame["churn_hi"]).all()
```

## Performance and Reliability Engineering

Performance work is where intuition often misleads. The reliable method is profile first, optimise second.

For experienced R users, one subtle migration trap is carrying over optimisation instincts that were correct in one runtime context but less effective in another. In Python, the biggest wins frequently come from changing execution shape (vectorisation, memory layout, batching strategy) rather than micro-optimising syntax.

A practical way to think about performance in this ecosystem is:

- algorithm and data-shape choices first
- vectorized and compiled backends second
- parallel execution third
- low-level micro-tuning last

This ordering keeps optimisation effort aligned with likely payoff.

To make this chapter operational, use a repeated loop: profile, reshape work, re-measure, then harden. The "reshape work" step includes vectorisation, reducing intermediate object churn, and improving partition boundaries. Only after those changes should you escalate to multicore orchestration. This sequence prevents the most common migration failure mode: adding concurrency to a workflow whose bottleneck was never identified.

### Profile Before You Touch Code

Reuse `run_pipeline` and the ordered `steps` from the functional programming example. Here `df` has the same columns as `raw`.

```python
import cProfile
import pstats

with cProfile.Profile() as pr:
    run_pipeline(df, steps)

pstats.Stats(pr).sort_stats("cumtime").print_stats(20)
```

Use line-level profiling for hotspots and avoid broad unspecific optimisation.

In teams, it is useful to attach profile snapshots to pull requests when performance-sensitive code changes. That creates an evidence trail and prevents circular debates about whether a change actually improved anything.

### Vectorization Before Parallelization

Many workloads get major speedups by rewriting row loops as vectorized operations.

```python
df["aov"] = df["revenue"] / df["orders"].clip(lower=1)
```

This often beats naive multiprocessing with far less complexity.

It also reduces failure surface area. Vectorized operations are usually deterministic, compact, and easier to test than parallel wrappers around row loops. If you can remove ten lines of bespoke iteration and replace them with two vectorized expressions, you usually gain speed and reliability at the same time.

When vectorisation is not obvious, a good intermediate strategy is to stage transformations column-by-column with explicit temporary features, then collapse them in a final projection. This approach is often easier to debug than complex one-liners and still leverages optimised kernels.

### Memory Is Often the Real Bottleneck

```python
df.info(memory_usage="deep")
```

Use dtype tuning, categorical conversion, and chunked I/O to stabilise memory behaviour.

R users are often used to workflows where memory pressure appears later in the pipeline. In Python/pandas ecosystems, memory blowups can surface earlier because of intermediate object materialisation, especially during joins and wide reshapes. You can reduce this risk by introducing explicit memory checkpoints at major boundaries.

```python
def memory_checkpoint(name, frame):
    mib = frame.memory_usage(deep=True).sum() / (1024 ** 2)
    print(f"{name}: {mib:.1f} MiB")


memory_checkpoint("post-join", joined)
```

These checkpoints become very useful during migration because they quickly reveal where a Python implementation diverges from expected resource behaviour.

```python
for chunk in pd.read_csv("large.csv", chunksize=200_000):
    process_chunk(chunk)
```

### Numba and Polars as Targeted Escalations

Use Numba for confirmed numeric hotspots that do not vectorize cleanly. Use polars when dataframe scale and expression execution become limiting in pandas.

```python
import numba as nb
import numpy as np


@nb.njit
def running_mean(x):
    out = np.empty(x.shape, dtype=np.float64)
    s = 0.0
    for i in range(x.shape[0]):
        s += x[i]
        out[i] = s / (i + 1)
    return out
```

For one-dimensional NumPy arrays of `int64` or `float64`, the function returns `float64`: `running_mean(np.array([1, 2]))` gives `[1.0, 1.5]`. Floating-point rounding still applies, and conversion to `float64` may lose precision for large integers.

Polars example for grouped compute with explicit expression planning:

```python
import polars as pl

agg = (
    pl.from_pandas(df)
    .group_by("segment")
    .agg([
        pl.col("revenue").mean().alias("avg_revenue"),
        pl.col("orders").sum().alias("orders_total"),
    ])
)
```

The goal is not to replace pandas everywhere. The goal is to identify workloads where expression engines or JIT-accelerated loops materially improve runtime and memory profiles.

### Reliability Engineering Is Part of Performance Engineering

In production analytics, "fast" is not enough. You also need predictable behaviour under imperfect data and infrastructure conditions.

Practical guardrails:

- define explicit timeout policies for external dependencies
- persist intermediate outputs at expensive boundaries
- emit structured logs for task starts, finishes, retries, and hard failures
- add deterministic sampling mode for reproducible debugging

These practices reduce mean-time-to-resolution when something fails under load.

A practical extension is to attach basic performance telemetry to each run and store it alongside outputs. Even a small JSON summary with stage durations, row counts, and memory checkpoints can transform debugging quality and eliminate guesswork during performance regressions.

```python
run_summary = {
    "run_id": run_id,
    "stage_seconds": stage_seconds,
    "row_counts": row_counts,
    "peak_memory_mb": peak_memory_mb,
}
Path("artefacts") .mkdir(exist_ok=True)
Path("artefacts", f"run_summary_{run_id}.json").write_text(
    json.dumps(run_summary, indent=2),
    encoding="utf-8",
)
```

## Team Operating Model for Migration

Technical translation is only half the story. Migration quality depends on operating discipline.

Teams that succeed usually make this explicit: migration is not an ad-hoc cleanup project. It is an engineering program with acceptance criteria, instrumentation, and ownership.

This is where many technically strong teams still stumble. They make excellent local code decisions but leave governance implicit, so parity standards drift between contributors. The fix is not bureaucracy for its own sake. The fix is a lightweight operating model that keeps decisions consistent across workflows.

### Baseline Project Standards

- consistent environment tooling
- test coverage on transformation invariants
- lint/format enforcement
- typed interfaces for critical modules
- explicit data contracts and schema checks

It helps to convert these into an enforceable project template rather than leaving them as cultural recommendations. For example, treat missing tests or unchecked schema transitions as merge blockers for migration-critical workflows.

A practical way to implement this is to create a short checklist in pull request templates: parity checks attached, schema invariants updated, runtime envelope assessed, rollback note included. Keep the checklist short enough that people actually use it, but specific enough that reviewers can block risky changes with objective criteria.

### Interoperability Beats Big-Bang Rewrite

Use bridges (`reticulate`, `rpy2`, Parquet/Arrow boundaries) to migrate capability-by-capability instead of forcing a single cutover event.

This approach has two major advantages:

- you can compare R and Python outputs continuously during migration
- you can deploy value incrementally without waiting for full parity everywhere

A practical pattern is to choose one or two high-value workflows first, build high-confidence parity, then reuse the same migration playbook for neighbouring workflows.

Example boundary contract in practice:

```python
baseline = pd.read_parquet("baseline_from_r.parquet")
candidate = run_python_pipeline(raw)

assert baseline.shape == candidate.shape
assert set(baseline.columns) == set(candidate.columns)
```

<!-- markdownlint-disable-next-line MD051 -->
Shape and column checks are preliminary: matching totals can hide different keys or offsetting row errors. Before accepting parity, use the [keyed comparison contract](#deep-dive-2-feature-engineering-governance-and-versioning) below. For a floating-point revenue feature at the customer and as-of-date grain:

```python
assert_feature_close(candidate, baseline, ["customer_id", "as_of_date"],
                     "revenue", atol=1e-6, rtol=0.0)
```

This call assumes the helper has been defined or imported and its input and missing-value contract has been met. Use summary and distribution checks as additional diagnostics.

Interoperability also changes team psychology in a useful way. Instead of debating migration in the abstract, you can compare real outputs continuously and tighten tolerances over time. That turns migration from a high-risk cutover event into a sequence of low-risk proof points.

### Definition of Done per Workflow

A migrated workflow is complete when:

- statistical outputs match agreed tolerances against R baselines
- chart semantics and communication quality are preserved
- runtime and memory are acceptable at production scale
- failure modes are observable and actionable
- a teammate can run from a clean environment

A strong addition to this checklist is a rollback protocol. For each migrated workflow, document how to revert to the R implementation quickly if a production issue is discovered. Having that plan significantly reduces migration risk and team anxiety.

Another high-value addition is ownership clarity. Every migrated workflow should have a clear owner for:

- semantic correctness
- runtime/performance envelope
- operational reliability and on-call readiness

Migration quality is much easier to sustain when those responsibilities are explicit.

If you want this section to be actionable, define done status in three layers:

1. Behavioural parity: key outputs, metric definitions, and chart semantics meet agreed tolerances.
2. Operational readiness: runtime, memory, and failure-handling behaviour are inside agreed envelopes.
3. Team readiness: ownership is assigned, runbook exists, and another teammate can execute from a clean environment.

A workflow is done only when all three layers pass. That standard is demanding, but it is also what keeps migrated systems from becoming fragile hand-crafted artefacts.

## End-to-End Case Study: Monthly Retention Pipeline

A retention team wants to score customers on 1 March 2025. Which records could the team have used at that instant? The answer depends on when the transactions were available and when the team knew the outcomes. This small fixture lets you trace the decisions from input to chart.

Each feature month begins at midnight UTC on its first day and ends just before midnight UTC on the first day of the next month. The outcome `churned` records whether the customer left during the following month. Here, 1 means churn and 0 means the customer stayed. The fixture assumes the team has final transaction, segment and outcome records as soon as the relevant month closes.

| Purpose | Feature window | Outcome window | What the team knows on 1 March |
|---|---|---|---|
| Fit | 1 December 2024 to 1 January 2025 | 1 January to 1 February 2025 | December features and all five January outcomes |
| Score | 1 February to 1 March 2025 | 1 March to 1 April 2025 | February features for three customers. March outcomes are still unknown. |

Each window includes its start and excludes its end. A transaction on 28 February belongs to the scoring features. One on 1 March falls outside them. Scoring on 1 February would use a month of future activity. In production, check when the source actually became available. A late feed can invalidate a calendar-based cut even when every transaction date is correct.

The fixture has one transaction per customer-month. Each transaction carries its own customer ID, date and amount in currency units. Each customer record carries an ID, feature month and segment. Only the training records have known outcomes. Keeping the key with each observation lets you reorder the two inputs independently.

The two feature functions take the same transaction table. In R, load dplyr and lubridate and use `Date` values representing UTC calendar days. In Python, use pandas with UTC timestamps and the two-column `KEY` defined in the complete file below. Each function returns orders, revenue and average basket by customer and feature month. With one order, revenue and average basket both equal the transaction amount.

**R:**

```r
aggregate_transactions <- function(txns) {
  if (anyNA(txns[c("customer_id", "txn_date", "amount")])) {
    stop("Missing transaction ID, date or amount")
  }

  dated <- txns |>
    mutate(feature_month = floor_date(txn_date, "month"))
  if (anyDuplicated(dated[c("customer_id", "feature_month")])) {
    stop("Expected one transaction per customer-month")
  }

  dated |>
    group_by(customer_id, feature_month) |>
    summarise(
      orders = n(),
      revenue = sum(amount),
      avg_basket = mean(amount),
      .groups = "drop"
    )
}
```

**Python:**

```python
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
```

Both functions reject absent values and repeated customer-months before grouping. In the Python file, `prepare` also checks the customer table. The outer join shows an unmatched key on either side. For example, deleting customer 5's transaction leaves a customer record without features. Dropping that customer would silently change the denominator from three to two. The [pandas merge documentation](https://pandas.pydata.org/docs/reference/api/pandas.merge.html) also explains why you need to reject missing keys before joining.

Save the complete Python listing as `retention_case.py` and run it with pandas, scikit-learn and matplotlib. The process pool uses a top-level worker and a main guard. The parent records each task's scoring date and segment against its future, so an exception still has an identity. The worker selects the probability column for `CHURN` using [the fitted class labels](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html).

```python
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
```

December training gives A four rows with both outcomes. B has one row and only one outcome class. Its task fails, and retrying the same data would leave that problem intact. A scores customers 5 and 6. The mean March risk for those two customers is about 0.50. The chart and printed report identify the February feature month, the two scored rows out of three eligible rows and the failed task `2025-03-01/B`. If every task fails, the script stops before writing the chart. An older file at that path remains untouched. Use a fresh output directory for each run and share the chart only after confirming success.

Change customer 5's amount from 15 to 30. Revenue and average basket both rise to 30, and the order count stays at one. The fitted model uses orders and revenue. Customer 5's risk rises from about 0.0035 to 0.9441, while customer 6's stays near 0.9965. The mean rises to about 0.9703. The training data, failed task and coverage stay fixed. Move the same transaction to 28 February and the monthly features stay fixed. Moving it to 1 March instead breaks the key match and stops the run.

This fixture exercises the mechanics of a partial report. Its mean describes the scored subset. Assess the model separately on later, observed outcomes before using its scores to make retention decisions. For real data, define eligibility for customers with no transactions, multiple orders, missing amounts, changing segments and delayed labels before constructing the table.

The following model variants illustrate separate modelling choices; they are not outputs of this fixture.

### Variant A: OLS Revenue Model With Formula Workflow

Suppose you want to explain next month's revenue using orders and average basket from a completed observation window, plus segment and region. Using the same month's average basket would put information about the target into the predictors. These illustrative formulas assume identical complete training rows, factor levels and contrasts. The examples require separate training and test tables, with the test outcomes available only for assessment.

**R:**

```r
fit_rev <- lm(revenue ~ orders + avg_basket + segment + region, data = train_df)
summary(fit_rev)

fitted_rev <- predict(fit_rev, newdata = train_df)
held_out_rev <- predict(fit_rev, newdata = test_df)
train_mae <- mean(abs(train_df$revenue - fitted_rev))
test_mae <- mean(abs(test_df$revenue - held_out_rev))
```

**Python:**

```python
import statsmodels.formula.api as smf
from sklearn.metrics import mean_absolute_error

formula = "revenue ~ orders + avg_basket + C(segment) + C(region)"
fit_rev = smf.ols(formula, data=train_df).fit()
print(fit_rev.summary())

fitted_rev = fit_rev.predict(train_df)
held_out_rev = fit_rev.predict(test_df)
train_mae = mean_absolute_error(train_df["revenue"], fitted_rev)
test_mae = mean_absolute_error(test_df["revenue"], held_out_rev)
```

Both mean absolute errors (MAEs) use revenue units. The training MAE describes residuals on the rows that determined the coefficients. The held-out MAE measures prediction error on different rows. Compare like populations across languages. A changed training response may alter both errors even when the design matrix is fixed.

### Variant B: Logistic Churn Model With Calibration

The formula model below uses orders, revenue, recency in days and segment. The pipeline from the prediction section uses orders, revenue and segment. Changing only recency can change the formula prediction without changing any pipeline input. Keep the formula prediction labelled separately.

```python
import numpy as np
import statsmodels.api as sm

fit_churn = smf.glm(
    "churned ~ orders + revenue + recency_days + C(segment)",
    data=train_df,
    family=sm.families.Binomial(),
).fit()
formula_risk = fit_churn.predict(test_df)
```

To isolate calibration, compare the raw and sigmoid-calibrated versions of the same pipeline on the same held-out rows. This example assumes independent observations with enough of each class for every fold. The small retention fixture cannot support five folds.

```python
from sklearn.calibration import CalibratedClassifierCV

predictors = num_cols + cat_cols
x_train = train_df[predictors]
x_test = test_df[predictors]
y_train = train_df["churned"]

clf.fit(x_train, y_train)
positive = list(clf.classes_).index(1)
p_raw = clf.predict_proba(x_test)[:, positive]

calibrated = CalibratedClassifierCV(clf, method="sigmoid", cv=5, ensemble=False)
calibrated.fit(x_train, y_train)
positive = list(calibrated.classes_).index(1)
p_cal = calibrated.predict_proba(x_test)[:, positive]
```

With [`ensemble=False`](https://scikit-learn.org/stable/modules/generated/sklearn.calibration.CalibratedClassifierCV.html), the calibrator learns from out-of-fold predictions on the training rows. The predictive model then uses the full training set. Compare the probabilities with observed frequencies on held-out data. The earlier isotonic example uses a different mapping. For time-dependent records, reserve a later calibration period within the training history and keep the final test period separate. A random fold can let a later outcome influence an earlier estimate.

### Variant C: Poisson Frequency Model With Exposure

A customer active for four months has four times the exposure of one active for a month. For a fixed event rate of 0.25 per active month, their expected counts are 1 and 0.25. Supply positive exposure for both the fitted and the prediction rows. With a log link, exposure adds its logarithm to the linear predictor.

```python
def checked_exposure(frame):
    months = frame["active_months"]
    if months.isna().any() or not (np.isfinite(months) & (months > 0)).all():
        raise ValueError("active months must be present, positive and finite")
    return months


train_months = checked_exposure(train_df)
months = checked_exposure(test_df)
fit_freq = smf.glm(
    "events ~ tenure + engagement + C(segment)",
    data=train_df,
    family=sm.families.Poisson(),
    exposure=train_months,
).fit()

expected_events = fit_freq.predict(test_df, exposure=months)
events_per_active_month = expected_events / months
```

A missing duration leaves both the expected count and its corresponding rate undefined. Check missingness explicitly because a nullable comparison can produce a missing Boolean that `.all()` skips. The [prediction interface](https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.predict.html) uses the supplied exposure for new predictors. The count belongs to each customer's observation window. Dividing by active months gives a comparable rate. Compare identical predictors, dates and units before interpreting differences between implementations.

### What These Variants Demonstrate Together

Choose the comparison that answers the question. For revenue, separate training residuals from future prediction error. For churn, keep the predictor set and test rows fixed when comparing calibration. For counts, distinguish an expected total from a rate. These illustrative modelling fragments use separate datasets from the executable retention case.

## Migration Field Guide: Diagnosis, Contracts, and Delivery

<!-- markdownlint-disable-next-line MD051 -->
Use this guide after the operating model and retention case. Define the workflow's business keys, missing-value policy and tolerances before judging parity. Start with the [keyed comparison contract](#deep-dive-2-feature-engineering-governance-and-versioning) in the feature-engineering deep dive; the later scorecard and financial scenarios reuse it. Use the anti-patterns to diagnose failures, the playbooks to plan and operate delivery, the deep dives to implement contracts and controls, and the scenarios to apply those decisions to a specific workflow. The 12-week plan is the single planning sequence; the field checklist links back to it.

<!-- vale House.HeadingCase = NO -->
### Common R-to-Python Anti-Patterns (and How to Fix Them)
<!-- vale House.HeadingCase = YES -->

This chapter exists because most painful migrations fail for repeated, recognisable reasons. If you can spot these patterns early, you save weeks.

#### Anti-Pattern 1: Literal Syntax Porting Without Behavioural Tests {.unnumbered}

Symptom:

- code is ported line-by-line
- output "looks plausible"
- subtle semantic drifts are discovered later

Fix:

- define business keys, missingness and tolerances before trusting ports
<!-- markdownlint-disable-next-line MD051 -->
- apply the [keyed comparison contract](#deep-dive-2-feature-engineering-governance-and-versioning) to each critical feature
- compare summary and distribution-level outputs as additional diagnostics

```python
assert_feature_close(candidate, baseline, ["customer_id", "as_of_date"],
                     "revenue", atol=1e-6, rtol=0.0)
```

This assumes the helper has been defined or imported and revenue is a floating-point feature at that grain.

#### Anti-Pattern 2: Overusing Row Loops (`iterrows`) in Data Paths {.unnumbered}

Symptom:

- slow pipelines
- hard-to-read transformation logic

Fix:

- rewrite using vectorized expressions or grouped operations
- profile before and after to validate gains

Why this pattern survives migration is understandable: row loops feel familiar when translating imperative snippets. The cost is usually not just speed. Loop-heavy code often hides null behaviour and creates difficult-to-review branching logic. If a row-wise algorithm is truly required, isolate it in one well-named function and document why vectorisation is not feasible.

#### Anti-Pattern 3: Treating `pandas` Index as an Implicit Key Contract {.unnumbered}

Symptom:

- merge bugs and accidental misalignment after transformations

Fix:

- keep business keys as explicit columns
- reset and manage indexes intentionally

The subtle risk here is silent misalignment. Index state can drift through filtering, sorting, and merging in ways that remain invisible in quick spot checks. Explicit keys and reset points make shape changes auditable and reduce expensive debugging cycles later.

#### Anti-Pattern 4: Multicore by Default Before Vectorization {.unnumbered}

Symptom:

- added complexity with little speedup
- brittle error handling and serialisation overhead

Fix:

- optimise execution shape first (vectorisation, memory layout)
- then parallelize only measured hotspots

Parallel-first migrations often create systems that are both slower and harder to operate. The overhead is paid in serialisation, orchestration complexity, and noisy failures. Vectorization-first keeps architecture simple and usually uncovers the true hotspots that actually deserve concurrency.

#### Anti-Pattern 5: Treating All Failures as Retryable {.unnumbered}

Symptom:

- noisy logs
- expensive reruns that do not converge

Fix:

- classify retryable vs deterministic failures
- bucket and report them separately

This classification changes operational behaviour immediately. Deterministic failures should trigger data-quality or logic investigation, not repeated retries. Retryable failures should use capped retries with backoff and clear telemetry so incident responders can see failure pressure in real time.

#### Anti-Pattern 6: Losing Formula-Level Readability Too Early {.unnumbered}

Symptom:

- immediate jump to opaque matrix code
- analysts lose trust and interpretability

Fix:

- start with `statsmodels` formulas for parity and readability
- move to pipeline-oriented sklearn code once behaviour is validated

The core idea is sequencing. Preserve interpretability during parity work, then evolve towards production ergonomics once trust is established. Skipping that sequence often creates social resistance because stakeholders lose familiar review surfaces before they gain confidence in new ones.

#### Anti-Pattern 7: Ignoring Calibration in Classification Workflows {.unnumbered}

Symptom:

- strong rank metrics but poor intervention outcomes

Fix:

- evaluate calibration and threshold policy explicitly
- review performance by segment and operating point

This matters because rank quality and decision quality are not the same thing. A model can rank risk well and still produce poor intervention outcomes if score calibration is off or thresholds are copied uncritically from legacy workflows.

#### Anti-Pattern 8: No Ownership and No Rollback Path {.unnumbered}

Symptom:

- successful migration demo, fragile production handoff

Fix:

- define workflow owner, SLO envelope, and rollback protocol at migration time

When incidents happen, ambiguity about ownership is often more damaging than the original bug. Ownership and rollback clarity turn migration risk into manageable operational work instead of organisational confusion.

#### Anti-Pattern 9: One Global "Python Way" Mandate Across All Workloads {.unnumbered}

Symptom:

- forcing one tool for every job (for example, one plotting library or one parallel framework)

Fix:

- adopt layered stack rules by workload class
- keep migration architecture flexible but explicit

A single-tool mandate usually optimises for consistency theatre rather than real maintainability. A layered standard gives teams clarity without forcing poor fit decisions for specialised workloads.

#### Anti-Pattern 10: Confusing Notebook Convenience With Production Readiness {.unnumbered}

Symptom:

- notebook code copied into production without contracts, tests, or observability

Fix:

- extract stable functions/modules
- add tests, configuration, logging, and deterministic execution settings

Notebook convenience is valuable for exploration. Production readiness requires explicit contracts and repeatability under change. Treat notebooks as design surfaces and modules as operational surfaces, and migration quality improves quickly.

#### A Simple Recovery Playbook If You Are Already Stuck {.unnumbered}

If your migration already feels messy, use this reset sequence:

1. pick one high-value workflow
2. define parity metrics and tolerances
3. rebuild with explicit functional boundaries
4. profile and tune only measured hotspots
5. add multicore only where justified
6. document validation, ownership, and rollback

This is usually enough to recover momentum and restore trust.

### Long-Form Companion: Real Migration Playbooks and Decision Narratives

These playbooks turn the preceding patterns into execution mechanics, operational trust, and migration-program decisions.

#### Playbook 1: Building a Data Pipeline the Python Way Without Losing `tidyverse` Clarity {.unnumbered}

One of the hardest things for experienced R users is not writing Python syntax. It is preserving the "pipeline clarity" you are used to. In tidyverse work, a well-written pipeline reads like a story: filter this, aggregate that, derive this feature, join to lookup, summarise outputs. A lot of novice Python code breaks this story into disjoint temporary variables, ad-hoc mutations, and unscoped helper snippets. The result feels messy, and teams conclude that Python itself is messy.

The better mental model is this: Python asks you to make architectural boundaries explicit. If you do that well, readability can be excellent.

A practical structure for a production-grade pipeline in Python is:

1. ingestion boundary
2. schema normalisation boundary
3. transformation graph
4. quality checks and invariants
5. publish boundary

That sequence maps cleanly to how many R teams already work, even if tooling syntax differs.

Consider a monthly revenue-and-retention mart as an example. In R, you may use one or two long dplyr pipelines with occasional helper functions. In Python, a maintainable equivalent often uses named transformation functions with explicit contracts:

```python
def read_inputs(path_txn, path_dim):
    txns = pd.read_parquet(path_txn)
    dim = pd.read_parquet(path_dim)
    return txns, dim


def normalize_types(txns, dim):
    txns = txns.copy()
    dim = dim.copy()
    txns["txn_date"] = pd.to_datetime(txns["txn_date"], utc=True)
    txns["customer_id"] = txns["customer_id"].astype("Int64")
    dim["customer_id"] = dim["customer_id"].astype("Int64")
    if txns[["customer_id", "txn_date", "amount"]].isna().any().any():
        raise ValueError("missing transaction key, date or amount")
    if dim["customer_id"].isna().any():
        raise ValueError("missing dimension key")
    return txns, dim


def build_features(txns):
    out = (
        txns
        .assign(month=lambda d: pd.to_datetime(
            d["txn_date"].dt.strftime("%Y-%m-01"), utc=True
        ))
        .groupby(["customer_id", "month"], as_index=False)
        .agg(
            orders=("amount", "size"),
            revenue=("amount", "sum"),
            avg_basket=("amount", "mean"),
        )
    )
    out["revenue_per_order"] = out["revenue"] / out["orders"].clip(lower=1)
    return out


def attach_dimensions(features, dim):
    if features["customer_id"].isna().any() or dim["customer_id"].isna().any():
        raise ValueError("missing customer ID")
    joined = features.merge(dim, on="customer_id", how="left",
                            validate="many_to_one", indicator=True)
    missing = joined.loc[joined["_merge"] != "both", "customer_id"]
    if not missing.empty:
        raise ValueError(f"unmatched customers: {missing.tolist()}")
    return joined.drop(columns="_merge")
```

Call `normalize_types` before grouping or joining. Here naive timestamps are assumed to be UTC. At midnight UTC on 1 March a transaction moves from February to March. Reject missing amounts before summing, since an empty sum can look like zero revenue. A missing ID can disappear during grouping or match another missing ID in a join. The dimension table must have one row per customer and every feature row must match. Unused dimension rows are allowed.

This style looks more verbose than a single long tidyverse pipeline. It also scales much better with team size. Each function can be tested and reviewed in isolation. In code reviews, reviewers can ask specific questions like:

- are type assumptions explicit?
- what happens with nulls?
- do join contracts enforce cardinality?
- do feature names remain stable across versions?

That level of targeted review is hard when logic is spread across one monolithic notebook cell.

Another useful pattern is to keep a "schema report" after each major stage. In R, teams often discover schema drift late, especially when adding new source fields. In Python, add lightweight checks early and keep them visible in logs.

```python
def schema_report(name, frame):
    print(f"[{name}] rows={len(frame)} cols={len(frame.columns)}")
    print(frame.dtypes.to_string())
```

A final note on pipeline readability: do not treat method chaining as a purity test. Some Python users over-index on chain length as an aesthetic marker. For migration teams, the best rule is simpler: chain when it improves local readability, break into named steps when it improves explainability. There is no prize for one-expression pipelines that nobody can maintain.

#### Playbook 2: Translating Analytical Modelling Workflows, Not Just Individual Models {.unnumbered}

Teams often believe modelling migration means "fit the same model in Python and compare coefficients". That is necessary and not sufficient. Real modelling workflows include data prep assumptions, leakage controls, split policies, calibration, threshold governance, and monitoring. If you do not port those behaviours too, you may get a model that matches in-sample numbers but fails in operations.

For an existing R modelling workflow, use this sequence:

1. establish baseline artefacts from R
2. recreate feature table in Python with parity checks
3. port model specification in inference-first style (statsmodels formulas)
4. port predictive workflow in pipeline-first style (scikit-learn)
5. align metrics, thresholds, and calibration checks
6. run subgroup diagnostics and drift checks

The reason for this two-track approach is practical. `statsmodels` gives familiar formula and inferential outputs, which helps analyst trust during migration. `scikit-learn` gives stronger operational ergonomics for production prediction pipelines. You usually need both.

For example, suppose your R process uses:

- `glm(churn ~ features, family=binomial)`
- cross-validated AUC
- a business threshold tuned to call-centre capacity
- monthly scorecard reporting by segment

Compare the same design and population before interpreting changes in coefficients. This illustrative formula adds region to the earlier churn model. It also retains recency.

```python
fit_formula = smf.glm(
    "churned ~ orders + revenue + recency_days + C(segment) + C(region)",
    data=train_df,
    family=sm.families.Binomial(),
).fit()
```

The predictive pipeline reuses `pre` from the prediction section. It selects orders, revenue and segment even when its input frame contains recency and region. To match the formula design, explicitly add both fields and check contrasts, the intercept and the penalty. A difference after changing region alone cannot establish a calibration effect.

```python
clf = Pipeline([
    ("pre", pre),
    ("model", LogisticRegression(max_iter=1000)),
])
```

For a threshold decision, pass aligned one-dimensional arrays of observed binary labels and churn probabilities from the same held-out rows. Count the outcomes before computing precision and recall.

```python
def evaluate_threshold(y_true, p, threshold):
    y_true = np.asarray(y_true)
    p = np.asarray(p)
    if y_true.ndim != 1 or p.shape != y_true.shape or not len(p):
        raise ValueError("supply equally sized, nonempty vectors")
    if not np.isin(y_true, [0, 1]).all() or not ((0 <= p) & (p <= 1)).all():
        raise ValueError("expected binary labels and finite probabilities")

    predicted = p >= threshold
    positive = y_true == 1
    tp = int((positive & predicted).sum())
    fp = int((~positive & predicted).sum())
    fn = int((positive & ~predicted).sum())
    tn = int((~positive & ~predicted).sum())

    precision = tp / (tp + fp) if tp + fp else np.nan
    recall = tp / (tp + fn) if tp + fn else np.nan
    return {"threshold": threshold, "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "precision": precision, "recall": recall}
```

With outcomes 0, 1, 1 and scores 0.1, 0.2, 0.3, the threshold 0.2 selects both positives. Moving it to 0.4 leaves no predicted positives, so precision is undefined. Recall is zero because both actual positives were missed. With no actual positives, recall is undefined. Keep the counts so readers can distinguish a measured zero from an absent denominator.

Another important discussion point is feature governance. R teams often carry implicit feature assumptions in analyst notes or old scripts. During migration, formalise those assumptions as code-level checks:

```python
assert train_df["recency_days"].ge(0).all()
assert train_df["orders"].ge(0).all()
assert train_df["segment"].notna().all()
```

Finally, include explainability outputs that stakeholders already understand. If your current audience expects odds-ratio style interpretation from logistic models, preserve that framing:

```python
coefficients = fit_formula.params
baseline_odds = np.exp(coefficients["Intercept"])
or_tbl = np.exp(coefficients.drop("Intercept")).rename("odds_ratio").to_frame()
```

The intercept gives baseline odds at zero numeric predictors and the reference categories. A coefficient of zero gives an odds ratio of one for a unit change, holding the other predictors fixed. Check that the baseline is meaningful before reporting it.

#### Playbook 3: Multicore and Parallel Migration Without the Usual Failure Spiral {.unnumbered}

Parallel migration tends to fail in one of two ways. Either teams over-parallelize too early and create complex, brittle workflows with little speed gain, or they stay sequential too long and assume Python cannot scale.

A better path is staged:

1. make sequential path correct and measurable
2. optimise vectorisation and memory layout
3. parallelize independent hotspots with simple executors
4. introduce orchestration complexity only when justified

Suppose you are porting a furrr workflow that scores 5,000 customer segments independently. In R, `future_map` may have been enough. In Python, a naive process-pool port can underperform if each segment is a large DataFrame chunk copied repeatedly between workers.

Instead, benchmark multiple partition strategies explicitly:

- by segment object in-memory
- by segment file partition
- by grouped numeric arrays

You may find that writing partitions once and processing by file path is materially faster and much easier to recover after failure.

A second practical recommendation is to design for partial success from the beginning. Mature furrr users often do this conceptually with `safely` patterns. In Python, make it first-class in your result schema:

```python
def task_result(task_id, ok, payload=None, error=None, retry=False, attempts=1):
    return {
        "task_id": task_id,
        "ok": ok,
        "payload": payload,
        "error": error,
        "retry": retry,
        "attempts": attempts,
    }
```

Then aggregate outcomes by class:

```python
tasks = pd.DataFrame(results)
if tasks["task_id"].isna().any() or tasks["task_id"].duplicated().any():
    raise ValueError("expected one final record per task")
summary = tasks.groupby(["ok", "retry"], as_index=False, dropna=False).size()
assert summary["size"].sum() == len(tasks)
```

With one success and one failed task, the report must account for two tasks even if the successful task took two attempts. Keep the individual records for diagnosis. Compare their IDs with those submitted to catch a completely absent task. The grouped counts alone cannot reveal an omitted ID.

Another multicore migration issue worth calling out is observability debt. Teams often add parallel execution and forget that debugging parallel failures without structured logs is painful. Add structured stage logs early. At minimum include:

- run_id
- stage_name
- task_id
- start_ts and end_ts
- bytes_in and bytes_out
- error_class and error_message

A compact JSONL log with these fields can save days of ad-hoc debugging.

On async I/O, a realistic recommendation for most analytics teams is pragmatic: use thread pools first, move to async clients only when concurrency requirements are high enough to justify the additional complexity. Async is powerful; it also introduces cognitive overhead in code review and error handling. Use it where it pays.

A final point on multicore culture: establish performance SLOs for migrated workflows. It is much easier to argue constructively about architecture choices when teams agree on target envelopes (for example, "monthly job must finish under 30 minutes on standard build agent"). Without explicit targets, parallelization conversations drift into tool preference debates.

#### Playbook 4: Visualisation Parity and Why "Looks Similar" Is Not Enough {.unnumbered}

If your team uses visualisation to drive decisions, the migration quality bar is higher than visual resemblance. You need semantic parity: the same metric definitions, the same subgroup structure, the same axis transforms and scales, the same annotation logic, and the same publication defaults. If any one of those drifts, people can make different decisions from charts that still look superficially similar.

One practical strategy is to define a chart contract for each high-value chart family. A useful contract specifies the input schema, metric function, grouping and faceting policy, formatting and labelling rules, and export settings such as dimensions and DPI. Once that contract exists, migration review shifts from "looks fine to me" towards objective checks against agreed chart behaviour.

Then implement both R and Python versions against the same contract during migration validation.

For example, suppose you have a "monthly churn dashboard" chart family with line + interval ribbons. The migration review should not ask only "does it look okay?" It should ask:

- are intervals computed with the same formula?
- are missing months imputed consistently?
- does the faceting set match?
- are y-axis limits and transforms consistent?

Another recommendation from teams that migrate successfully: centralise plotting defaults as code, not human preference. In Python, this usually means one style module plus small helper functions per chart family.

```python
def line_with_band(ax, data, x, y, lo, hi, title):
    if data[x].isna().any() or data[x].duplicated().any():
        raise ValueError("expected one row per x value")
    data = data.sort_values(x)
    sns.lineplot(data=data, x=x, y=y, ax=ax, linewidth=1.8,
                 estimator=None, errorbar=None)
    ax.fill_between(data[x], data[lo], data[hi], alpha=0.2)
    ax.set_title(title)
```

The helper sorts the unique x values and plots the supplied series and interval endpoints in that order. Provide one series at a time and state how its interval was calculated. Disabling seaborn’s estimator and error bars keeps the line and ribbon on the same observations.

If you need interactive outputs, add the same contract discipline there too. Altair can make interaction clean and maintainable, but interaction logic still needs clear intent: what filters, what linked views, what tooltip policy, what default selection state. Without this, interactivity can become novelty rather than insight.

#### Playbook 5: Debugging and Incident Response During Migration {.unnumbered}

Long migrations always involve incidents. Data breaks, model outputs drift, runtime spikes, and someone discovers that a key R assumption was never documented. Treat this as normal and prepare a response rhythm.

A useful triage rhythm is to classify issue type first (data, logic, model, runtime, or infrastructure), then establish blast radius (one workflow, one segment, or global impact), then decide rollback versus hotfix, and finally preserve evidence with a short post-incident note. That sequence keeps teams from rushing into fixes before they understand scope.

For Python migrations, a practical incident template should capture what changed, when the first bad run appeared, what parity diff showed versus the R baseline, what mitigation was applied, and what long-term prevention change was chosen. Teams that write this down consistently stop re-learning the same painful lessons.

Another habit that helps is keeping deterministic "debug mode" switches in migrated workflows, including fixed random seed control, reduced representative samples, single-worker execution mode, and verbose stage logging.

These switches let developers reproduce issues locally without running the full production payload every time.

#### Playbook 6: Team Collaboration Patterns That Prevent Drift {.unnumbered}

Migration is not a solo craft exercise. It is a team behaviour problem. Two patterns help a lot. First, define coding agreements for migrated Python workflows early, including where transformation functions live, how naming maps from existing R vocabulary, what typing level is expected, which tests are mandatory, and how parity checks are documented. Second, enforce review rituals for migration PRs so reviewers explicitly confirm semantic parity evidence, join and null-policy safety, performance/profile evidence for major changes, and rollback readiness for production workflows.

These rituals are lightweight compared with the cost of post-deploy surprises.

A pragmatic tip: preserve domain terminology from R systems where possible. If business users know a metric as `net_revenue_30d`, keep that name in Python. Avoid renaming just to sound Pythonic. Semantic continuity is a huge accelerant for cross-team trust.

#### Playbook 7: Migration Planning by Wave Instead of by Technology Layer {.unnumbered}

Many migrations are planned as "first rewrite all wrangling, then all models, then all dashboards". That looks tidy and often fails because business value delivery is delayed too long.

Plan waves by workflow value. Wave 1 should target high-value, medium-complexity workflows with strong testability so the team can build confidence quickly. Wave 2 should tackle high-value, high-complexity workflows after migration muscle is built. Wave 3 should include low-value or legacy workflows only when maintenance burden justifies the effort.

Each wave should produce shippable outcomes and update your migration playbook based on actual lessons learned.


#### Playbook 8: A 12-Week Intensive Program to Reach Stable Python Fluency {.unnumbered}

Use this 12-week sequence as a planning template, adjusting it to the workflow and team rather than treating calendar dates as a release guarantee:

1. **Weeks 1–2:** Select a high-value, manageable workflow; establish environment and repository standards, freeze an input snapshot and R baseline, define parity metrics and tolerances, and scaffold the module. Port features with explicit null and dtype policies, add critical-feature parity tests, and establish one chart contract.
2. **Weeks 3–4:** Port an inference model in statsmodels formula style, compare tidy coefficients, confidence summaries and diagnostics against R, then build a scikit-learn prediction pipeline with cross-validation, calibration and an agreed threshold policy.
3. **Weeks 5–6:** Profile a sequential baseline, vectorise measured hotspots and document runtime and memory envelopes. Parallelise only a justified hotspot; add failure bucketing, retry policy and resumable run metadata.
4. **Weeks 7–8:** Run a side-by-side parity demonstration, capture gaps and assign owners. Port a high-value chart family with contract tests and a shared style, validate its visual semantics, then harden CI for schema, parity and runtime thresholds, document rollback and support ownership, and run a failure drill.
5. **Weeks 9–12:** Migrate a second high-value workflow end-to-end, extract reusable helpers and templates, update the playbook from production experience, and select the next wave from measured outcomes.

#### Playbook 9: Closing Advice for Long Migrations {.unnumbered}

The biggest lesson across successful migrations is straightforward: do not optimise for ideological purity. Optimise for reliable outcomes, maintainable systems, and analyst trust.

Keep the parts of your R practice that are genuinely strong, including disciplined transformation logic, clear naming and metric semantics, honest model validation, and communication-quality visuals. Then adopt the parts of Python that solve the problems you actually face: explicit contracts and interfaces, execution control with error handling and retries, scalable packaging of reusable components, and production-oriented model and pipeline tooling.

If you combine those wisely, your team does not lose identity by migrating. It upgrades capability.

### Extended Deep Dives: The Stuff That Usually Decides Whether Migration Succeeds

These deep dives cover the execution details that determine whether a long migration remains maintainable.

#### Deep Dive 1: Turning Notebook Logic Into Maintainable Python Modules {.unnumbered}

Notebook exploration is productive, but migration often fails at the notebook-to-module boundary when workflow boundaries remain implicit.

A good migration habit is to treat notebooks as hypothesis workspaces, not as ownership boundaries. When a transformation or model behaviour is stable enough that someone else depends on it, move it to a module with explicit inputs and outputs. Keep the notebook as a narrative and visual explanation layer, but let the reusable logic live in code that can be imported, tested, linted, and versioned.

Concretely, if a notebook cell does three things, split them:

- data loading and normalisation
- transformation and feature derivation
- chart/model output generation

Then move each into named functions.

```python
def load_transactions(path):
    df = pd.read_parquet(path)
    df["txn_date"] = pd.to_datetime(df["txn_date"], utc=True)
    return df


def build_monthly_features(df):
    if df[["customer_id", "txn_date", "amount"]].isna().any().any():
        raise ValueError("missing transaction key, date or amount")
    out = (
        df
        .assign(month=lambda d: pd.to_datetime(
            d["txn_date"].dt.strftime("%Y-%m-01"), utc=True
        ))
        .groupby(["customer_id", "month"], as_index=False)
        .agg(revenue=("amount", "sum"), orders=("amount", "size"))
    )
    out["aov"] = out["revenue"] / out["orders"].clip(lower=1)
    return out


def make_churn_plot(frame):
    ax = sns.lineplot(data=frame, x="month", y="churn_rate", linewidth=1.8)
    ax.set_title("Monthly Churn Rate")
    return ax
```

One subtle but important difference from many R workflows is import behaviour. In Python, module import side effects can create surprising runtime issues if code executes at import time. Keep module-level definitions lightweight and avoid heavy I/O or model loading outside explicit function calls. This becomes especially important for multiprocessing, where module import behaviour is part of worker bootstrapping.

A practical migration policy that works well is:

1. no heavy execution at import time
2. notebook cells may call modules, modules should not depend on notebook state
3. every production transformation function has a unit test and one realistic fixture

Another tip that pays off quickly: add one "trace mode" argument to key pipeline functions. In trace mode, log input shape, output shape, and key null rates. During migration, this gives you fast parity visibility without opening a debugger every time.

```python
def build_monthly_features(df, trace=False):
    if trace:
        print(f"input rows={len(df)}")
    out = ...  # Insert the aggregation above here.
    if trace:
        print(f"output rows={len(out)}")
        print(out[["revenue", "orders"]].isna().mean())
    return out
```

Notebook productivity is useful; durable migration requires module boundaries, import discipline, and traceability.

#### Deep Dive 2: Feature Engineering Governance and Versioning {.unnumbered}

Experienced R teams usually have rich feature logic spread across scripts, SQL snippets, and analyst conventions. During migration, one of the largest hidden risks is "semantic drift" where feature names stay the same but definitions quietly change.

Python does not cause this risk. Migration pressure exposes it.

The practical fix is to treat feature engineering as a versioned interface. If a feature definition changes, that should be a deliberate version event, not an accidental side effect of refactoring.

A simple convention can save huge time:

- keep feature builders in one module per domain
- include docstrings that define feature semantics in plain language
- add one parity test per critical feature against a frozen reference dataset

Example feature module pattern:

```python
def feature_recency_days(df, as_of_col="as_of_date", event_col="txn_date"):
    """Days since most recent event per entity relative to as_of_date.

    Supply one already selected latest event per customer and scoring instant.
    Both timestamp columns must use UTC. Count complete elapsed days.
    """
    if df[[as_of_col, event_col]].isna().any().any():
        raise ValueError("missing scoring instant or event date")
    if (df[event_col] > df[as_of_col]).any():
        raise ValueError("event after scoring instant")
    out = df.copy()
    out["recency_days"] = (out[as_of_col] - out[event_col]).dt.days
    return out
```

During migration, compare a floating-point feature against the frozen R baseline by explicit business key, not by incidental dataframe index:

```python
import numpy as np
import pandas as pd
from pandas.api.types import is_dtype_equal, is_float_dtype


def assert_feature_close(py, r, keys, col, atol=1e-9, rtol=0.0):
    keys = list(keys)
    if not (np.isfinite(atol) and np.isfinite(rtol) and atol >= 0 and rtol >= 0):
        raise ValueError("tolerances must be finite and nonnegative")
    if not keys or len(set(keys)) != len(keys) or col in keys:
        raise ValueError("supply distinct business keys and a separate feature")
    for frame in (py, r):
        if not frame.columns.is_unique or frame.empty:
            raise ValueError("frames must have unique columns and contain rows")
        if frame[keys].isna().any().any() or frame.duplicated(keys).any():
            raise ValueError("business keys must be nonmissing and unique")
        dtype = frame[col].dtype
        if not is_float_dtype(dtype):
            raise TypeError("this helper expects floating-point features")
        numpy_dtype = np.dtype(getattr(dtype, "numpy_dtype", dtype))
        if numpy_dtype.itemsize > 8:
            raise TypeError("floating-point features must be at most 64-bit")
    if any(not is_dtype_equal(py[k].dtype, r[k].dtype) for k in keys):
        raise TypeError("business key types must match")
    matched = py[keys + [col]].merge(
        r[keys + [col]], on=keys, how="outer", validate="one_to_one",
        indicator=True, suffixes=("_py", "_r"),
    )
    if not matched["_merge"].eq("both").all():
        disputed = matched.loc[matched["_merge"] != "both", keys + ["_merge"]]
        raise AssertionError(f"unmatched keys: {disputed.head(1).to_dict('records')}")
    left = matched[col + "_py"].to_numpy(dtype=float, na_value=np.nan)
    right = matched[col + "_r"].to_numpy(dtype=float, na_value=np.nan)
    mismatched = np.isnan(left) != np.isnan(right)
    if mismatched.any():
        key = matched.loc[mismatched, keys].head(1).to_dict("records")
        raise AssertionError(f"feature {col} missingness differs at {key}")
    present = ~np.isnan(left)
    if not (np.isfinite(left[present]).all() and np.isfinite(right[present]).all()):
        raise AssertionError(f"feature {col} contains infinity")
    differs = present & ~np.isclose(left, right, atol=atol, rtol=rtol)
    if differs.any():
        key = matched.loc[differs, keys].head(1).to_dict("records")
        raise AssertionError(f"feature {col} outside tolerance at {key}")


assert_feature_close(python_features, r_baseline, ["customer_id", "as_of_date"],
                     "monthly_revenue", atol=1e-9)
```

The recency helper subtracts dates after selection. It cannot identify the latest eligible event by itself. Select that event using the scoring cut and the data availability rule before calling it.

The comparison expects the same nonmissing, unique key types and floating-point feature columns of at most 64 bits on both sides; normalise representations deliberately before calling it. It checks key sets and missingness before comparing finite values with absolute tolerance `1e-9` and zero relative tolerance. Matching all-missing features pass the value check; decide separately whether that is acceptable for the feature. Compare categorical or exact integer features with an appropriate exact check instead. For example, `[1.0, missing]` versus `[1.0, 99.0]` fails on missingness, and a missing or extra business key fails even if the remaining values agree.

Another high-value strategy is to separate "raw feature columns" from "model-ready feature columns". In many legacy R pipelines, these phases blur together. In Python migrations, making the separation explicit improves reuse and debugging. Raw features are often stable across many downstream models. Model-ready transformations (scaling, encoding, clipping) may vary by model family and should be versioned independently.

Finally, if you have multiple analysts adding features, define a lightweight feature review template:

- business meaning
- mathematical definition
- expected null behaviour
- expected range
- known failure modes

This is the analytics equivalent of API review. It sounds formal. It prevents chaos.

#### Deep Dive 3: Modelling Architecture Choices and Their Organisational Consequences {.unnumbered}

Tool selection is never purely technical. It shapes who can review, maintain, and trust the system.

For R-heavy teams, keep an inference-facing path in statsmodels and an operations-facing path in sklearn. The two paths serve different review and deployment needs.

The inference-facing path helps analysts and statisticians evaluate coefficients, standard errors, and diagnostics in a language they recognise. The operations-facing path helps engineers deploy consistent preprocessing and scoring behaviour with explicit input and output contracts.

You can even formalise the relationship between the two:

- formula model for interpretive review
- sklearn pipeline for production scoring
- periodic parity checks on ranking and calibration

That approach lowers social friction between analyst and engineering groups.

A common question is whether this creates maintenance overhead. It can, if unmanaged. The way to keep it sane is to share feature generation and data splits across both paths. The "dual path" should diverge only where model API needs diverge.

Another often-overlooked choice is where to put preprocessing logic. In R workflows, some preprocessing lives in pipeline code and some inside modelling formulas. In Python, decide explicitly:

- if you need reproducible deployment and scoring consistency, keep preprocessing inside sklearn pipelines
- if you need high interpretability and formula transparency for review, keep transformation intent explicit in statsmodels data prep and formulas

One more organisational consequence: model artefact lifecycle. Python teams often mature faster when they treat model artefacts (coefficients, encoders, thresholds, calibration objects) as versioned outputs with metadata. In R, this may already exist informally through scripts and saved RDS objects. During migration, make it explicit.

Artefact metadata worth storing:

- training data snapshot ID
- feature set version
- random seed and split config
- metric summary
- threshold policy
- calibration method

This metadata is what makes postmortems and reproducibility practical months later.

#### Deep Dive 4: Diagnostics Beyond the Usual Happy Path {.unnumbered}

Most migration guides show a clean model fit and a few metrics. Real systems need deeper diagnostics, especially when model outputs drive decisions.

For OLS-style workflows, residual inspection is only the starting point. You also need to think about leverage points, influence, heteroskedasticity, and whether transformed terms are carrying the signal you think they are.

In Python, you can pull influence diagnostics from statsmodels:

```python
influence = fit.get_influence()
leverage = influence.hat_matrix_diag
cooks_d = influence.cooks_distance[0]
```

This gives you direct handles for cases where a small subset of rows dominates parameter behaviour.

For GLMs and classification, calibration and subgroup behaviour are often more important operationally than global summary metrics. A model with good global AUC can still underperform materially on specific segments that matter to the business.

Start with a single held-out population. The key combines the customer and the UTC scoring instant because one customer can appear in more than one period. The split assigns equality to the test set. At evaluation time, the future outcome must have become observable for every test row. Check label availability separately when constructing the training data.

For a fitted classifier, call `score_holdout(model, test, predictors)` with the feature columns used for fitting. Keep the keys beside each prediction. In the replay below, a frozen score table exercises exact boundaries independently of any particular fitted model. The same join checks both sources of scores. Equal lengths alone cannot detect a missing key replaced by a different one.

```python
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
```

The [score intervals](https://pandas.pydata.org/docs/reference/api/pandas.cut.html) include zero and close on the right, so 0 and 0.20 both fall in the first band. With [grouping](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html), `observed=True` reports occupied combinations and `dropna=False` retains customers with a missing segment. A missing segment is visible here because we are auditing an existing population. In the retention pipeline a segment is required to select the model.

The monthly report counts positives and negatives before calling [the AUC metric](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html). AUC measures the proportion of positive–negative pairs ranked correctly, with half credit for a tie. A month with only one class has no such pairs. The report marks its AUC as undefined and names the absent class. Both reports account for the same rows.

Another practical diagnostic for migration projects is "R-versus-Python disagreement analysis". Instead of only comparing aggregate metrics, identify rows where model outputs differ materially and inspect feature-level causes.

```python
cmp = compare_df.assign(delta=lambda d: (d["score_py"] - d["score_r"]).abs())
top = cmp.sort_values("delta", ascending=False).head(100)
```

Reviewing top disagreements often reveals one of three things:

- encoding mismatch
- missing-value treatment mismatch
- subtle feature timing mismatch

These are fixable once visible.

In short, diagnostics should be treated as migration scaffolding, not optional polish. If you invest in them early, confidence builds quickly.

#### Deep Dive 5: Temporal Data, Leakage, and Honest Backtesting {.unnumbered}

Time-aware modelling is where migrations often accidentally overstate gains. It is very easy to create leakage when feature generation and split policy are not tightly controlled.

In R, many teams have hard-earned intuition for this. Keep that discipline and make it explicit in Python code.

The split above uses 1 January 2025 at midnight UTC. A feature must have been available at its scoring instant, and any training outcome must have been available by the training cut. If a label takes a month to mature, an earlier scoring date alone cannot establish that the label was ready. Allow for that delay when selecting training rows.

Run this replay after the preceding definitions. The seven dated observations and six frozen scores are synthetic. They test evaluation mechanics. The single pre-cut row would be insufficient to train a classifier. The complete executable experiment is `examples/temporal_evaluation.py`.

```python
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
```

Customer 10 precedes the cut. Customer 11 falls exactly on it and enters the test set. Of the six held-out rows, two are in segment A's first band. One churned, so its observed rate is 0.5. Customer 13 has no segment and remains visible in the second band. Increasing customer 12's score from 0.20 to 0.21 moves that positive outcome to the second band, leaving a rate of zero in A's first band. Both reports still account for six observations.

In January both positives score above the sole negative, so AUC is 1. If the negative's score rises to 0.20, one pair ties and the other stays correctly ordered. AUC falls to 0.75. February has three positives and no negatives, so its AUC is undefined. With only negatives the reason becomes "no positives". These toy counts illustrate the calculation and its boundary. They provide no assurance of calibration or stability.

A final temporal recommendation: keep one frozen "simulation replay" dataset for regression testing. Whenever feature logic changes, rerun the same historical windows and verify metric movement is expected. This is incredibly useful for avoiding accidental regressions while still allowing iterative improvement.

#### Deep Dive 6: Productionizing Parallel Workflows Without Creating Ops Debt {.unnumbered}

Parallel execution is seductive because speedups are visible. It is also where hidden ops debt can explode if process design is weak.

Split responsibilities between these components:

- worker code is deterministic and stateless
- orchestration code handles retries, scheduling, and run metadata
- persistence boundaries are explicit and resumable

If you blend all three concerns in one script, failures become hard to recover and hard to reason about.

One practical architecture is run-folder isolation. For each run, write inputs, logs, partial outputs, and final manifests into a run-specific directory. This makes reruns and incident triage much easier.

```text
runs/
  2026-07-31T23-10-00Z/
    config.json
    tasks.parquet
    logs.jsonl
    outputs/
    manifest.json
```

Then make workers idempotent by design. If a task output already exists and integrity checks pass, worker should skip rather than recompute. That single behaviour often saves huge compute during retries.

Another concern is queue starvation and hot partition imbalance. If one partition is vastly larger, tail latency dominates. Add basic partition stats before dispatch and split oversized partitions proactively.

```python
stats = tasks.groupby("partition_id", as_index=False).agg(rows=("id", "size"))
```

Use this to rebalance before scheduling.

On retries, avoid immediate retry storms. Use backoff and cap attempts. Also log retry reason classes so you can distinguish flaky infrastructure from deterministic data errors.

Lastly, think about operator ergonomics. A run that is technically correct but operationally opaque is still a liability. Expose simple run summaries automatically:

- tasks submitted
- tasks succeeded
- tasks failed
- retries attempted
- wall-clock runtime
- output row counts

Teams trust pipelines they can observe.

#### Deep Dive 7: A Practical Field Checklist for Your Next 90 Days {.unnumbered}

<!-- markdownlint-disable-next-line MD051 -->
Use the [12-week migration plan](#playbook-8-a-12-week-intensive-program-to-reach-stable-python-fluency) as the field checklist. Its sequence combines frozen baselines and keyed parity, explicit feature and model contracts, measured performance work, operational ownership, and a second workflow that tests whether the resulting practices are reusable. Adjust the pace to the team and record which gates remain incomplete.

### Extended Worked Scenarios: From Analyst Workflow to Production Workflow

The following scenarios connect the patterns to realistic migration decisions. Start with Scenario 1 for parity, Scenario 3 for ingestion, Scenario 5 for ongoing validation, or Scenario 7 for KPI governance.

#### Scenario 1: You Need a Monthly Churn Scorecard That Leadership Already Trusts {.unnumbered}

Leadership trusts the scorecard's trends, thresholds, and visual language. Preserve those semantics while making implementation safer and more observable.

Define what counts as churn, which lookback window sets feature recency, which segments are included or excluded, how missing periods are handled, and what thresholds trigger actions.

Then build a parity harness with frozen input snapshots and baseline R outputs.

```python
baseline = pd.read_parquet("baseline/churn_scorecard_r.parquet")
candidate = run_python_scorecard(input_snapshot)

assert baseline.shape == candidate.shape
assert set(baseline.columns) == set(candidate.columns)
```

Shape and aggregate averages alone cannot establish parity: different business keys or offsetting segment errors can produce the same shape and mean. Reuse `assert_feature_close` from the feature-module example above for each floating-point metric, keyed by month and segment. It requires unique, nonmissing keys, validates an outer match and missingness, and asserts the stated tolerance for each matched value.

```python
metrics = ["churn_rate", "retention_rate", "high_risk_share"]
for metric in metrics:
    assert_feature_close(candidate, baseline, ["month", "segment"],
                         metric, atol=1e-6, rtol=0.0)
```

Choose tolerances and missing-value policy with the scorecard owner; as noted above, the helper allows matching missing values. Use aggregate summaries as diagnostics after the keyed checks, not as a substitute. When segment parity fails, investigate causes such as:

- category encoding mismatch
- date boundary mismatch
- segment inclusion/exclusion mismatch

Fix those before touching model complexity.

Now move to visual parity. You are not trying to clone pixels exactly. You are preserving visual semantics and message reliability.

```python
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=candidate, x="month", y="churn_rate", hue="segment", ax=ax)
ax.set_title("Monthly Churn Rate by Segment")
ax.set_ylabel("Churn Rate")
ax.set_xlabel("Month")
```

The key review question with stakeholders should be: "Does this chart support the same decision quality as before?" not "Does every hex colour match?" If you preserve decision quality and explain intentional visual changes, trust usually holds.

Finally, add operational checks that legacy R workflows often had implicitly but not explicitly: row-count checkpoints at major joins, null-rate checks on critical features, threshold-drift warnings, and run metadata that records timestamp, input snapshot ID, and code version.

Those checks can catch regressions and drift that the legacy pipeline did not expose.

#### Scenario 2: You Are Migrating a Financial Reporting Workflow With Strict Auditability {.unnumbered}

Financial reporting migrations create a different kind of pressure. Here, tiny numeric discrepancies can trigger lengthy audits. You need not only correctness but also a clean evidence trail.

In these contexts, one very effective strategy is dual-run mode for a fixed period. Run R and Python in parallel, store outputs side-by-side, and automate diff reports. Do not rely on ad-hoc manual checks.

Start with deterministic controls: a fixed input snapshot per run, explicit timezone handling, explicit rounding policy, and stable currency-conversion reference data.

Then reconcile report rows by their business keys. For a floating-point amount, the same helper validates key uniqueness, nonmissing keys, matching key sets and missingness before asserting the agreed tolerance. Here the tolerance is illustrative; financial systems may instead require exact integer minor units or decimal arithmetic and a corresponding exact comparison.

```python
keys = ["account", "period"]
assert_feature_close(report_py, report_r, keys, "amount", atol=0.005, rtol=0.0)
recon = report_r.merge(
    report_py, on=keys, how="outer", validate="one_to_one",
    indicator=True, suffixes=("_r", "_py"),
)
recon["diff"] = recon["amount_py"] - recon["amount_r"]
summary = recon["diff"].describe()
top_abs = (recon.assign(abs_diff=lambda d: d["diff"].abs())
           .sort_values("abs_diff", ascending=False).head(50))
```

The helper raises before the diagnostic report if keys, missingness or values fail; capture those failures separately when an audit needs a discrepancy report rather than a passing-only summary. For line-item reconciliation, define a unique line-item key and apply the same contract at that grain.

A frequent source of financial drift during migration is floating-point handling in multi-step calculations. You can reduce noise by applying explicit rounding at business-defined boundaries rather than only at final outputs.

```python
df["tax_amount"] = (df["net_amount"] * df["tax_rate"]).round(2)
```

Another source is join multiplicity changes. Always use join validation where possible:

```python
tx = tx.merge(dim_accounts, on="account_id", how="left", validate="many_to_one")
```

If this fails, treat it as a data contract break, not a temporary nuisance.

For auditability, produce run manifests automatically with run ID, input snapshot ID, code commit hash, critical metric checksums, and reconciliation summary statistics.

These manifests become the backbone of incident review and external assurance.

One more practical lesson: keep human-readable reconciliation narrative. A short markdown summary per run that says "what changed and why" is often more useful than raw diff tables for decision-makers.

#### Scenario 3: You Need High-Volume API Ingestion With Downstream Modelling {.unnumbered}

Some R teams migrate because upstream data acquisition has outgrown current tooling comfort. Maybe you are pulling large API volumes daily, normalising payloads, and feeding feature pipelines.

Python can excel here, but only if you separate concerns cleanly across ingestion reliability, payload normalisation, feature derivation, and model scoring.

If these are entangled, retries and debugging become painful.

For ingestion, thread pools are often a pragmatic first move. Keep request logic small, timeout-aware, and structured.

```python
def fetch_payload(url):
    try:
        r = requests.get(url, timeout=15)
        r.raise_for_status()
        return {"ok": True, "json": r.json(), "error": None}
    except Exception as exc:
        return {"ok": False, "json": None, "error": str(exc)}
```

Dispatch with a thread pool and write raw payload logs immediately so reruns can avoid repeated network cost where policy permits.

Then normalise payloads into stable schemas. This is where many migrations get messy because JSON structures vary across edge cases. Build explicit extraction helpers and fail with context when required fields are absent.

```python
def require_field(d, key, context):
    if key not in d:
        raise KeyError(f"missing key={key} context={context}")
    return d[key]
```

Now move into feature derivation. Do not put complex feature logic in the same module as network code. Keep transformation code independent so it can be tested offline with fixture payloads.

For scoring, batch at stable boundaries. If model scoring is CPU-heavy, hand off normalised batches to process pools. If scoring is lightweight but high-throughput, vectorized batch scoring in one process may outperform naive multiprocessing due to lower serialisation overhead.

A useful production check is ingestion-to-score latency by stage. Track median and p95 separately for fetch, normalise, feature build, score, and persist so optimisation work stays evidence-driven.

Without stage-level latency, you cannot optimise rationally.

Finally, establish replayability. If a downstream bug is found, you should be able to replay from persisted normalised payloads without re-calling external APIs. This is one of the most practical reliability upgrades Python migrations can deliver.

<!-- vale House.HeadingCase = NO -->
#### Scenario 4: You Need to Explain Model Decisions to Non-Technical Stakeholders {.unnumbered}
<!-- vale House.HeadingCase = YES -->

Many migrations fail socially, not technically. A new Python model might be statistically stronger, but stakeholders do not trust it if explanations are unclear.

For inference-style communication, formula models are still your friend. Use statsmodels outputs to provide familiar narratives about direction and magnitude of effects, confidence intervals, and significance context where appropriate.

Suppose the fitted log-odds coefficient for recency is +0.13 per day. Holding the other predictors fixed, one additional day multiplies the estimated odds of churn by exp(0.13), about 1.14. The probability change depends on the starting probability. A coefficient change of +0.13 alone cannot tell you the direction of the association. For example, a move from −0.20 to −0.07 still gives lower estimated odds for each additional day. Assess practical importance using the uncertainty and the decision context.

For prediction workflows, use model-agnostic explanation summaries where helpful, but keep them grounded in business variables, not only abstract importance charts.

You can also generate local explanation snapshots for representative cases:

```python
examples = scored_df.sort_values("churn_risk", ascending=False).head(20)
```

Then annotate key feature values that drove ranking.

A communication pattern that works well is three-view reporting: an executive summary focused on decision impact, an analyst summary focused on metrics and calibration, and a technical appendix covering model specification, diagnostics, and run metadata.

This prevents one audience from forcing all others into the wrong abstraction level.

Another tip: preserve naming continuity from legacy reports. If a metric has been called "At-Risk 30D" for years, keep that name unless there is a compelling reason to change it. Renaming during migration creates avoidable confusion.

#### Scenario 5: You Need Continuous Validation After Migration, Not Just at Cutover {.unnumbered}

Many teams treat migration as done once outputs match at launch. That is risky. Data systems evolve, dependencies update, and behaviour drifts.

A mature migration posture includes ongoing validation checks after cutover.

At minimum, keep scheduled checks for schema-contract adherence, key metric parity envelopes versus historical baselines, runtime and memory SLO compliance, model calibration drift, and segment-level output stability.

Build these checks into CI/CD and runtime jobs, not manual dashboards that people may forget to inspect.

For model-serving workflows, keep champion/challenger capability where practical. This lets you test improvements without destabilising primary outputs.

You can also keep a small "sentinel dataset" with known expected outputs and run it on every deployment. For the earlier transformation pipeline, freeze the inputs and expected results with the same ordered `steps` used for the live run.

```python
sentinel_in = pd.read_parquet("tests/sentinel_input.parquet")
sentinel_out = run_pipeline(sentinel_in, steps)
expected = pd.read_parquet("tests/sentinel_expected.parquet")
assert sentinel_out.equals(expected)
```

As workflows grow, exact equality may be too strict for floating-point-heavy paths. In that case, move to tolerance-based comparisons with clear per-metric bounds.

The long-term message is simple: migration quality is a sustained practice, not a one-time milestone.

#### Scenario 6: What to Do When You Genuinely Hit a Hard Edge {.unnumbered}

Sometimes migration friction is not a process issue. It is a real ecosystem edge: a specialised R package with no mature Python equivalent, a mixed-model structure that is hard to reproduce exactly, or a visualisation extension with no direct analog.

When this happens, avoid ideological arguments and use a decision matrix: keep the component in R behind an interoperable boundary, re-implement approximately in Python with documented trade-offs, or replace the requirement with an alternative that still satisfies business outcomes.

The right answer depends on maintenance burden, risk profile, and strategic direction.

For many teams, a hybrid architecture is the best near-term path. Keep rare specialist components in R while migrating high-throughput and integration-heavy components to Python. Over time, revisit as ecosystems evolve.

This is not failure. It is disciplined engineering prioritisation.

#### Scenario 7: Measuring Migration Success With the Right KPIs {.unnumbered}

If you do not define migration success metrics, progress assessments become opinion-based.

Useful KPIs include parity quality as percent of workflows within tolerance, delivery velocity as migration PR cycle time, reliability as post-cutover incident count and severity, performance as targeted runtime and memory gains, maintainability as test coverage and review latency, and team capability as the number of contributors confidently owning migrated paths.

Keep these KPIs visible in periodic review and connect them to wave planning. This helps leadership see that migration is producing durable operational value, not just technical novelty.

To make this actionable, define one measurement owner and one reporting cadence. For example, publish a weekly migration scorecard with threshold bands for each KPI and a short commentary on drivers of movement. This avoids the common failure mode where KPIs are listed once and never operationalized.

A lightweight schema for KPI tracking can live in a single table with columns such as `week_start`, `workflow`, `kpi_name`, `kpi_value`, `target`, and `status`. Once the data shape is stable, you can produce an executive summary automatically and keep migration governance evidence-based rather than anecdotal.

#### From Verb-Centric Pipelines to Boundary-Centric Pipelines {.unnumbered}

In tidyverse-heavy work, you often think in terms of clean verb flow: select, filter, mutate, summarise, join, arrange. The readability is in the sequence. In Python, readability often comes from boundaries: clear function names, explicit contracts, explicit shape changes, and explicit assignment points.

Neither is better by default. They optimise for different pressures. Verb-centric style shines for quick exploratory transformation reasoning. Boundary-centric style shines when many contributors must maintain logic over time.

The practical migration move is not to abandon one for the other. It is to blend them. Use method chains where local clarity is high, then break out to named functions at boundaries where contracts matter.

If you keep that blend in mind, Python will feel much more natural much more quickly.

<!-- vale House.HeadingCase = NO -->
#### From "Tidy Evaluation Magic" to Explicit Parameter Passing {.unnumbered}
<!-- vale House.HeadingCase = YES -->

R and tidy evaluation let you write highly expressive code that feels close to a domain language. Python generally avoids that style and prefers explicit object and parameter passing.

At first this can feel like losing elegance. In larger systems, explicitness has benefits:

- easier static analysis
- clearer call signatures
- fewer hidden scoping surprises

When porting code, ask yourself: "What implicit context did this R expression rely on?" Then turn that context into explicit function arguments in Python.

```python
def summarize_by(frame, group_cols, value_col):
    return (
        frame.groupby(group_cols, as_index=False)
             .agg(total=(value_col, "sum"), avg=(value_col, "mean"))
    )
```

This kind of explicit signature is easy to test and easy to reuse.

#### From Flexible Type Coercion to Deliberate Type Contracts {.unnumbered}

R users often develop strong intuition for coercion behaviour through long practice. Python data workflows can be less forgiving when types are ambiguous, especially with object dtype columns and mixed values.

A simple but important migration habit is to make type contracts explicit near ingest boundaries. Do not wait until downstream failures to discover that an ID column was read as float or string inconsistently.

```python
schema = {
    "customer_id": "Int64",
    "segment": "string",
    "orders": "Int64",
    "revenue": "float64",
}

df = df.astype(schema)
```

Type contracts are one of the highest-leverage reliability tools you can adopt during migration.

#### From "One Statistical Culture" to "Two Complementary Modelling Cultures" {.unnumbered}

In R, many teams experience modelling and inference as one continuous culture, even when packages differ. In Python, the split between inference-oriented and prediction-oriented tooling is more explicit. That can feel fragmented until you realise it maps nicely to real organisational roles.

Use statsmodels when you need interpretability artefacts that analysts trust: formula notation, coefficient tables, robust SE options, and familiar summary objects.

Use sklearn when you need deployable, reproducible prediction pipelines with explicit preprocessing and model selection machinery.

You do not have to pick a religion. You can run both intentionally in one workflow.

<!-- vale House.HeadingCase = NO -->
#### From "Single-Language Confidence" to "Hybrid-System Confidence" {.unnumbered}
<!-- vale House.HeadingCase = YES -->

A lot of migration anxiety comes from feeling you must choose one language and abandon the other immediately. In reality, high-performing teams often run hybrid systems for meaningful periods, and that is fine.

The key is clean boundaries. If R and Python components exchange well-defined artefacts and validation checks are explicit, hybrid operation is not technical debt by default. It is an execution strategy.

The danger is not hybrid architecture. The danger is fuzzy contracts and undocumented assumptions.

<!-- vale House.HeadingCase = NO -->
#### From "Quick Local Script" to "Explicit Operational Envelope" {.unnumbered}
<!-- vale House.HeadingCase = YES -->

R practitioners who have shipped serious workflows already know that local success is not production success. Python just makes that distinction harder to ignore because tooling surfaces operational details early.

A healthy migration mindset is to define an operational envelope for each critical workflow:

- expected runtime
- memory ceiling
- failure tolerance
- retry policy
- output freshness SLA

Then test against that envelope, not only against correctness metrics.

If your Python workflow is "correct" but misses runtime and reliability targets, it is not ready yet.

<!-- vale House.HeadingCase = NO -->
#### From "Manual Diagnostics" to "Programmatic Diagnostics" {.unnumbered}
<!-- vale House.HeadingCase = YES -->

Many experienced analysts can diagnose issues quickly by eyeballing tables and charts. Keep that skill, but augment it with programmable diagnostics so checks run consistently.

```python
def quick_quality_report(frame):
    return {
        "rows": len(frame),
        "null_rates": frame.isna().mean().to_dict(),
        "dup_rate": frame.duplicated().mean(),
    }
```

This is not about replacing expertise. It is about making expertise repeatable at scale.

<!-- vale House.HeadingCase = NO -->
#### From "Parallel Means Faster" to "Parallel Means Trade-Offs" {.unnumbered}
<!-- vale House.HeadingCase = YES -->

In migration conversations, "let's parallelize it" is often treated as a universal speed solution. In Python, the performance truth is more conditional.

Parallelism helps when:

- tasks are independent
- compute per task is substantial
- data movement cost is controlled
- failure handling is structured

Parallelism hurts when:

- task payloads are tiny
- serialisation dominates runtime
- observability is missing
- retry behaviour is naive

Treat parallelism as an engineering design choice, not a checkbox.

#### From "Code Style Preference" to "Shared Team Operating Language" {.unnumbered}

A migration that lasts needs a shared operating language. This is more than lint rules. It includes naming conventions, validation expectations, failure semantics, and review criteria.

When teams skip this layer, every PR reopens foundational debates. When teams define it, review quality improves and velocity stabilises.

You can start small. Write one page with answers to these questions:

- what does parity mean for us?
- what is our null policy?
- where do transformation functions live?
- what testing is mandatory?
- what makes a migrated workflow "done"?

Then use that page during reviews. This alone can reduce migration thrash dramatically.

<!-- vale House.HeadingCase = NO -->
#### From "Knowledge in Heads" to "Knowledge in Artefacts" {.unnumbered}
<!-- vale House.HeadingCase = YES -->

Legacy R systems often rely on a lot of tacit knowledge held by a few experts. Migration is your chance to convert that into explicit artefacts.

Useful artefacts include:

- feature definition documents
- run manifests
- parity benchmark reports
- model review notes
- incident postmortems

This is not paperwork for its own sake. It is how you make systems maintainable when teams change.

#### The Practical Emotional Side of Migration {.unnumbered}

This part is rarely written down, but it matters. Experienced analysts can feel "de-skilled" during migration because they lose some immediate fluency. That feeling is normal and temporary.

A good team culture acknowledges this directly:

- preserve familiar concepts where possible
- celebrate parity milestones
- avoid performative language wars about tool superiority
- keep feedback factual and evidence-based

Migration quality is partly technical and partly psychological. Respect both and you move faster.

#### A Final Translation Rule of Thumb {.unnumbered}

When you are unsure how to port a piece of R workflow, ask three questions in this order:

1. What decision does this logic support?
2. What invariants must remain true for that decision to be trustworthy?
3. Which Python implementation makes those invariants easiest to test and monitor?

If you answer those questions honestly, the code choice usually becomes obvious.

That is the deepest translation from R to Python: not function names, but decision quality under change.

## Final Perspective

Your analytical decomposition, evidence-based debugging, and communication-quality output transfer directly. Python adds explicit interfaces, execution models, and failure handling.

## Further Reading

- [Python documentation](https://docs.python.org/3/): language, standard-library, and packaging references for migration work.
- [pandas user guide](https://pandas.pydata.org/docs/user_guide/): data-frame semantics, missing data, grouping, joins, and reshaping.
- [NumPy documentation](https://numpy.org/doc/stable/): array operations and numerical foundations used by many analytical packages.
- [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html): predictive modelling, validation, pipelines, and calibration.
- [statsmodels documentation](https://www.statsmodels.org/stable/index.html): formula-based statistical models, inference, and diagnostics.
- [Python concurrent execution](https://docs.python.org/3/library/concurrent.futures.html): the standard process and thread-pool interfaces discussed in the parallelism chapters.
