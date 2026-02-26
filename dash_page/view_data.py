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
    for cause, index in zip(probleme.keys(), [21, 22, 23, 24, 25, 26]):
        if liste_des_gare not in probleme[cause]:
            probleme[cause][liste_des_gare] = j[index]
        else:
            probleme[cause][liste_des_gare] += j[index]
# df = pd.DataFrame(probleme)
# df["Gares"] = list(probleme["externes"].keys())

ax = df.plot.bar(stacked=True, figsize=(20, 8))


df = pd.DataFrame(
    {
        "col1": df["Gares"].values,
        "col2": df["Gares"].values,
        "col3": df["Gares"].values
    }
)

st.bar_chart(df, x="col1", y="col2", color="col3")