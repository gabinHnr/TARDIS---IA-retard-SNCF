import pandas as pd
import streamlit as st
import datetime
from numpy.random import default_rng as rng
import folium
from streamlit_folium import st_folium
import streamlit.components.v1 as components

import random


#-------------------------------------------------------#
import joblib
try:
    dictionnaire_retards = joblib.load("model.joblib")
except Exception as e:
    st.error(f"Erreur lors du chargement des données : {e}")
#-------------------------------------------------------#

df = pd.read_csv('cleaned_dataset2.csv', sep=';')
liste_gares = sorted(list(set(df['Gare de départ'].unique()) | set(df["Gare d'arrivée"].unique())))

gares_coords = {
    'AIX EN PROVENCE TGV': [43.455, 5.317],
    'ANGERS SAINT LAUD': [47.464, -0.556],
    'ANGOULEME': [45.654, 0.164],
    'ANNECY': [45.901, 6.121],
    'ARRAS': [50.286, 2.783],
    'AVIGNON TGV': [43.921, 4.785],
    'BARCELONA': [41.385, 2.173],
    'BELLEGARDE (AIN)': [46.110, 5.824],
    'BESANCON FRANCHE COMTE TGV': [47.306, 5.962],
    'BORDEAUX SAINT JEAN': [44.826, -0.556],
    'BREST': [48.389, -4.482],
    'CHAMBERY CHALLES LES EAUX': [45.571, 5.918],
    'DIJON VILLE': [47.323, 5.027],
    'DOUAI': [50.375, 3.085],
    'DUNKERQUE': [51.034, 2.368],
    'FRANCFORT': [50.110, 8.682],
    'GENEVE': [46.210, 6.142],
    'GRENOBLE': [45.191, 5.714],
    'ITALIE': [45.485, 9.204],  # Coordonnées de Milan Centrale
    'LA ROCHELLE VILLE': [46.153, -1.145],
    'LAUSANNE': [46.517, 6.629],
    'LAVAL': [48.077, -0.761],
    'LE CREUSOT MONTCEAU MONTCHANIN': [46.671, 4.498],
    'LE MANS': [47.994, 0.192],
    'LILLE': [50.636, 3.069],
    'LYON PART DIEU': [45.760, 4.859],
    'MACON LOCHE': [46.284, 4.795],
    'MADRID': [40.406, -3.688],
    'MARNE LA VALLEE': [48.870, 2.782],
    'MARSEILLE SAINT CHARLES': [43.302, 5.380],
    'METZ': [49.109, 6.177],
    'MONTPELLIER': [43.604, 3.880],
    'MULHOUSE VILLE': [47.742, 7.342],
    'NANCY': [48.689, 6.174],
    'NANTES': [47.217, -1.542],
    'NICE VILLE': [43.704, 7.262],
    'NIMES': [43.832, 4.366],
    'PARIS EST': [48.876, 2.359],
    'PARIS LYON': [48.844, 2.374],
    'PARIS MONTPARNASSE': [48.841, 2.321],
    'PARIS NORD': [48.882, 2.355],
    'PARIS VAUGIRARD': [48.839, 2.318],
    'PERPIGNAN': [42.696, 2.880],
    'POITIERS': [46.581, 0.332],
    'QUIMPER': [47.994, -4.091],
    'REIMS': [49.258, 4.024],
    'RENNES': [48.103, -1.672],
    'SAINT ETIENNE CHATEAUCREUX': [45.443, 4.399],
    'SAINT MALO': [48.647, -2.006],
    'SAINT PIERRE DES CORPS': [47.385, 0.724],
    'STRASBOURG': [48.585, 7.734],
    'STUTTGART': [48.782, 9.181],
    'TOULON': [43.128, 5.928],
    'TOULOUSE MATABIAU': [43.611, 1.453],
    'TOURCOING': [50.718, 3.161],
    'TOURS': [47.393, 0.693],
    'VALENCE ALIXAN TGV': [44.990, 4.981],
    'VANNES': [47.666, -2.753],
    'ZURICH': [47.378, 8.538]
}

if "submit" not in st.session_state: 
    st.session_state.submit = False


import streamlit as st



cards_html = ""
for i in range (5):
    cards_html += f"""
    <div class="card">
        <div class="card-title">{random.choice(liste_gares) +" --> " + random.choice(liste_gares)}</div>
        <div class="card-text">Temps de retard : {random.randint(1, 25)} minutes</div>
    </div>
    """


marquee_html = f"""
<style>
    .marquee-container {{
        width: 100%;
        overflow: hidden;
        white-space: nowrap;
        background-color: #f0f2f6;
        padding: 10px 0;
        border-radius: 10px;
        font-family: sans-serif;
    }}
    
    .marquee-content {{
        display: inline-block;
        padding-left: 100%;
        animation: marquee 20s linear infinite;
    }}
    
    .card {{
        display: inline-block;
        background: white;
        border-radius: 8px;
        padding: 15px;
        margin-right: 50px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        min-width: 200px;
        vertical-align: top;
    }}
    
    .card-title {{
        font-weight: bold;
        color: #ff4b4b;
        margin-bottom: 5px;
    }}
    
    .card-text {{
        font-size: 0.9em;
        color: #31333F;
    }}

    @keyframes marquee {{
        0% {{ transform: translate(0, 0); }}
        100% {{ transform: translate(-100%, 0); }}
    }}
</style>

<div class="marquee-container">
    <div class="marquee-content">
        {cards_html}
    </div>  
</div>
"""

# 4. Affichage dans Streamlit
st.set_page_config(layout="wide") # Important pour avoir de la place en haut

# On affiche le bandeau
st.components.v1.html(marquee_html, height=120)

st.write("Le reste de votre application continue ici...")