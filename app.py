import streamlit as st
from finance_agent import finance_agent
from travel_agent import travel_agent
from tools import COUNTRY_DATA


st.set_page_config(
    page_title="Multi-Agent Intelligence System",
    layout="wide"
)

st.title("🤖 Multi-Agent Intelligence System")


agent_choice = st.selectbox(
    "Choose an Agent",
    ["Finance Agent", "Travel Agent"]
)


# -------- FINANCE -------- #

if agent_choice == "Finance Agent":

    st.write("Analyze currencies, exchange rates, and stock markets in real time.")

    country = st.selectbox(
        "Select a Country",
        list(COUNTRY_DATA.keys())
    )

    if st.button("Analyze Market"):

        with st.spinner("Fetching real-time financial data..."):
            result = finance_agent(country)

        st.success("Analysis Ready ✅")

        st.markdown(result)

        st.subheader("📍 Stock Exchange Location")

        st.link_button(
            "Open in Google Maps",
            COUNTRY_DATA[country]["map"]
        )


# -------- TRAVEL -------- #

elif agent_choice == "Travel Agent":

    st.write("Plan intelligent trips with real-time weather insights.")

    city = st.text_input("Enter Destination City")
    days = st.slider("Number of Days", 1, 7, 3)

    if st.button("Generate Trip Plan"):

        if city.strip() == "":
            st.warning("Please enter a city.")
            st.stop()

        with st.spinner("Designing your trip..."):
            result = travel_agent(city, days)

        st.success("Trip Plan Ready ✈️")

        st.markdown(result)  
