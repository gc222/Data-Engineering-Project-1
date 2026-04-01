-- a macro is a function in dbt using a .sql file and jinja syntax
{% macro generate_film_ratings() %}
     
-- CTE return films with ratings and custom rating label based on user_rating value
WITH films_with_ratings AS (
    SELECT
        film_id,
        title,
        release_date,
        price,
        rating,
        user_rating,
        {{ generate_ratings() }}
    FROM {{ ref('films') }}
),

-- join films with actors using bridge table film_actors
films_with_actors AS (
    SELECT
        f.film_id, 
        f.title,
        STRING_AGG(a.actor_name, ',') AS actors
    FROM {{ ref('films') }} f
    LEFT JOIN {{ ref('film_actors') }} fa ON f.film_id = fa.film_id
    LEFT JOIN {{ ref('actors') }} a ON fa.actor_id = a.actor_id
    GROUP BY f.film_id, f.title
)

SELECT 
    fwr.*,
    fwa.actors
FROM films_with_ratings fwr
JOIN films_with_actors fwa ON fwr.film_id = fwa.film_id

{% endmacro %}