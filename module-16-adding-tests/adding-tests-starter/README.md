# Catching Bad Loans with Tests
*Adding Tests to dbt Models*

Tests are how dbt checks that your data is what you expect. The most common ones are **generic tests** you declare in YAML:

- `unique`: no duplicate values in a column
- `not_null`: no missing values
- `accepted_values`: values come from a known list
- `relationships`: every value exists in another model (a foreign-key check)

## The base (already provided)

Seeds, sources, the staging models, and the intermediate model. A starter `models/staging/schema.yml` already tests `stg_books.book_id` as an example.

## Your task

Extend **`models/staging/schema.yml`** with three more tests:

1. On `stg_books.genre`, an `accepted_values` test allowing only `Mystery`, `Fiction`, `Technical`.
2. On `stg_loans.loan_id`, `unique` and `not_null`.
3. On `stg_loans.book_id`, a `relationships` test pointing at `stg_books.book_id`, so every loan refers to a real book.

## How to run

```bash
dbt seed
dbt run
dbt test
```

All tests should **pass** against the provided data.

To see a test fail on purpose, change a book's `genre` in `seeds/raw/raw_books.csv` to something not in the allowed list, like `Poetry`, then re-seed and re-test:

```bash
dbt seed
dbt test
```

The `accepted_values` test now fails. Change the genre back and re-seed once more to restore:

```bash
dbt seed
dbt test
```

The `dbt seed` step is essential: editing the CSV doesn't change the database until you re-seed, so without it `dbt test` would keep checking the old data and nothing would fail.
