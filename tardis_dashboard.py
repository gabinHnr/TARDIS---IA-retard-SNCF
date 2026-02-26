import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
import plotly.express as px
# ==================================================================
# Mise en page du site
# ==================================================================
st.logo("logo.png" , size="large")



# st.sidebar.title("Sommaire")
# pages = ["Le Projet", "Exploration des données"]
# # page = st.sidebar.radio("Go to :", pages)
# page = st.sidebar.radio("Aller vers la page :", pages)

projet = st.Page(
    page='dash_page/projet.py',
    title="Le Projet",
    default=True,

)

data_view = st.Page(
    page='dash_page/view_data.py',
    title="Exploration des données",
    

)
pg = st.navigation(pages=[projet, data_view])
pg.run()



footer="""<style>
.footer {
position: fixed;
left: 0;
bottom: 0;
width: 100%;
background-color: white;
color: black;
text-align: center;
}
</style>
<div class="footer">
<p>Gabin Hannier | Louis Zoonekynd | Bastian Hanart<br>2026 - TARDIS - { EPITECH }</p>

</div>
"""
st.markdown(footer,unsafe_allow_html=True)
# ==================================================================
# Netoyage des donnes
# ==================================================================

df = pd.read_csv("project_dataset.csv", delimiter=";")
df.drop_duplicates()

df["Date"] = df["Date"].str.strip().apply(lambda x: str(x).replace("/", "-"))
df["Date"] = df["Date"].str.strip().apply(lambda x: str(x).replace(" ", "-"))
df["Date"] = pd.to_datetime(df["Date"], format="mixed").dt.strftime("%Y-%m")
df["Gare de départ"] = df["Gare de départ"].str.strip()
df["Gare d'arrivée"] = df["Gare d'arrivée"].str.strip()

df["Gare de départ"] = df["Gare de départ"].str.upper()
df["Gare d'arrivée"] = df["Gare d'arrivée"].str.upper()

for column in df.columns.values:
    if (
        column == "Commentaire annulations"
        or column == "Commentaire retards au départ"
        or column == "Commentaire retards à l'arrivée"
    ):
        pass
    else:
        df[column] = df[column].apply(lambda x: str(x).replace(" min", ""))
        df[column] = df[column].apply(lambda x: str(x).replace("%", ""))
        df.dropna(subset=[column], inplace=True)
        df = df.drop(df[df[column].astype(str) == "nan"].index)
        df[column] = df[column].apply(lambda x: str(x).replace(",", "."))
        if column == "Gare de départ" or column == "Gare d'arrivée":
            df[column] = df[column].apply(lambda x: str(x).replace("ST ", "SAINT "))
        if (
            column == "Date"
            or column == "Service"
            or column == "Gare de départ"
            or column == "Gare d'arrivée"
        ):
            pass
        else:
            df[column] = df[column].astype(float)


df = df.drop(df[df["Durée moyenne du trajet"].astype(float) == 0.0].index)
df = df.drop(
    df[df["Retard moyen de tous les trains au départ"].astype(float) < 0.0].index
)
df = df.drop(
    df[df["Retard moyen de tous les trains à l'arrivée"].astype(float) < 0.0].index
)
df = df.drop(df[df["Gare de départ"] == str(0)].index)
df = df.drop(df[df["Gare d'arrivée"] == str(0)].index)


def merge_columns(column1, column2):
    df["Gares"] = df[column1] + " / " + df[column2]
    df.to_csv("cleaned_dataset.csv", sep=";", index=False)


merge_columns("Gare de départ", "Gare d'arrivée")

# ==================================================================
# Preparation des data pour graph
# ==================================================================

# graph1

listeGareD = {}
listeGareD2 = {}

for j in df.values:
    if j[2] not in listeGareD.keys():
        listeGareD[j[2]] = j[8]
        listeGareD2[j[2]] = j[5]

    else:
        listeGareD[j[2]] += j[8]
        listeGareD2[j[2]] += j[5]

dataf = pd.DataFrame(
    {
        "Gare": listeGareD.keys(),
        "Valeur1": listeGareD.values(),
        "Valeur2": listeGareD2.values(),
    }
)

graph1_data = dataf.melt(
    id_vars="Gare",
    value_vars=["Valeur1", "Valeur2"],
    var_name="var",
    value_name="Valeur",
)
# graph2

listeGareA = {}
listeGareA2 = {}

for j in df.values:
    if j[3] not in listeGareA.keys():
        listeGareA[j[3]] = j[12]
        listeGareA2[j[3]] = j[5]

    else:
        listeGareA[j[3]] += j[12]
        listeGareA2[j[3]] += j[5]

dataf = pd.DataFrame(
    {
        "Gare": listeGareA.keys(),
        "Valeur1": listeGareA.values(),
        "Valeur2": listeGareA2.values(),
    }
)

graph2_data = dataf.melt(
    id_vars="Gare",
    value_vars=["Valeur1", "Valeur2"],
    var_name="var",
    value_name="Valeur",
)

# graph3
graph1 = px.bar(
    graph1_data,
    x="Gare",
    y="Valeur",
    color="var",
    barmode="group"
)


graph2 = px.bar(
    graph2_data,
    x="Gare",
    y="Valeur",
    color="var",
    barmode="group"
)

