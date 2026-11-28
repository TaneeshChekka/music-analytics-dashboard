# Galaxy Schema Overview

The Music Analytics Warehouse uses a galaxy schema (fact constellation) design to support scalable analytical reporting in Power BI. The warehouse combines multiple fact tables with shared dimension tables, enabling analysis of listening behavior across artists, tracks, genres, and time.

---

# Dimension Tables

## dim_artists

Stores descriptive information about artists.

### Key Columns
- `id` (Primary Key)
- `name`
- `type`
- `gender`
- `begin_area_name`
- `area_name`
- `life_span_ended`

### Purpose
Provides artist metadata used throughout the warehouse for artist-level reporting and analysis.

---

## dim_tracks

Stores descriptive information about tracks.

### Key Columns
- `id` (Primary Key)
- `title`
- `length`
- `video`
- `first_release_date`
- `primary_genre`

### Purpose
Provides track attributes used for track-level analytics and genre analysis.

---

## dim_dates

Stores calendar information used for time-based reporting.

### Key Columns
- `date_id` (Primary Key)
- `date`
- `year`
- `month`
- `day`
- `quarter`
- `day_of_week`
- `week_of_year`

### Purpose
Enables trend analysis across days, weeks, months, quarters, and years.

---

# Fact Tables

## fact_top_artists

Stores artist popularity metrics over time.

### Measures
- `playcount`
- `listeners`

### Foreign Keys
- `artist_mbid` → dim_artists
- `date_id` → dim_dates

### Purpose
Supports analysis of artist popularity, audience growth, and listening engagement trends.

---

## fact_top_tracks

Stores track popularity metrics over time.

### Measures
- `playcount`
- `listeners`

### Foreign Keys
- `track_mbid` → dim_tracks
- `artist_mbid` → dim_artists
- `date_id` → dim_dates

### Purpose
Supports analysis of track performance, listening activity, and engagement trends.

---

## fact_top_tags

Stores genre and tag popularity metrics.

### Measures
- `reach`
- `taggings`

### Foreign Keys
- `date_id` → dim_dates

### Purpose
Supports analysis of music genres and community tagging trends over time.

---

# Analytical Views

The warehouse includes analytical SQL views used as Power BI data sources.

## view_dim_artists
Clean artist dimension view.

## view_dim_tracks
Clean track dimension view.

## view_dim_dates
Enhanced date dimension including calculated month names.

## view_fact_top_artists
Artist metrics with calculated engagement ratios.

## view_fact_top_tracks
Track metrics with calculated engagement ratios.

## view_fact_top_tags
Filtered tag metrics for reporting.

---

# Schema Design

This warehouse follows a galaxy schema architecture in which multiple fact tables share common dimensions such as artists and dates. This design reduces redundancy, improves query performance, and supports scalable business intelligence reporting through Power BI.