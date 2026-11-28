def load_top_tracks(top_tracks, engine):
    top_tracks.to_sql("fact_top_tracks", engine, if_exists="append", index=False)

def load_top_artists(top_artists, engine):
    top_artists.to_sql("fact_top_artists", engine, if_exists="append", index=False)

def load_top_tags(top_tags, engine):
    top_tags.to_sql("fact_top_tags", engine, if_exists="append", index=False)