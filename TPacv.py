# Analyse ACV (Analyse du Cycle de Vie) des produits de construction
# Application Streamlit pour visualiser les données E+C-

# Pour exécuter en local :
#   streamlit run TP-ACV.py

# STEP 1 : importer les bibliothèques nécessaires
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import plotly.express as px

# STEP 2 : présentation de l'application
st.title("Analyse ACV - E+C-")
st.write("Bienvenue dans cette application d'analyse ACV pour les produits de construction.")

# STEP 3 : chargement d'un fichier
uploaded_file = st.file_uploader("Téléversez un fichier Excel (.xlsx)", type="xlsx")

if uploaded_file is not None:
    st.write("Fichier chargé avec succès !")
    try:
        # Le fichier a deux lignes d'en-tête :
        #   ligne 0 : labels lisibles (ex: "Usage principal")
        #   ligne 1 : noms de colonnes techniques (ex: "usage_principal")
        # On charge les deux, puis on garde uniquement la ligne 1 (noms techniques)
        df = pd.read_excel(uploaded_file, sheet_name='batiments', header=[0, 1])
        df.columns = [col[1] for col in df.columns]  # garder uniquement le nom technique (ligne 1)
    except ValueError:
        st.error("La feuille 'batiments' est introuvable dans le fichier Excel.")
        df = None

    if df is not None:
        st.write("Aperçu des 5 premières lignes du jeu de données :")
        st.dataframe(df.head(5))

        # STEP 4 : scatter plot de la colonne 'eges' (émissions de gaz à effet de serre)
        st.subheader("Visualisation des émissions de gaz à effet de serre (eges)")

        if 'eges' in df.columns:
            x_candidates = [col for col in df.columns if col != 'eges']
            if x_candidates:
                x_col = st.selectbox("Sélectionnez une colonne pour l'axe des x", x_candidates)
                df_plot = df[[x_col, 'eges']].dropna(subset=[x_col, 'eges'])
                fig = px.scatter(
                    df_plot,
                    x=x_col,
                    y='eges',
                    title=f"Émissions GES (eges) en fonction de '{x_col}'"
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("Aucune colonne disponible pour l'axe des x.")
        else:
            st.warning(
                "La colonne 'eges' est introuvable. "
                f"Colonnes disponibles : {list(df.columns)}"
            )
