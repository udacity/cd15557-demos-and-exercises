# Building a Book Summary Mart
*Building Business-Facing Models in dbt*

Staging and intermediate models are shaped for *engineers*. A **business-facing model** (a mart) is shaped for *people who read the data*: analysts, librarians, managers. It has a clear name, only the columns they care about, friendly labels, and no surprising nulls.

## The base (already provided)

- Seeds, sources, and the staging models (`stg_books`, `stg_loans`, `stg_genre_categories`).
- The intermediate model `int_book_loans` (one row per loan, enriched with book details).

## Your task

Build one business-facing mart: **`models/marts/book_summary.sql`**.

It should have **one row per book, including books that were never loaned**, with these columns:

| Column | Meaning |
|---|---|
| `book_id` | Book identifier |
| `title`, `author`, `genre` | Book details |
| `category` | Friendly grouping from `stg_genre_categories` |
| `times_loaned` | How many times the book was loaned (`0` if never) |
| `copies_on_loan` | Loans not yet returned (`return_date` is null) |

Then **materialize the mart as a table**. Marts default to views, but a business-facing table that analysts and BI tools query often should be a table so reads are fast. Add a `config()` block at the top of the model:

```sql
{{ config(materialized='table') }}
```

Tips:
- Start from `stg_books` so every book shows up, then `LEFT JOIN` the rest.
- Aggregate loans from `int_book_loans` per `book_id`.
- Wrap the counts in `coalesce(..., 0)` so a book with no loans reads `0`.
- Reference every upstream model with `ref()`.

## How to run

```bash
dbt seed
dbt run --select +book_summary
dbt show --select book_summary --limit 10
```

The leading `+` builds `book_summary` together with everything upstream of it (its staging and intermediate models), so it works from a fresh database. Without the `+`, dbt tries to build only `book_summary` and fails because the staging models it reads don't exist yet.

`dbt show` previews the rows. You should see all 6 books, including ones never loaned (they read `0`). A plain preview truncates wide tables, so add `--output json` if you want to see every column.

Check your materialization in the `dbt run` output. It should report `book_summary` as a **table** model, and the final summary line should read `1 table model, 4 view models`. If it reads `5 view models` instead, your `config()` block isn't being picked up.
