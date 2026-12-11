# 🌌 Spotify Data Visualizer

Streamlit-sovellus, joka hakee oman Spotify-kuunteludatani Spotify Web API:sta ja näyttää sen
tähtitaivasteemaisella verkkosivulla.

![Sovelluksen kuvakaappaus](docs/screenshot.png)

## Ominaisuudet

- **Aikavälin valinta:** viimeiset 4 viikkoa, 6 kuukautta tai koko historia
- **Top-kappaleet** taulukkona
- **Artistit top-listalla** pylväskaaviona (kuinka monta kertaa kukin artisti esiintyy listalla)
- **Top-artistit** kuvaruudukkona
- **Oma teema:** tähtitaivas CSS-animaatioilla (tuikkivat tähdet ja tähdenlento) sekä Streamlitin teema-asetukset

## Rakenne

| Tiedosto | Tehtävä |
|---|---|
| `SpotifyData.py` | Datan haku: `get_top_tracks()` ja `get_top_artists()` palauttavat pandas-DataFramen |
| `app.py` | Streamlit-käyttöliittymä |
| `style.css` | Tähtitaivastausta ja muut tyylit |
| `.streamlit/config.toml` | Streamlitin teema (värit) |

Datan haku on erotettu käyttöliittymästä: `SpotifyData.py` toimii myös yksinään ajettuna
(`if __name__ == "__main__"`), ja `app.py` käyttää sen funktioita.

## Teknologiat

Python · [Spotipy](https://spotipy.readthedocs.io/) (Spotify Web API, OAuth) · pandas · Streamlit · CSS · python-dotenv

## Miten ajaa paikallisesti

1. Kloonaa repo ja siirry kansioon:
   ```
   git clone https://github.com/coffeeMusic83/spotify_data_visualizer.git
   cd spotify_data_visualizer
   ```
2. Luo virtuaaliympäristö ja asenna riippuvuudet:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Luo sovellus osoitteessa [developer.spotify.com](https://developer.spotify.com/dashboard)
   (Redirect URI: `http://127.0.0.1:8888/callback`) ja tee projektin juureen `.env`-tiedosto:
   ```
   SPOTIPY_CLIENT_ID=oma_client_id
   SPOTIPY_CLIENT_SECRET=oma_client_secret
   SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888/callback
   ```
   Spotifyn kehitystila vaatii Spotify Premium -tilin.
4. Käynnistä sovellus:
   ```
   streamlit run app.py
   ```

## Mitä opin

- OAuth-autentikointi ulkoiseen rajapintaan ja tunnusten turvallinen säilytys (`.env`, `.gitignore`)
- JSON-vastauksen käsittely ja muuntaminen pandas-DataFrameksi
- Koodin jakaminen moduuleihin ja `if __name__ == "__main__"` -rakenne
- Interaktiivisen verkkosivun tekeminen Streamlitillä sekä ulkoasun muokkaus CSS:llä

## Jatkokehitys

- Oman Extended Streaming History -datan analyysi (kuunteluajat kuukausittain ja kellonajoittain)
