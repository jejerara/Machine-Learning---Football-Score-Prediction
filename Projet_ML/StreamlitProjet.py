
# pip install streamlit
# cd Desktop
# streamlit run StreamlitProjet.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import numpy as np
import Report
import Data_Analysis




#page de configuration
st.set_page_config(page_title="Projet Machine Learning", page_icon=":chart_with_upwards_trend:", layout="wide")

# barre sur le coté   
st.sidebar.markdown("""
<style>
.centered-text {
    font-size: 14px;  /* Set font size */
    color: #007BFF;  /* Blue color */
    text-align: center;  /* Center text alignment */
    margin-top: 0px;  /* Adjust top margin if needed */
    padding-top: 0px;  /* Adjust padding at the top if needed */
}
</style>
<p class="centered-text">
    Projet Machine Learning
</p>
""", unsafe_allow_html=True)




#fichier CSV du Scrapping
datascrapp = pd.read_csv("matchesLigue1.csv")


#fichier CSV data
data = pd.read_csv("data_set_ligue_1.csv")


def styled_header(text, level):
    return f'<{level} style="color:#333333; text-decoration:underline;">{text}</{level}>'

# menu de gauche
menu = st.sidebar.radio("Menu", ["Rapport Projet", "Analyse de données"])



#1
if menu == "Rapport Projet":

    Report.Rapport(data, datascrapp)


#2
elif menu == "Analyse de données":

    Data_Analysis.Vizualisation(data, datascrapp)




st.sidebar.markdown("---")
st.sidebar.markdown("""
<p style="font-size: 14px;">
    Développé par Gabriel Benque et Gallula Raphael
</p>
""", unsafe_allow_html=True)
st.sidebar.markdown("---")



st.markdown(
    """ 
""")
 
 
st.sidebar.markdown("""
<p style="text-align: center; font-size: 12px; margin-bottom: 0;">
Cours dispensé par Florian Yger
</p>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<p style="text-align: center; font-size: 12px; margin-bottom: 0;">
    Université de Paris Dauphine | PSL
</p>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<p style="text-align: center; font-size: 12px; margin-bottom: 0;">
    © 2024 - Tous droits réservés
</p>
""", unsafe_allow_html=True)