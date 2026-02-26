import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
import plotly.express as px
from tardis_dashboard import *

st.write("# Exploration des données")



graph1_col, graph2_col = st.columns(2)
with graph1_col:
    st.write("### Départ")
    st.plotly_chart(graph1, use_container_width=True)

with graph2_col:
    st.write("### Arrivée")
    st.plotly_chart(graph2, use_container_width=True)

st.write("### Proportion des retards par gare et par type de retard")


# probleme = {
# "externes": {},
# "infrastructure": {},
# "trafic": {},
# "materiel": {},
# "gestion": {},
# "voyageurs": {},
# }
# for j in df.values:
#     liste_des_gare = j[2]
#     for cause, index in zip(probleme.keys(), [21, 22, 23, 24, 25, 26]):
#         if liste_des_gare not in probleme[cause]:
#             probleme[cause][liste_des_gare] = j[index]
#         else:
#             probleme[cause][liste_des_gare] += j[index]
# df = pd.DataFrame(probleme)
# df["Gares"] = list(probleme["externes"].keys())

# ax = df.plot.bar(stacked=True, figsize=(20, 8))
# # plt.show()

# st.write(probleme)

# st.write(probleme)
# st.write(liste_des_gare)
# st.write(liste_des_gare)
# st.write(df.values)
# st.bar_chart(ax, x=liste_des_gare, color=probleme["externes"])
