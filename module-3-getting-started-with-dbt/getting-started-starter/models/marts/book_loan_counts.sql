-- TODO: Build a mart that counts how many times each book has been loaned.
-- Requirements:
--   * Use ref() to read from stg_books and stg_loans (not the seeds directly).
--   * Return one row per book with: book_id, title, times_loaned
--
-- Hint: a LEFT JOIN from books to loans keeps books that have never been loaned.
-- (Marts are materialized as tables by default - see dbt_project.yml - so you
--  don't need to set the materialization yourself.)

-- Placeholder so the starter runs before you begin. Replace it with your model.
select 1 as placeholder
