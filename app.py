import pandas as pd
import streamlit as st
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

variables = ["tmax", "tmin", "pluie", "humidite", "pression", "vent", "saison_pluies"]
# données et cible
df = pd.read_csv("meteo_dakar.csv")
df["saison_pluies"] = pd.to_datetime(df["date"]).dt.month.isin([7, 8, 9, 10]).astype(int)
df["pluie_next"] = df["pluie"].shift(-1)
df = df.iloc[:-1].copy()
df["pluie_demain"] = (df["pluie_next"] >= 1).astype(int)
train = df[df["date"] < "2023-01-01"]

modele = make_pipeline(StandardScaler(), LogisticRegression())
modele.fit(train[variables], train["pluie_demain"])

st.title("Va-t-il pleuvoir demain à Dakar ?")

# une case de saisie par variable, préremplie avec la valeur médiane
saisie = {v: st.number_input(v, value=float(train[v].median()))
          for v in variables if v != "saison_pluies"}

mois = st.selectbox("Mois d'aujourd'hui", range(1, 13))
saisie["saison_pluies"] = int(mois in [7, 8, 9, 10])

if st.button("Prédire"):
    proba = modele.predict_proba(pd.DataFrame([saisie]))[0, 1]
    st.metric("Probabilité estimée de pluie", f"{proba:.0%}")
    if proba >= 0.2:
        st.warning("Alerte : pluie possible demain")
    else:
        st.success("Pas d'alerte pluie")