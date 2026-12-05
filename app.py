import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CityWatch AI",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ CityWatch AI")
st.caption("Smart CCTV Event Analysis System")
st.info("Simulation Mode - Fictional Event Data")

data = {
    "Event ID": ["E001", "E002", "E003",
                 "E004", "E005", "E006"],
    "Camera": ["CAM-01", "CAM-02", "CAM-03",
               "CAM-01", "CAM-04", "CAM-02"],
    "Event": ["Motion", "Obstruction", "Offline",
              "Motion", "Obstruction", "Motion"],
    "Time": ["09:15", "10:20", "11:30",
             "12:45", "14:10", "15:30"],
    "Status": ["Reviewed", "Pending", "Pending",
               "Reviewed", "Pending", "Reviewed"]
}

df = pd.DataFrame(data)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    ["Dashboard", "Event Analysis",
     "Event Records", "Reports"]
)

if page == "Dashboard":

    st.header("System Overview")

    a, b, c, d = st.columns(4)

    a.metric("Demo Cameras", df["Camera"].nunique())
    b.metric("Total Events", len(df))
    c.metric("Pending", (df["Status"] == "Pending").sum())
    d.metric("Reviewed", (df["Status"] == "Reviewed").sum())

    st.subheader("Event Statistics")
    st.bar_chart(df["Event"].value_counts())

    st.subheader("Recent Events")
    st.dataframe(df, use_container_width=True)

elif page == "Event Analysis":

    st.header("Event Analytics")

    st.subheader("Events by Type")
    st.bar_chart(df["Event"].value_counts())

    st.subheader("Events by Camera")
    st.bar_chart(df["Camera"].value_counts())

elif page == "Event Records":

    st.header("Search Event Records")

    search = st.text_input("Search camera or event type")

    filtered = df[
        df["Camera"].str.contains(
            search, case=False, regex=False
        ) |
        df["Event"].str.contains(
            search, case=False, regex=False
        )
    ]

    st.dataframe(filtered, use_container_width=True)

elif page == "Reports":

    st.header("Generate Reports")

    st.dataframe(df, use_container_width=True)

    st.download_button(
        "Download CSV Report",
        df.to_csv(index=False),
        file_name="citywatch_report.csv",
        mime="text/csv"
    )

st.sidebar.divider()
st.sidebar.caption("CityWatch AI | Version 2.0")