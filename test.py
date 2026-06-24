import streamlit as st
import pandas as pd
import requests

# URL du repo GitHub
REPO_API = "https://api.github.com/repos/mwaskom/seaborn-data/contents"

@st.cache_data
def list_csv_files():
    """Récupère la liste des CSV du repo seaborn-data."""
    response = requests.get(REPO_API)
    files = response.json()
    return [f["name"] for f in files if f["name"].endswith(".csv")]

@st.cache_data
def load_csv(filename):
    """Charge un CSV depuis le lien RAW GitHub."""
    raw_url = f"https://raw.githubusercontent.com/mwaskom/seaborn-data/master/{filename}"
    return pd.read_csv(raw_url)

st.title("Manipulation de données et création de graphiques")

# Liste des CSV
csv_files = list_csv_files()

# liste deroulante
selected_file = st.selectbox("quel dataset veux tu utiliser", csv_files)

# Charger le CSV sélectionné
df = load_csv(selected_file)

st.dataframe(df)
