import pandas as pd
import numpy as np

import time
from datetime import datetime
from datetime import timedelta

import requests

def update_dim_artists(row, engine):
    dim_artist = pd.read_sql("SELECT * FROM dim_artists", engine)

    mbid = str(row.artist_mbid)

    if mbid in dim_artist["id"].values:
        return
    else:
        api_url = f"https://musicbrainz.org/ws/2/artist/{mbid}?fmt=json"

        time_sleep_list = [1, 2, 4, 8, 16, 32, 64]
        attempt = 0
        start_time = datetime.now()
        fetch_api = None

        while datetime.now() - start_time < timedelta(minutes = 240):
            fetch_api = requests.get(api_url)

            if fetch_api.status_code == 200:
                break

            time.sleep(time_sleep_list[attempt])

            if attempt == 6:
                attempt = 0
            else:
                attempt += 1

        fetch_api = fetch_api.json()
        artist_df = pd.json_normalize(fetch_api, sep="_")

        artist_df = artist_df.rename(columns = {
            "type-id": "type_id",
            "gender-id": "gender_id",
            "begin-area_name": "begin_area_name",
            "begin-area_id": "begin_area_id",
            "life-span_ended": "life_span_ended",
        })

        columns = [
            "id",
            "name",
            "type",
            "type_id",
            "disambiguation",
            "gender",
            "gender_id",
            "begin_area_name",
            "begin_area_id",
            "area_name",
            "area_id",
            "life_span_ended"
        ]

        artist_df = artist_df.reindex(columns=columns)

        try:
            artist_df.to_sql("dim_artists", engine, if_exists = "append", index = False)
        except Exception:
            return

def update_dim_tracks(row, engine):
    mbid = str(row.track_mbid)

    dim_tracks = pd.read_sql("SELECT * FROM dim_tracks", engine)

    if mbid in dim_tracks["id"].values:
        return
    else:
        api_url = f"https://musicbrainz.org/ws/2/recording/{mbid}?fmt=json&inc=artist-credits+releases+work-rels+artist-rels+tags+genres+isrcs"

        time_sleep_list = [1, 2, 4, 8, 16, 32, 64]
        attempt = 0
        start_time = datetime.now()
        fetch_api = None

        while datetime.now() - start_time < timedelta(minutes = 240):
            fetch_api = requests.get(api_url)

            if fetch_api.status_code == 200 or fetch_api.status_code == 301 or fetch_api.status_code == 302:
                break

            if fetch_api.status_code == 404:
                return

            time.sleep(time_sleep_list[attempt])

            if attempt == 6:
                attempt = 0
            else:
                attempt += 1

        fetch_api = fetch_api.json()
        track_df = pd.json_normalize(fetch_api, sep="_")

        track_df = track_df.rename(columns = {
            "type-id": "type_id",
            "first-release-date": "first_release_date",
        })

        track_df["primary_genre"] = track_df["genres"].apply(lambda list: np.nan if bool(list) == False else list[0]["name"])

        columns = [
            "id",
            "title",
            "length",
            "video",
            "disambiguation",
            "first_release_date",
            "type",
            "type_id",
            "primary_genre",
        ]

        track_df = track_df.reindex(columns=columns)

        try:
            track_df.to_sql("dim_tracks", engine, if_exists = "append", index = False)
        except Exception:
            return

def update_dim_dates(row, engine):
    date_id = row.date_id

    dim_dates = pd.read_sql("SELECT * FROM dim_dates", engine)

    if date_id in dim_dates["date_id"].values:
        return
    else:
        date_df = pd.DataFrame({"date_id": [date_id]})
        date_df["date"] = pd.to_datetime(date_df["date_id"], format = "%Y%m%d")
        date_df["year"] = date_df["date"].dt.year
        date_df["month"] = date_df["date"].dt.month
        date_df["day"] = date_df["date"].dt.day
        date_df["quarter"] = date_df["date"].dt.quarter
        date_df["day_of_week"] = date_df["date"].dt.day_name()
        date_df["week_of_year"] = date_df["date"].dt.isocalendar().week

        date_df.to_sql("dim_dates", engine, if_exists="append", index=False)

