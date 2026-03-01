import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
import plotly.express as px
from tardis_dashboard import *


df = pd.read_csv("cleaned_dataset.csv", delimiter=";")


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
        "Train en retard": listeGareD.values(),
        "Train prévu": listeGareD2.values(),
    }
)

graph1_data = dataf.melt(
    id_vars="Gare",
    value_vars=["Train en retard", "Train prévu"],
    var_name="Légende",
    value_name="Nombre de trajet prévu",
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
        "Train en retard": listeGareA.values(),
        "Train prévu": listeGareA2.values(),
    }
)

graph2_data = dataf.melt(
    id_vars="Gare",
    value_vars=["Train en retard", "Train prévu"],
    var_name="Légende",
    value_name="Nombre de trajet prévu",
)

# graph3
graph1 = px.bar(
    graph1_data, x="Gare", y="Nombre de trajet prévu", color="Légende", barmode="group"
)


graph2 = px.bar(
    graph2_data, x="Gare", y="Nombre de trajet prévu", color="Légende", barmode="group"
)


graph1_col, graph2_col = st.columns(2)
with graph1_col:
    st.write("### Départ")
    st.plotly_chart(graph1, use_container_width=True)

with graph2_col:
    st.write("### Arrivée")
    st.plotly_chart(graph2, use_container_width=True)

st.write("### Proportion des retards par gare et par type de retard")

probleme = {
    "externes": {},
    "infrastructure": {},
    "trafic": {},
    "materiel": {},
    "gestion": {},
    "voyageurs": {},
}

for j in df.values:
    liste_des_gare = j[2]
    for cause, index in zip(probleme.keys(), [21, 22, 23, 24, 25]):
        if liste_des_gare not in probleme[cause]:
            probleme[cause][liste_des_gare] = j[index]
        else:
            probleme[cause][liste_des_gare] += j[index]

problems_df = pd.DataFrame(probleme)

st.bar_chart(problems_df, height=420)


NombreLst = []
MoyenneLst = []
PrctLst = []
AutereLst = []

dfClean = pd.read_csv("cleaned_dataset.csv", delimiter=";")
for e in dfClean.columns.values:
    if "Nombre" in e:
        NombreLst.append(e)
    elif "moyenne" in e or "moyen" in e:
        MoyenneLst.append(e)
    elif "Prct" in e:
        PrctLst.append(e)
    else:
        AutereLst.append(e)

labels = PrctLst

sizes = []
for nbr in labels:
    sizes.append(dfClean[nbr].sum())

labels = PrctLst
sizes = []
for nbr in labels:
    sizes.append(dfClean[nbr].sum())

fig1, ax1 = plt.subplots()
ax1.pie(sizes, labels=labels, startangle=90)
ax1.axis("equal")  # Equal aspect ratio ensures that pie is drawn as a circle.


ig, ax = plt.subplots()

moeyn = MoyenneLst
counts = dfClean[moeyn].sum()
bar_colors = [
    "tab:red",
    "tab:blue",
    "tab:pink",
    "tab:orange",
    "tab:purple",
    "tab:green",
]

problems_df = pd.DataFrame(counts, moeyn)

st.write("### Durée en moyenne")
people = NombreLst
y_pos = np.arange(len(people))
values = dfClean[people].sum().reset_index()
values.columns = ["Données chiffres", "total"]
fig = px.bar(values, x="total", y="Données chiffres", orientation="h")


fig1_col, fig2_col = st.columns(2)
with fig1_col:
    st.bar_chart(problems_df)


with fig2_col:
    st.write("### Répartition des catégories de retard")
    st.pyplot(fig1)

st.write(fig)


st.write("### Données quantifiables en nombre")


# =============================================================================================#
#                                        graph qui lag en bas
# =============================================================================================#

# partie calcul pour les interdits etc, tout le big calcul au dessus
ListGare = []
GareToScore = {}

interdit = ["nan", None, 0, "0.0", 0.0, "0"]

for e in dfClean["Gare de départ"]:
    if e not in ListGare:
        ListGare.append(e)
for e in dfClean["Gare d'arrivée"]:
    if e not in ListGare:
        ListGare.append(e)


for GareL in ListGare:
    GareToScore[GareL] = 0

score = 0
for i, gare in enumerate(ListGare):
    valueGare = dfClean.loc[dfClean["Gare de départ"] == ListGare[i]]
    for column in valueGare:
        for ValColumn in valueGare[column]:
            # print(ValColumn)
            if str(ValColumn) not in interdit:
                # print(str(ValColumn))
                score += 1
    scoretp = GareToScore[gare]
    GareToScore[gare] = score + scoretp
    score = 0

for i, gare in enumerate(ListGare):
    valueGare = dfClean.loc[dfClean["Gare d'arrivée"] == ListGare[i]]
    for column in valueGare:
        for ValColumn in valueGare[column]:
            # print(ValColumn)
            if str(ValColumn) not in interdit:
                # print(str(ValColumn))
                score += 1
    scoretp = GareToScore[gare]
    GareToScore[gare] = score + scoretp
    score = 0


# partie affichage

dataf = pd.DataFrame({"Gare": GareToScore.keys(), "Gares": GareToScore.values()})

dataf = dataf.melt(
    id_vars="Gare",
    value_vars=["Gares"],
    var_name="var",
    value_name="Nombre d'occurrences",
)

# st.bar_chart("Gare")

# st.bar_chart(dataf.set_index("Gare")["Nombre d'occurrences"])


Mydf = dataf.groupby("Gare")["Nombre d'occurrences"].sum().reset_index()
graphbugge = px.bar(Mydf, x="Nombre d'occurrences", y="Gare")

st.write("### Nombre d'occurrences par gares")
st.plotly_chart(graphbugge, width="stretch")
