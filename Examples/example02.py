import streamlit as st
import seaborn as sns
import plotly.express as px

# Daten laden (...wieder der Restaurant-Datensatz...)
df = sns.load_dataset("tips")
df.to_csv("restaurant.csv", index=False)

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

# Sidebar einrichten
st.sidebar.title("Filter")

tag = st.sidebar.selectbox(
    "Tag",
    sorted(df["Tag"].unique())
)

raucher = st.sidebar.selectbox(
    "Raucher",
    ["Alle", "Ja", "Nein"]
)

# Daten filtern
gefiltert = df[df["Tag"] == tag].copy()

if raucher != "Alle":
    gefiltert = gefiltert[gefiltert["Raucher"] == raucher]


# Streamlit-Seite befüllen...
st.set_page_config(layout="wide")
st.title("Dashboard: Trinkgeld im Restaurant")

st.subheader("Kennzahlen")

col1, col2, col3 = st.columns(3, border=True)
col1.metric("Gesamtbetrag", f"{gefiltert['Gesamtbetrag'].sum():.2f}")
col2.metric("Trinkgeld gesamt", f"{gefiltert['Trinkgeld'].sum():.2f}")
col3.metric("Durchschnittliches Trinkgeld", f"{gefiltert['Trinkgeld'].mean():.2f}")


# Plots
st.subheader("Analyse")

col1, col2 = st.columns(2)
with col1:
    fig1 = px.scatter(
        gefiltert,
        x="Gesamtbetrag",
        y="Trinkgeld",
        color="Geschlecht",
        title="Trinkgeld vs. Gesamtbetrag",
        color_discrete_map={
            "männlich": "red",
            "weiblich": "darkgray"
        }
    )
    fig1.update_traces(marker=dict(size=10, opacity=0.7))
    fig1.update_layout(
        template="simple_white",
        legend_title="Geschlecht"
    )
    st.plotly_chart(fig1, width='content')

with col2:
    mittelwerte = (
        gefiltert.groupby("Geschlecht")["Trinkgeld"]
        .agg(["mean", "std"])
        .reset_index()
    )
    fig2 = px.bar(
        mittelwerte,
        x="Geschlecht",
        y="mean",
        color="Geschlecht",
        title="Durchschnittliches Trinkgeld",
        error_y="std",
        color_discrete_map={
            "männlich": "red",
            "weiblich": "darkgray"
        }
    )
    fig2.update_layout(
        template="simple_white",
        showlegend=False,
        xaxis_title="Geschlecht",
        yaxis_title="Durchschnittliches Trinkgeld"
    )
    st.plotly_chart(fig2, width='content')


with st.expander("Daten anzeigen"):
    st.dataframe(gefiltert)


# Daten downloaden (gegebenenfalls...)
csv = gefiltert.to_csv(index=False).encode("utf-8")
st.download_button(
    "Daten herunterladen",
    data=csv,
    file_name="restaurantdaten.csv",
    mime="text/csv"
)