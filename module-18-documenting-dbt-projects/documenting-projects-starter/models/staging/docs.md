{% docs book_id %}
The unique identifier for a book in the catalog. Loans reference this key to
say which book was borrowed.
{% enddocs %}

{# TODO: Below this comment, add a doc block named `loan_id` describing the loan
   identifier, written the same way as the `book_id` block above. Then reference
   it from schema.yml with "{{ doc('loan_id') }}".
   (Write your block OUTSIDE this comment: dbt ignores everything between {# and #}.) #}
