import streamlit as st
import seaborn as sns
import plotly.express as px

# Daten laden
df = sns.load_dataset("tips")

# Spalten und Spaltenwerte auf Deutsch übersetzen
df = df.rename(columns={
    "total_bill": "Gesamtbetrag",
    "tip": "Trinkgeld",
    "sex": "Geschlecht",
    "smoker": "Raucher",
    "day": "Tag",
    "time": "Tageszeit",
    "size": "Personen"
})

df["Geschlecht"] = df["Geschlecht"].astype(str).replace({
    "Male": "männlich",
    "Female": "weiblich"
})

df["Raucher"] = df["Raucher"].astype(str).replace({
    "Yes": "Ja",
    "No": "Nein"
})

df["Tag"] = df["Tag"].astype(str).replace({
    "Thur": "Donnerstag",
    "Fri": "Freitag",
    "Sat": "Samstag",
    "Sun": "Sonntag"
})

df["Tageszeit"] = df["Tageszeit"].astype(str).replace({
    "Lunch": "Mittag",
    "Dinner": "Abend"
})

# Streamlit Dashboard erstellen
st.set_page_config(layout="wide")
st.title("Restaurant Dashboard")


tag = st.selectbox(
    "Tag auswählen",
    ["Donnerstag", "Freitag", "Samstag", "Sonntag"]
)
gefiltert = df[df["Tag"] == tag]
raucher = st.selectbox(
    "Raucher",
    ["Ja", "Nein"]
)
gefiltert = gefiltert[gefiltert["Raucher"] == raucher]


# Alles plotten
fig = px.scatter(
    gefiltert,
    x="Gesamtbetrag",
    y="Trinkgeld",
    color="Geschlecht",
    labels={
        "Gesamtbetrag": "Gesamtbetrag",
        "Trinkgeld": "Trinkgeld",
        "Geschlecht": "Geschlecht"
    },
    color_discrete_map={
        "männlich": "red",
        "weiblich": "darkgray"
    }
)
fig.update_traces(
    marker=dict(size=10, opacity=0.7)
)
st.plotly_chart(fig)



st.subheader("Kennzahlen")

col1, col2, col3, col4 = st.columns(4, border=True)
col1.metric(
    "Gesamtbetrag",
    f"{gefiltert['Gesamtbetrag'].sum():.2f}€"
)
col2.metric(
    "Trinkgeld gesamt",
    f"{gefiltert['Trinkgeld'].sum():.2f}€"
)
col3.metric(
    "Durchschnittliches Trinkgeld",
    f"{gefiltert['Trinkgeld'].mean():.2f}€"
)
col4.metric(
    "Bestellungen",
    f"{len(gefiltert)}"
)