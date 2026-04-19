import streamlit as st
import seaborn as sns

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

st.title("Daten")

st.dataframe(df)
st.data_editor(df)
# st.table(df)

csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Daten herunterladen",
    csv,
    "restaurantdaten.csv",
    "text/csv"
)