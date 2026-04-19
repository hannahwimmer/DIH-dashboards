import streamlit as st
import seaborn as sns
import plotly.express as px

df = sns.load_dataset("tips")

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

st.title("Analyse")

tag = st.sidebar.selectbox("Tag", sorted(df["Tag"].unique()))
raucher = st.sidebar.selectbox("Raucher", ["Alle", "Ja", "Nein"])

gefiltert = df[df["Tag"] == tag]

if raucher != "Alle":
    gefiltert = gefiltert[gefiltert["Raucher"] == raucher]

col1, col2 = st.columns(2)

with col1:
    fig1 = px.scatter(
        gefiltert,
        x="Gesamtbetrag",
        y="Trinkgeld",
        color="Geschlecht",
        color_discrete_map={
            "männlich": "red",
            "weiblich": "darkgray"
        },
        title="Trinkgeld vs. Gesamtbetrag"
    )
    fig1.update_traces(marker=dict(size=10, opacity=0.7))
    fig1.update_layout(template="simple_white")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    mittelwerte = (
        gefiltert.groupby("Geschlecht", as_index=False)["Trinkgeld"]
        .mean()
    )

    fig2 = px.bar(
        mittelwerte,
        x="Geschlecht",
        y="Trinkgeld",
        color="Geschlecht",
        color_discrete_map={
            "männlich": "red",
            "weiblich": "darkgray"
        },
        title="Durchschnittliches Trinkgeld"
    )
    fig2.update_layout(template="simple_white", showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)

st.map(gefiltert)