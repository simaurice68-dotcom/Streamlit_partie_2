import pandas as pd
import streamlit as st
import requests

 #la forme generale trouvée dans 
 # https://docs.github.com/en/rest/repos/contents?apiVersion=2026-03-10
 # = https://api.github.com/repos/OWNER/REPO/contents/PATH

# URL du repo GitHub
REPO_API = "https://api.github.com/repos/mwaskom/seaborn-data/contents"

@st.cache_data
def list_csv_files():
    response = requests.get(REPO_API)
    files = response.json()
    return [f["name"] for f in files if f["name"].endswith(".csv")]



#structure github pour les fichiers raw = 
# https://raw.githubusercontent.com/<owner>/<repo>/<branch>/<path>

@st.cache_data
def load_data(filename):
    raw_url = f"https://raw.githubusercontent.com/mwaskom/seaborn-data/master/{filename}"
    return pd.read_csv(raw_url)

#creer titre
st.title("Manipulation de données et création de graphiques")


#liste des datasets
csv_list = list_csv_files()

#liste deroulante
selected_file = st.selectbox("quel dataset veux tu utiliser", csv_list)

# Charger le CSV sélectionné
df = load_data(selected_file)

#dataset
st.dataframe(df)

colonnes = df.columns.tolist()
col_x = st.selectbox("Choisissez la colonne X" , colonnes)
col_y = st.selectbox("Choisissez la colonne Y" , colonnes)

#graphiques
typegraph = ["scatter_chart", "bar_chart", "line_chart"]
graph_type = st.selectbox("Quel graphique veux tu utiliser", typegraph)

if graph_type == "scatter_chart":
    st.scatter_chart(df, x=col_x, y=col_y)

elif graph_type == "bar_chart":
    st.bar_chart(df, x=col_x, y=col_y)

elif graph_type == "line_chart":
    st.line_chart(df, x=col_x, y=col_y)

# Matrice de corrélation
if st.checkbox("Afficher la matrice de corrélation"):
    corr = df.corr(numeric_only=True)
    st.write("### Matrice de corrélation")
   
    import seaborn as sns
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)