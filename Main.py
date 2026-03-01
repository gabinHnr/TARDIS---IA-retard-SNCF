import pandas as pd
import streamlit as st
import folium
from streamlit_folium import st_folium
import streamlit.components.v1 as components
import random
import plotly.express as px
from streamlit_extras.switch_page_button import switch_page

df = pd.read_csv("cleaned_dataset.csv", delimiter=";")


st.set_page_config(layout="wide", page_title="Dashboard Ferroviaire")

# css pour les boutons puisque on a pas le choix que de METTRE DU CSS
st.markdown(
    """ 
    <style>
    .stButton > button { width: 100%; border-radius: 5px; }
    .header-container { display: flex; justify-content: space-between; align-items: center; }
    </style>
    """,
    unsafe_allow_html=True,
)


df2 = pd.read_csv("cleaned_dataset2.csv", sep=";")
liste_gares = sorted(
    list(set(df2["Gare de départ"].unique()) | set(df2["Gare d'arrivée"].unique()))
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

# bandeau
cards_html = ""
for i in range(10):
    g1, g2 = random.sample(liste_gares, 2)
    cards_html += f"""
    <div class="card">
        <div class="card-title">{g1} → {g2}</div>
        <div class="card-text">Retard estimé : {random.randint(1, 17)} min</div>
    </div>
    """

# css du bandeau
marquee_html = f"""
<style>
    .marquee-container {{ width: 100%; overflow: hidden; white-space: nowrap; background-color: #f0f2f6; padding: 10px 0; border-radius: 10px; font-family: sans-serif; }}
    .marquee-content {{ display: inline-block; padding-left: 100%; animation: marquee 30s linear infinite; }}
    .card {{ display: inline-block; background: white; border-radius: 8px; padding: 15px; margin-right: 50px; box-shadow: 2px 2px 10px rgba(0,0,0,0.1); min-width: 200px; }}
    .card-title {{ font-weight: bold; color: #0a10c2; margin-bottom: 5px; }}
    @keyframes marquee {{ 0% {{ transform: translate(0, 0); }} 100% {{ transform: translate(-100%, 0); }} }}
</style>
<div class="marquee-container"><div class="marquee-content">{cards_html}</div></div>
"""
components.html(marquee_html, height=120)


col_left, col_mid, col_right = st.columns([1, 1, 1], gap="large")

# column de gauche
with col_left:
    l, r = st.columns([3, 1])
    l.subheader("📊 Data")
    if r.button("➕", key="b1"):
        st.switch_page("pages/view_data.py")

    # tt les datas pour le graph comme dans view data
    dataf = (
        df.groupby(df.columns[3])
        .agg({df.columns[12]: "sum", df.columns[5]: "sum"})
        .reset_index()
    )
    dataf.columns = ["Gare", "Train en retard", "Train prévu"]

    fig = px.bar(
        dataf.melt(id_vars="Gare", var_name="Type", value_name="Nombre"),
        x="Gare",
        y="Nombre",
        color="Type",
        barmode="group",
        title="Prévus vs Retards",
    )
    fig.update_layout(xaxis={"categoryorder": "total descending"}, height=400)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(dataf, use_container_width=True, hide_index=True)

    # redirection vers page viewdata
    if st.button("Voir +", key="b2"):
        st.switch_page("pages/view_data.py")

# column du mid
with col_mid:
    st.subheader("🚉 Informations Gares")
    st.multiselect("Rechercher :", liste_gares)
    st.dataframe(
        pd.DataFrame({"Gares": liste_gares}),
        use_container_width=True,
        height=250,
        hide_index=True,
    )

    # valeurs %
    ext = df2["Prct retard pour causes externes"].mean()
    inf = df2["Prct retard pour cause infrastructure"].mean()
    tra = df2["Prct retard pour cause gestion trafic"].mean()
    mat = df2["Prct retard pour cause matériel roulant"].mean()
    gar = df2[
        "Prct retard pour cause gestion en gare et réutilisation de matériel"
    ].mean()
    tt = ext + inf + tra + mat + gar

    # cause des retards
    st.write(f"Causes externes : {round(ext, 1)}%")
    st.progress(ext / tt)
    st.write(f"Infrastructure : {round(inf, 1)}%")
    st.progress(inf / tt)
    st.write(f"Gestion trafic : {round(tra, 1)}%")
    st.progress(tra / tt)
    st.write(f"Matériel roulant : {round(mat, 1)}%")
    st.progress(mat / tt)
    st.write(f"Gestion en gare : {round(gar, 1)}%")
    st.progress(gar / tt)

    # truc en bas pour plus tard car j'ai la grosse flemmmmmmme
    st.markdown("### État du réseau")
    st.success("V2 en cours")


# COlumn de droite
with col_right:
    if "g1_val" not in st.session_state:
        st.session_state.update({"g1_val": "", "g2_val": "", "last_map_click": None})

    l, r = st.columns([2, 2])

    # sub column de gauche
    l.subheader("📍 Trajet")
    # sub column de droite
    if r.button("➕ Comparateur"):
        st.switch_page("pages/Prevision.py")

    # deux column de gare
    c1, c2 = st.columns(2)
    c1.text_input("Départ", value=st.session_state.g1_val, disabled=True)
    c2.text_input("Arrivée", value=st.session_state.g2_val, disabled=True)

    # ligne pour les rendre visible ou non (merci internet)
    visibles = (
        set(
            df2[df2["Gare de départ"] == st.session_state.g1_val][
                "Gare d'arrivée"
            ].unique()
        )
        | {st.session_state.g1_val}
        if st.session_state.g1_val
        else set(gares_coords.keys())
    )

    # petite map folium
    m = folium.Map(location=[46.6, 1.8], zoom_start=5)
    for g, co in gares_coords.items():
        if g in visibles:
            # met en couleur vert si c'est la premiere depart sinon red
            folium.Marker(
                co,
                tooltip=g,
                icon=folium.Icon(
                    color="green"
                    if g == st.session_state.g1_val
                    else "red"
                    if g == st.session_state.g2_val
                    else "blue"
                ),
            ).add_to(m)

    res = st_folium(m, height=350, use_container_width=True, key="map")

    # tres pratique permet de recuperer le dernier marker clicker et de le stocker dcp
    if res and res.get("last_object_clicked_tooltip"):
        clicked = res["last_object_clicked_tooltip"]
        if clicked != st.session_state.last_map_click:
            st.session_state.last_map_click = clicked
            if not st.session_state.g1_val:
                st.session_state.g1_val = clicked
            elif not st.session_state.g2_val and clicked != st.session_state.g1_val:
                st.session_state.g2_val = clicked
            st.rerun()

    # si y a les deux gares de selectionner on prend toutes nos infos
    if st.session_state.g1_val and st.session_state.g2_val:
        info = df2[
            (df2["Gare de départ"] == st.session_state.g1_val)
            & (df2["Gare d'arrivée"] == st.session_state.g2_val)
        ]
        if not info.empty:
            st.metric(
                f"{st.session_state.g1_val} → {st.session_state.g2_val}",
                f"{int(info['Durée moyenne du trajet'].iloc[0])} min",
                f"+{round(info[df2.columns[15]].mean(), 1)} min retard",
            )
        else:
            st.error("Indisponible")

    # last column ici pour reset les choix car jsp ou le mettrre d'autre + voire plus redirect
    b1, b2 = st.columns(2)
    if b1.button("Reset"):
        st.session_state.update({"g1_val": "", "g2_val": "", "last_map_click": None})
        st.rerun()
    if b2.button("Voir +", key="b3"):
        st.switch_page("pages/Prevision.py")
