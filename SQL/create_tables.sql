CREATE TABLE dim_artists (
    id VARCHAR(500) NOT NULL,
    name VARCHAR(500),
    type VARCHAR(500),
    type_id VARCHAR(500),
    disambiguation VARCHAR(500),
    gender VARCHAR(500),
    gender_id VARCHAR(500),
    begin_area_name VARCHAR(500),
    begin_area_id VARCHAR(500),
    area_name VARCHAR(500),
    area_id VARCHAR(500),
    life_span_ended BOOLEAN,
    PRIMARY KEY (id)
);

CREATE TABLE dim_dates (
    date_id INT NOT NULL,
    date DATE,
    year INT,
    month INT,
    day INT,
    quarter INT,
    day_of_week VARCHAR(500),
    week_of_year INT,
    PRIMARY KEY (date_id)
);

CREATE TABLE dim_tracks (
    id VARCHAR(500) NOT NULL,
    title VARCHAR(500),
    length INT,
    video BOOLEAN,
    disambiguation VARCHAR(500),
    first_release_date VARCHAR(500),
    type VARCHAR(500),
    type_id VARCHAR(500),
    primary_genre VARCHAR(500),
    PRIMARY KEY (id)
);

CREATE TABLE fact_top_artists (
    entry_id INT AUTO_INCREMENT,
    artist_mbid VARCHAR(500),
    date_id INT,
    playcount BIGINT,
    listeners BIGINT,
    PRIMARY KEY (entry_id),
    FOREIGN KEY (artist_mbid) REFERENCES dim_artists(id),
    FOREIGN KEY (date_id) REFERENCES dim_dates(date_id)
);

CREATE TABLE fact_top_tags (
    entry_id INT AUTO_INCREMENT,
    date_id INT,
    name VARCHAR(500),
    reach BIGINT,
    taggings BIGINT,
    PRIMARY KEY (entry_id),
    FOREIGN KEY (date_id) REFERENCES dim_dates(date_id)
);

CREATE TABLE fact_top_tracks (
    entry_id INT AUTO_INCREMENT,
    track_mbid VARCHAR(500),
    artist_mbid VARCHAR(500),
    date_id INT,
    playcount BIGINT,
    listeners BIGINT,
    PRIMARY KEY (entry_id),
    FOREIGN KEY (track_mbid) REFERENCES dim_tracks(id),
    FOREIGN KEY (artist_mbid) REFERENCES dim_artists(id),
    FOREIGN KEY (date_id) REFERENCES dim_dates(date_id)
);