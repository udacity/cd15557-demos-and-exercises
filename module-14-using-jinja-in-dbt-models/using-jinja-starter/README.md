# Cleaning Dates and Toggling Grain with Jinja
*Using Jinja in dbt*

Jinja shows up in dbt in two ways, and you'll use both here:

1. a **macro** — reusable logic you call from many places, and
2. **in-model Jinja** — `var()`, expressions, and control structures written
   directly inside a model.

The library's raw loan dates arrive as **text**, and `return_date` is blank for
loans that are still out. You'll write one macro to clean any date column, reuse
it, and then build a report whose time grain you can change at run time.

## The base (already provided)

Seeds, sources, the staging models, and `int_book_loans` (one row per loan, with
the book's `genre` and the loan dates). `dbt_project.yml` loads `loan_date` and
`return_date` as text on purpose, so they genuinely need cleaning. A couple of
`return_date` values are deliberately messy - a whitespace-only entry and an
impossible date (`2026-02-30`) - so a plain `cast(... as date)` would crash on
them. Handling those cleanly is exactly what `clean_date()` is for.

## Your tasks

**1. Write the macro — `macros/clean_date.sql`.**
Open `models/staging/stg_loans.sql` first. The same cleaning expression,
`try_cast(nullif(trim(...), '') as date)`, is pasted in for both `loan_date` and
`return_date`. Move it into `clean_date(column)` so the rule lives in one place:
a blank string becomes `NULL`, and an invalid value doesn't crash the run.

**2. Reuse it — `models/staging/stg_loans.sql`.**
Replace **both** copies of the expression with calls to `clean_date()`. One macro,
two columns: that's the point of a macro. Re-run, and the results shouldn't change.

**3. Toggle the grain — `models/marts/loans_per_period.sql`.**
Count loans per time period, with the period's grain coming from a `var()`:

```sql
date_trunc('{{ var("loan_period", "month") }}', loan_date) as period
```

`var('loan_period', 'month')` defaults to monthly. Override it at run time without
editing the model:

```bash
dbt run --select loans_per_period --vars 'loan_period: week'
```

## How to run

```bash
dbt seed
dbt run
dbt show --select stg_loans --limit 10
dbt show --select loans_per_period
```

In `stg_loans`, the deliberately-messy `return_date` values come out as `NULL`, not errors - that is `clean_date()` at work. (A plain `cast(... as date)` would make `dbt show` fail on them.)

With the default grain you'll get **one January row (10 loans)**. Re-run with the
weekly grain and show it again to see it split into weeks (3, 3, 3, 1):

```bash
dbt run --vars 'loan_period: week'
dbt show --select loans_per_period --vars 'loan_period: week'
```

Pass `--vars` to `dbt show` as well: `dbt show` recompiles the model with the default grain, so without it you'd see the monthly row again even right after the weekly run.

Use `dbt compile --select loans_per_period` to see the `var()` dropped into real SQL.
