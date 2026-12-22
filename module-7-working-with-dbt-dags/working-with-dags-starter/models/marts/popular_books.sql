{# TODO (Task 2): Build the mart model.

   Reference the intermediate model with ref() and count how many times
   each book was loaned. This adds a second edge to the DAG:
     staging -> intermediate -> mart

   Return: book_id, title, genre, loan_count
   Order by loan_count (highest first).

   Example shape:
       select ...
       from {{ ref('int_book_loans') }}
       group by ...
#}

-- Placeholder so the starter runs before you begin. Replace it with your model.
select 1 as placeholder
