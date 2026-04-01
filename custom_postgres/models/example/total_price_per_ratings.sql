{% set ratings = ['G', 'PG', 'PG-13', 'R'] %}

SELECT
    {% for rating in ratings %}
    SUM(case when rating = '{{ rating }}' then price else 0 end) as {{ rating | replace('-', '_') }}_price
    {% if not loop.last %},{% endif %}
    {% endfor %}
FROM films


