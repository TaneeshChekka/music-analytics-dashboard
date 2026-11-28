import pandas as pd
import requests

import os
from dotenv import load_dotenv

def extract():

    load_dotenv()
    lastfm_api_key = os.getenv("LASTFM_API_KEY")

    def extract_top_tracks():
        api_url = f"http://ws.audioscrobbler.com/2.0/?method=chart.gettoptracks&api_key={lastfm_api_key}&format=json"
        api_data = requests.get(api_url).json()
        df = pd.json_normalize(api_data["tracks"]["track"], sep="_")
        return df

    def extract_top_artists():
        api_url = f"http://ws.audioscrobbler.com/2.0/?method=chart.gettopartists&api_key={lastfm_api_key}&format=json"
        api_data = requests.get(api_url).json()
        df = pd.json_normalize(api_data["artists"]["artist"], sep="_")
        return df

    def extract_top_tags():
        api_url = f"http://ws.audioscrobbler.com/2.0/?method=chart.gettoptags&api_key={lastfm_api_key}&format=json"
        api_data = requests.get(api_url).json()
        df = pd.json_normalize(api_data["tags"]["tag"], sep="_")
        return df

    return extract_top_tracks(), extract_top_artists(), extract_top_tags()

