CREATE VIEW view_dim_artists AS
SELECT *
FROM dim_artists;

CREATE VIEW view_dim_dates AS
SELECT
    date_id,
    date,
    year,
    month,
    day,
    quarter,
    day_of_week,
    week_of_year,
    MONTHNAME(date) AS month_name
FROM dim_dates;

CREATE VIEW view_dim_tracks AS
SELECT *
FROM dim_tracks;

CREATE VIEW view_fact_top_artists AS
SELECT
    entry_id,
    artist_mbid,
    date_id,
    playcount,
    listeners,
    ROUND(playcount / NULLIF(listeners, 0), 2) AS engagement_ratio
FROM fact_top_artists
WHERE playcount IS NOT NULL
  AND listeners IS NOT NULL;

CREATE VIEW view_fact_top_tags AS
SELECT
    entry_id,
    date_id,
    name,
    reach,
    taggings
FROM fact_top_tags
WHERE reach IS NOT NULL
  AND taggings IS NOT NULL;

CREATE VIEW view_fact_top_tracks AS
SELECT
    entry_id,
    track_mbid,
    artist_mbid,
    date_id,
    playcount,
    listeners,
    ROUND(playcount / NULLIF(listeners, 0), 2) AS engagement_ratio
FROM fact_top_tracks
WHERE playcount IS NOT NULL
  AND listeners IS NOT NULL;