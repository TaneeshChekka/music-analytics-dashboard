# Galaxy Schema Overview

The Music Analytics Warehouse uses a galaxy schema (fact constellation) design to support scalable analytical reporting in Power BI.

## Dimension Tables

### dim_artists

Stores descriptive information about artists.

#### Key Columns

- `id` (Primary Key)
- `name`
- `type`
- `gender`
- `begin_area_name`
- `area_name`
- `life_span_ended`

#### Purpose

Provides artist metadata used throughout the warehouse for artist-level reporting and analysis.