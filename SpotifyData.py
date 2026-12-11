from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pandas as pd


def get_top_tracks(sp, time_range="long_term", limit=10):
    results = sp.current_user_top_tracks(limit=limit, time_range=time_range)

    rows = []
    for i, item in enumerate(results["items"], start=1):
        rows.append({
            "sija": i,
            "kappale": item["name"],
            "artisti": item["artists"][0]["name"],
        })

    return pd.DataFrame(rows)


def get_top_artists(sp, time_range="long_term", limit=10):
    results = sp.current_user_top_artists(limit=limit, time_range=time_range)

    rows = []
    for i, item in enumerate(results["items"], start=1):
        images = item["images"]
        rows.append({
            "sija": i,
            "artisti": item["name"],
            "kuva": images[0]["url"] if images else None,
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    load_dotenv()

    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        scope="user-top-read user-read-recently-played"
    ))

    df = get_top_tracks(sp)
    print(df)







