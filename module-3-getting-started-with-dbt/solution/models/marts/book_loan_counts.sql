-- One row per book with its total number of loans.
-- Materialized as a table via the marts folder default in dbt_project.yml.

select
    b.book_id,
    b.title,
    count(l.loan_id) as times_loaned
from {{ ref('stg_books') }} as b
left join {{ ref('stg_loans') }} as l
    on b.book_id = l.book_id
group by b.book_id, b.title
