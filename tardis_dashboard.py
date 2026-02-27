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
st.set_page_config(layout="wide")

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
