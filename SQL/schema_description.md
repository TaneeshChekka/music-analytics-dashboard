\# Galaxy Schema Overview



The Music Analytics Warehouse uses a galaxy schema (fact constellation) design to support scalable analytical reporting in Power BI. Multiple fact tables share common dimensions, enabling analysis of listening behavior across artists, tracks, genres, and time.



\## Dimension Tables



\### dim\_artists



Stores descriptive information about artists.



\#### Key Columns



\- `id` (Primary Key)

\- `name`

\- `type`

\- `gender`

\- `begin\_area\_name`

\- `area\_name`

\- `life\_span\_ended`



\#### Purpose



Provides artist metadata used throughout the warehouse for artist-level reporting and analysis.



\### dim\_tracks



Stores descriptive information about tracks.



\#### Key Columns



\- `id` (Primary Key)

\- `title`

\- `length`

\- `video`

\- `first\_release\_date`

\- `primary\_genre`



\#### Purpose



Provides track attributes used for track-level analytics and genre analysis.



\### dim\_dates



Stores calendar information used for time-based reporting.



\#### Key Columns



\- `date\_id` (Primary Key)

\- `date`

\- `year`

\- `month`

\- `day`

\- `quarter`

\- `day\_of\_week`

\- `week\_of\_year`



\#### Purpose



Enables trend analysis across days, weeks, months, quarters, and years.



\## Fact Tables



\### fact\_top\_artists



Stores artist popularity metrics over time.



\#### Measures



\- `playcount`

\- `listeners`



\#### Foreign Keys



\- `artist\_mbid → dim\_artists`

\- `date\_id → dim\_dates`



\#### Purpose



Supports analysis of artist popularity, audience growth, and listening trends.



\### fact\_top\_tracks



Stores track popularity metrics over time.



\#### Measures



\- `playcount`

\- `listeners`



\#### Foreign Keys



\- `track\_mbid → dim\_tracks`

\- `artist\_mbid → dim\_artists`

\- `date\_id → dim\_dates`



\#### Purpose



Supports analysis of track performance, artist performance, and listening trends.



\### fact\_top\_tags



Stores genre and tag popularity metrics over time.



\#### Measures



\- `reach`

\- `taggings`



\#### Foreign Keys



\- `date\_id → dim\_dates`



\#### Purpose



Supports analysis of genre popularity and music tagging trends.



\## Analytical Views



The warehouse includes analytical views designed to simplify reporting and Power BI integration.



\### view\_dim\_artists



Provides a clean reporting layer for artist attributes.



\### view\_dim\_tracks



Provides a clean reporting layer for track attributes.



\### view\_dim\_dates



Extends the date dimension with calculated fields such as month names.



\### view\_fact\_top\_artists



Provides artist metrics including a calculated engagement ratio.



\### view\_fact\_top\_tracks



Provides track metrics including a calculated engagement ratio.



\### view\_fact\_top\_tags



Provides filtered tag-level metrics for reporting.



\## Schema Design



This warehouse follows a galaxy schema architecture where multiple fact tables share common dimensions such as artists and dates. This design reduces redundancy, improves query performance, and supports scalable business intelligence reporting through Power BI.

