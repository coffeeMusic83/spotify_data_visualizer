import streamlit as st
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from SpotifyData import get_top_tracks, get_top_artists     


st.set_page_config(page_title="Spotify-tähtitaivas", page_icon="🌌")

with open("style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_dotenv()
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    scope="user-top-read user-read-recently-played"
))

st.title("Spotify-tähtitaivas")

# Aikavälin valinta: näkyvä teksti → Spotifyn tunnus
periods = {
    "Viimeiset 4 viikkoa": "short_term",
    "Viimeiset 6 kuukautta": "medium_term",
    "Koko historia": "long_term",
}
choice = st.selectbox("Aikaväli", list(periods.keys()))

df = get_top_tracks(sp, time_range=periods[choice], limit=20)

st.subheader("Top-kappaleet")
st.dataframe(df, hide_index=True)

st.subheader("Artistit top-listalla")
counts = df["artisti"].value_counts()
st.bar_chart(counts, color="#a78bfa")

st.subheader("Top-artistit")
artists = get_top_artists(sp, time_range=periods[choice], limit=10)

cols = st.columns(5)
for i, row in artists.iterrows():
    with cols[i % 5]:
        if row["kuva"]:
            st.image(row["kuva"], use_container_width=True)
        st.caption(f"{row['sija']}. {row['artisti']}")