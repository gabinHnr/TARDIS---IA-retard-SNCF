import pandas as pd
import streamlit as st
import datetime
from numpy.random import default_rng as rng
import folium
from streamlit_folium import st_folium


# -------------------------------------------------------#
import joblib

try:
    dictionnaire_retards = joblib.load("model.joblib")
except Exception as e:
    st.error(f"Erreur lors du chargement des données : {e}")
# -------------------------------------------------------#


st.set_page_config(layout="wide")

df = pd.read_csv("cleaned_dataset2.csv", sep=";")
liste_gares = sorted(
    list(set(df["Gare de départ"].unique()) | set(df["Gare d'arrivée"].unique()))
)

gares_coords = {
    "AIX EN PROVENCE TGV": [43.455, 5.317],
    "ANGERS SAINT LAUD": [47.464, -0.556],
    "ANGOULEME": [45.654, 0.164],
    "ANNECY": [45.901, 6.121],
    "ARRAS": [50.286, 2.783],
    "AVIGNON TGV": [43.921, 4.785],
    "BARCELONA": [41.385, 2.173],
    "BELLEGARDE (AIN)": [46.110, 5.824],
    "BESANCON FRANCHE COMTE TGV": [47.306, 5.962],
    "BORDEAUX SAINT JEAN": [44.826, -0.556],
    "BREST": [48.389, -4.482],
    "CHAMBERY CHALLES LES EAUX": [45.571, 5.918],
    "DIJON VILLE": [47.323, 5.027],
    "DOUAI": [50.375, 3.085],
    "DUNKERQUE": [51.034, 2.368],
    "FRANCFORT": [50.110, 8.682],
    "GENEVE": [46.210, 6.142],
    "GRENOBLE": [45.191, 5.714],
    "ITALIE": [45.485, 9.204],  # Coordonnées de Milan Centrale
    "LA ROCHELLE VILLE": [46.153, -1.145],
    "LAUSANNE": [46.517, 6.629],
    "LAVAL": [48.077, -0.761],
    "LE CREUSOT MONTCEAU MONTCHANIN": [46.671, 4.498],
    "LE MANS": [47.994, 0.192],
    "LILLE": [50.636, 3.069],
    "LYON PART DIEU": [45.760, 4.859],
    "MACON LOCHE": [46.284, 4.795],
    "MADRID": [40.406, -3.688],
    "MARNE LA VALLEE": [48.870, 2.782],
    "MARSEILLE SAINT CHARLES": [43.302, 5.380],
    "METZ": [49.109, 6.177],
    "MONTPELLIER": [43.604, 3.880],
    "MULHOUSE VILLE": [47.742, 7.342],
    "NANCY": [48.689, 6.174],
    "NANTES": [47.217, -1.542],
    "NICE VILLE": [43.704, 7.262],
    "NIMES": [43.832, 4.366],
    "PARIS EST": [48.876, 2.359],
    "PARIS LYON": [48.844, 2.374],
    "PARIS MONTPARNASSE": [48.841, 2.321],
    "PARIS NORD": [48.882, 2.355],
    "PARIS VAUGIRARD": [48.839, 2.318],
    "PERPIGNAN": [42.696, 2.880],
    "POITIERS": [46.581, 0.332],
    "QUIMPER": [47.994, -4.091],
    "REIMS": [49.258, 4.024],
    "RENNES": [48.103, -1.672],
    "SAINT ETIENNE CHATEAUCREUX": [45.443, 4.399],
    "SAINT MALO": [48.647, -2.006],
    "SAINT PIERRE DES CORPS": [47.385, 0.724],
    "STRASBOURG": [48.585, 7.734],
    "STUTTGART": [48.782, 9.181],
    "TOULON": [43.128, 5.928],
    "TOULOUSE MATABIAU": [43.611, 1.453],
    "TOURCOING": [50.718, 3.161],
    "TOURS": [47.393, 0.693],
    "VALENCE ALIXAN TGV": [44.990, 4.981],
    "VANNES": [47.666, -2.753],
    "ZURICH": [47.378, 8.538],
}

