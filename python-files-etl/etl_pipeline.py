import pandas as pd
from sqlalchemy import create_engine

from extract import extract

from transform import transform

from update_dimensions import update_dim_artists
from update_dimensions import update_dim_tracks
from update_dimensions import update_dim_dates

from load import load_top_tracks
from load import load_top_artists
from load import load_top_tags

from sqlalchemy import create_engine

from dotenv import load_dotenv
import os


load_dotenv()
password = os.getenv("SQL_PW")
engine = create_engine(
    f"mysql+mysqlconnector://root:{password}@localhost:3306/music_analytics"
)

#Extract data from API
top_tracks, top_artists, top_tags = extract()

#Transform API data
top_tracks, top_artists, top_tags = transform(top_tracks, top_artists, top_tags)

#Dimension table updates from top_tracks
for i in top_tracks.itertuples():
    update_dim_artists(i, engine)

for i in top_tracks.itertuples():
   update_dim_tracks(i, engine)

for i in top_tracks.itertuples():
    update_dim_dates(i, engine)

#Dimension table updates from top_artists
for i in top_artists.itertuples():
   update_dim_artists(i, engine)

for i in top_artists.itertuples():
    update_dim_dates(i, engine)

#Dimension table updates from top_tags
for i in top_tags.itertuples():
    update_dim_dates(i, engine)

#Final filtering
dim_tracks = pd.read_sql("SELECT * FROM dim_tracks", engine)
dim_artists = pd.read_sql("SELECT * FROM dim_artists", engine)

track_id_dim_tracks = dim_tracks["id"]
top_tracks = top_tracks[top_tracks["track_mbid"].isin(track_id_dim_tracks)]

artist_id_dim_artists = dim_artists["id"]
top_tracks = top_tracks[top_tracks["artist_mbid"].isin(artist_id_dim_artists)]
top_artists = top_artists[top_artists["artist_mbid"].isin(artist_id_dim_artists)]

#Load
load_top_tracks(top_tracks, engine)
load_top_artists(top_artists, engine)
load_top_tags(top_tags, engine)
