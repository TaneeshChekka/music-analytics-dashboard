import pandas as pd
from datetime import datetime

def transform(top_tracks, top_artists, top_tags):

    def transform_top_tracks(data):
        data = data[["mbid", "artist_mbid", "playcount", "listeners"]]
        data = data.rename(columns={"mbid": "track_mbid"})
        data["date_id"] = datetime.now()
        data["date_id"] = data["date_id"].dt.strftime("%Y%m%d").astype(int)
        data = data.dropna(subset = ["track_mbid"])
        data = data.dropna(subset = ["track_mbid"])
        data = data[["track_mbid", "artist_mbid", "date_id", "playcount", "listeners"]]

        data["playcount"] = pd.to_numeric(data["playcount"], errors="coerce")
        data["listeners"] = pd.to_numeric(data["listeners"], errors="coerce")

        return data

    def transform_top_artists(data):
        data = data[["mbid", "playcount", "listeners"]]
        data = data.rename(columns={"mbid": "artist_mbid"})
        data["date_id"] = datetime.now()
        data["date_id"] = data["date_id"].dt.strftime("%Y%m%d").astype(int)
        data = data.dropna(subset = ["artist_mbid"])
        data = data[["artist_mbid", "date_id","playcount", "listeners"]]

        data["playcount"] = pd.to_numeric(data["playcount"], errors="coerce")
        data["listeners"] = pd.to_numeric(data["listeners"], errors="coerce")

        return data

    def transform_top_tags(data):
        data = data[["name", "reach", "taggings"]]
        data["date_id"] = datetime.now()
        data["date_id"] = data["date_id"].dt.strftime("%Y%m%d").astype(int)
        data = data[["date_id", "name", "reach", "taggings"]]

        data["reach"] = pd.to_numeric(data["reach"], errors="coerce")
        data["taggings"] = pd.to_numeric(data["taggings"], errors="coerce")

        return data

    return transform_top_tracks(top_tracks), transform_top_artists(top_artists), transform_top_tags(top_tags)