if "submit" not in st.session_state:
    st.session_state.submit = False


# ============================================================================================================================================#
# ============================================================================================================================================#
st.set_page_config(layout="wide", page_title="TARDIS Dashboard")

# sert a definir le css de certains elements #
st.markdown(
    """
<style>
    .stButton>button { 
        width: 100%; 
        background-color: #325aa8;
        color: white; }
    .stButton:hover{
        background-color: #71a4f5;        
    }
    [data-testid="stMetricValue"] { font-size: 40px; color: #325aa8; }
</style>
""",
    unsafe_allow_html=True,
)


col_menu, col_main = st.columns([1, 4], gap="large")

# ------------------------------------------------------------------------------------#

# Column du menu
with col_menu:
    st.header("📍 Trajet")
    GareDepart = st.selectbox("Départ", liste_gares, index=None)

    DestinationValid = (
        sorted(df[df["Gare de départ"] == GareDepart]["Gare d'arrivée"].unique())
        if GareDepart
        else liste_gares
    )
    GareArrive = st.selectbox("Arrivée", DestinationValid, index=None)
    d = st.date_input("Date du voyage", datetime.date(2026, 2, 26))

    st.markdown("---")
    if st.button("Calculer les prévisions"):
        st.session_state.submit = True

# ------------------------------------------------------------------------------------#

# Column main la principale
with col_main:
    if st.session_state.submit and GareDepart and GareArrive:
        st.title(f"Analyse : {GareDepart} ➔ {GareArrive}")

        m1, m2, m3 = st.columns(3)
        TrajetCle = GareDepart + GareArrive
        Mois = str(d.month)
        trajet_info = df[
            (df["Gare de départ"] == GareDepart) & (df["Gare d'arrivée"] == GareArrive)
        ]

        # Ici on verifie qu'on a bien selectionner les gares et on va afficher les infos#
        if TrajetCle in dictionnaire_retards and not trajet_info.empty:
            retard = dictionnaire_retards[TrajetCle].get(Mois, 0)
            duree = trajet_info["Durée moyenne du trajet"].iloc[0]
            service = trajet_info["Service"].iloc[0]

            with m1:
                st.metric(
                    "Retard Estimé",
                    f"{retard} min",
                    help="Basé sur notre modèle de régression",
                )
            with m2:
                st.metric("Durée du trajet", f"{int(duree)} min")
            with m3:
                st.metric("Type de Service", service)

            st.markdown("---")

            col_chart, col_map = st.columns([2, 2])

            # Ici c'est le petit graphique
            with col_chart:
                st.subheader("Retard à l'année")
                df_chart = pd.DataFrame.from_dict(
                    dictionnaire_retards[TrajetCle],
                    orient="index",
                    columns=["Retard (min)"],
                )
                st.line_chart(df_chart, color="#325aa8", height=350)

            # Ici c'est la map faite avec folium
            with col_map:
                st.subheader("Itinéraire")
                orig = gares_coords.get(GareDepart)
                dest = gares_coords.get(GareArrive)

                Carte = folium.Map(
                    location=[46.2276, 2.2137], zoom_start=6, tiles="CartoDB Positron"
                )
                if orig and dest:
                    folium.Marker(
                        orig,
                        popup=GareDepart,
                        icon=folium.Icon(color="blue", icon="train", prefix="fa"),
                    ).add_to(Carte)
                    folium.Marker(
                        dest,
                        popup=GareArrive,
                        icon=folium.Icon(color="red", icon="flag"),
                    ).add_to(Carte)
                    folium.PolyLine(
                        [orig, dest], color="#325aa8", weight=4, opacity=0.8
                    ).add_to(Carte)
                    Carte.fit_bounds([orig, dest])

                st_folium(Carte, width="100%", height=350, returned_objects=[])
        else:
            st.warning("Nous sommes désolés, donnée insuffisante pour votre trajet.")

    else:
        st.info(
            "Bienvenue dans Tardis, sélectionner un trajet à gauche pour l'analyser"
        )
