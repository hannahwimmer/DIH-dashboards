import streamlit as st
import seaborn as sns

st.set_page_config(layout="wide")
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

st.title("Restaurant Dashboard")
col1, col2 = st.columns([0.2,0.8])

with col1:
    st.image("Examples/example03/image.png", width="stretch")
with col2:
    st.markdown("""Willkommen zur **Dashboard Demo-App** mit mehreren Seiten!  
        Hier sehen wir uns nun den Restaurant-Datensatz genauer an - auf mehreren
        verschiedenen 'Pages'.""")
    st.write("""
        Einfach eine 'Page' in der Sidebar auswählen, zu der dann navigiert werden soll.  
        Per Default wird die Page unter dem Namen des dazugehörigen `.py`-files angezeigt.
        """)
