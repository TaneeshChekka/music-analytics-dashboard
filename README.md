# music-analytics-dashboard

A **full-stack** music data analytics project that transforms Last.fm chart data into actionable insights. A python ETL pipeline pulls daily snapshots of the top tracks, artists, and tags from the Last.fm API, enriches them with MusicBrainz metadata, and loads them into a **galaxy-schema** data warehouse on MySQL. An interactive Power BI dashboard sits on top of the warehouse. The project demonstrates practical skills in data engineering, data warehousing, SQL development, and business intelligence reporting.

DASHBOARD PICTURES: https://github.com/TaneeshChekka/music-analytics-dashboard/tree/main/power-BI/dashboard-pictures

## TABLE OF CONTENTS
- [Project Elements](#project-elements)
- [In this repo](#in-this-repo)
- [Running it](#running-it)
- [Stack](#stack)

##

**Power BI Dashboard Screenshot**
![Power BI Dashboard](https://github.com/TaneeshChekka/music-analytics-dashboard/blob/main/power-BI/dashboard-pictures/main-page-holistic-analytics.png)

## Project Elements

**DATA PIPELINE (ETL):**

This project builds an end-to-end ETL pipeline that uses the Last.fm API as its data source and the MusicBrainz API as a metadata source.

- **Extraction tools:** `requests` and `pandas`
  - Pulls the Last.fm global charts for top tracks, top artists, and top tags
  - Flattens nested JSON responses into dataframes with `json_normalize`
- **Transformation:**
  - Selects and renames columns, and casts counts to numeric types
  - Stamps each record with a snapshot date key (`YYYYMMDD`) so the facts build up a time series
  - Drops records without a MusicBrainz ID (MBID)
- **Dimension enrichment:**
  - Artist and track metadata (type, gender, origin area, length, release date, primary genre) is fetched from MusicBrainz only for entities not already in the warehouse
  - API calls use a retry loop with exponential backoff (1 to 64 seconds) to handle rate limiting, and skip recordings that return a 404
- **Referential integrity:** fact rows are filtered to keys that exist in the dimension tables before loading, so foreign key constraints are never violated
- **Loading:** new fact rows are appended to MySQL with `SQLAlchemy`
- **Configuration:** the database password and API key are read from a `.env` file, so no credentials are stored in the code
- **Automation:** [how it runs, for example: a single script runs every step end to end, scheduled with Task Scheduler or cron]
- **Skills demonstrated:** API integration, ETL pipelines, pandas transformations, incremental dimension loading, error handling and retries, and secure credential handling.

---

**DATA WAREHOUSE:**

The warehouse is modelled as a **galaxy schema** (also called a fact constellation): multiple fact tables that share common dimension tables. Full details are in [`schema-description.md`](SQL/schema-description.md).

**Galaxy Schema**
![Galaxy Schema](SQL/galaxy-schema.png)

- **Dimension tables:** `dim_artists`, `dim_tracks`, `dim_dates`
- **Fact tables:**
  - `fact_top_tracks`: playcount and listeners per track per day
  - `fact_top_artists`: playcount and listeners per artist per day
  - `fact_top_tags`: reach and taggings per tag per day
- **Shared dimensions:** `dim_dates` is shared by all three fact tables, and `dim_artists` is shared by the track and artist facts, which allows analysis across them
- **Constraints:** primary keys on every table, and foreign keys from each fact table to its dimensions
- **Analytical views:** six SQL views act as the data source for Power BI, adding calculated fields such as an engagement ratio (playcount ÷ listeners, with divide-by-zero protection), month names, and null filtering
- **Skills demonstrated:** dimensional modelling, schema design, SQL development, views, and data warehousing concepts.

---

**POWER BI DASHBOARD:**

An interactive dashboard connects to the warehouse views and turns the chart snapshots into insights.

- **Front-end tools:** Power BI
- **Dashboard pages:**
  - [page 1, for example: overview of top tracks and artists]
  - [page 2, for example: genre and tag trends over time]
  - [page 3, if any]
- **Interactivity:** [slicers and filters, for example: date range, genre, artist]
- **Modelling:** [relationships between views, and any DAX measures you wrote]
- **Skills demonstrated:** business intelligence reporting, data visualization, data modelling, and dashboard design.

## In this repo:

**python-files/:**
* etl-pipeline.py -> Runs the full pipeline: extract, transform, update dimensions, filter, and load
* extract.py -> Pulls top tracks, artists, and tags from the Last.fm API
* transform.py -> Cleans the API data and adds the snapshot date key
* update_dimensions.py -> Adds new artists, tracks, and dates to the dimension tables, with MusicBrainz lookups and retry logic
* load.py -> Appends the cleaned data to the fact tables

**SQL/:**
* create-tables.sql -> Creates the dimension and fact tables with keys and constraints
* create-views.sql -> Creates the analytical views used by Power BI
* galaxy-schema.png -> Diagram of the warehouse schema
* schema-description.md -> Description of each table, its keys, and its purpose

**power-BI/:**
* LastFM Music Analytics Dashboard BI.pbix -> The Power BI dashboard
* dashboard-pictures/ -> Screenshots of each dashboard page

## Stack

- **SQL** — galaxy-schema data warehouse, schema design, constraints, and analytical views
- **Power BI** — interactive dashboard and reporting
- **Python** — core language for extraction, transformation, and loading
- **pandas / numpy** — data cleaning, reshaping, and date handling
- **requests** — calling the Last.fm and MusicBrainz APIs
