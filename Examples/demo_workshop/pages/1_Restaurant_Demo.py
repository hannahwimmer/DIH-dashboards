import streamlit as st
import pandas as pd
import plotly.express as px


st.title("Streamlit Demo")
st.set_page_config(layout="wide")

st.header("Erste Demo für DIH Workshop")

st.subheader("Reading the dataframe")
st.markdown("Hallo **Welt**!")

file = st.file_uploader("Upload data!")

if file:
    st.badge("Upload successful!", color="green")
    df = pd.read_csv(file)

    with st.expander("More info on dataframe..."):
        st.dataframe(df)

    day = st.selectbox("Select day", 
    df["day"].unique(), index=None)

    if day:
        st.write(day)

        df_filtered = df[df["day"]==day]

        fig = px.scatter(
            df_filtered,
            x="total_bill",
            y="tip",
            color="smoker",
            labels={
                "total_bill": "Gesamtbetrag",
                "tip": "Trinkgeld",
                "smoker": "Raucherstatus"
            },
            color_discrete_map={
                "No": "red",
                "Yes": "gray"
            }
        )
        fig.update_traces(
            marker=dict(size=10, opacity=0.7)
        )

        st.plotly_chart(fig)

        st.subheader("Metriken")

        col1, col2, col3, col4 = st.columns(4, border=True)
        col1.metric("Avg. total bill",
            f"{df_filtered["total_bill"].mean():.2f}€"
            )
        col2.metric("Avg. tip",
            f"{df_filtered["tip"].mean():.2f}€"
            )
        col3.metric("of which women",
            f"{len(df_filtered[df_filtered["sex"]=="Female"])}"
        )
        col4.metric("of which men",
            f"{len(df_filtered[df_filtered["sex"]=="Male"])}"
        )

        means_std = (df_filtered.groupby("sex")["tip"]
            .agg(["mean", "std"])
            .reset_index())


        fig2 = px.bar(
            means_std,
            x="sex",
            y="mean",
            color="sex",
            opacity=0.5,
            title="Mean tips per sex",
            error_y="std",
            color_discrete_map={
                "Male": "red",
                "Female": "gray"
            }
        )

        st.plotly_chart(fig2)

        csv = df_filtered.to_csv(index=False)
        st.download_button("Download dataframe",
            csv,
            "Examples/data.csv")

else:
    st.badge("No file uploaded yet!", color="red")
