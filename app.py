import streamlit as st
from finance_agent import finance_agent
from travel_agent import travel_agent
from tools import COUNTRY_DATA


# ---------- PAGE CONFIG ---------- #
st.set_page_config(
    page_title="Nexus AI | Multi-Agent System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------- CUSTOM CSS ---------- #
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}


/* Background */
.stApp {
    background:
        radial-gradient(circle at 20% 20%, #1e1b4b, transparent 40%),
        radial-gradient(circle at 80% 80%, #0ea5e9, transparent 40%),
        radial-gradient(circle at 40% 80%, #9333ea, transparent 40%),
        #020617;
    color: #f8fafc;
}


/* Hero Title */
.hero-text {
    background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 54px;
    font-weight: 800;
    text-align: center;
    letter-spacing: -1px;
    margin-bottom: 5px;
}


/* Subtitle */
.subtitle-text {
    text-align: center;
    color: #94a3b8;
    font-size: 18px;
    margin-bottom: 40px;
}


/* Glass Card */
.glass-card {
    background: rgba(255, 255, 255, 0.04);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 20px;
    padding: 35px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.6);
}


/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    background-color: rgba(255,255,255,0.05);
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.1);
}


/* Input */
.stTextInput input {
    background-color: rgba(255,255,255,0.05);
    border-radius: 12px;
}


/* Button */
.stButton>button {
    width: 100%;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    color: white;
    border-radius: 12px;
    padding: 12px;
    font-weight: 600;
    border: none;
    transition: 0.25s;
}

.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(139,92,246,0.5);
}


/* Success */
.stSuccess {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------- HEADER ---------- #
st.markdown('<div class="hero-text">Nexus Intelligence</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-text">Next-generation multi-agent intelligence platform</div>', unsafe_allow_html=True)


# ---------- SAFETY CHECK ---------- #
if not COUNTRY_DATA:
    st.error("Country data not loaded.")
    st.stop()


# ---------- AGENT SELECTION ---------- #

agent_map = {
    "📈 Finance Agent": "finance",
    "🌍 Travel Agent": "travel"
}

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    selected_label = st.selectbox(
        "Choose your specialized agent",
        list(agent_map.keys())
    )

agent_choice = agent_map[selected_label]


st.markdown("")


# ================= FINANCE AGENT ================= #

if agent_choice == "finance":

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    st.subheader("Market Intelligence Engine")

    country = st.selectbox(
        "Select Market Region",
        list(COUNTRY_DATA.keys()),
        key="finance_country"
    )

    if st.button("Run Market Analysis", key="finance_button"):

        with st.spinner("Analyzing real-time financial signals..."):

            result = finance_agent(country)

        st.success("Analysis Complete")

        st.markdown(result)

        st.markdown("### Stock Exchange Location")

        st.link_button(
            "Open in Google Maps",
            COUNTRY_DATA[country]["map"]
        )

    st.markdown('</div>', unsafe_allow_html=True)



# ================= TRAVEL AGENT ================= #

elif agent_choice == "travel":

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    st.subheader("AI Travel Intelligence")

    colA, colB = st.columns(2)

    with colA:

        city = st.text_input(
            "Destination City",
            placeholder="Example: Tokyo",
            key="travel_city"
        )

    with colB:

        days = st.slider(
            "Trip Duration (days)",
            1,
            7,
            3,
            key="travel_days"
        )


    if st.button("Generate Travel Plan", key="travel_button"):

        if city.strip() == "":

            st.warning("Please enter a destination city.")

        else:

            with st.spinner("Designing optimized travel itinerary..."):

                result = travel_agent(city, days)

            st.success("Travel Plan Ready")

            st.markdown(result)

    st.markdown('</div>', unsafe_allow_html=True)
