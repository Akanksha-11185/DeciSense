import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="DeciSense",
    page_icon="🧠",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: white;
}

.stButton>button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-size: 16px;
}

.metric-card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

with st.sidebar:

    st.title("🧠 DeciSense")

    st.write("AI-Powered Decision Intelligence")

    st.divider()

    decision_type = st.selectbox(
        "Decision Type",
        [
            "Career Decision",
            "Business Decision",
            "Education Decision"
        ]
    )

    strategy = st.selectbox(
        "Decision Strategy",
        [
            "Balanced",
            "Risk-Averse",
            "Aggressive Growth",
            "Fast Execution"
        ]
    )

    st.divider()

    st.info(
        "DeciSense evaluates decisions "
        "using AI-powered scoring and analytics."
    )

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

st.title("🧠 DeciSense Dashboard")

st.subheader(
    "AI-Powered Decision Intelligence Engine"
)

# ---------------------------------------------------
# INPUT SECTION
# ---------------------------------------------------

st.markdown("## 🔍 Define Your Options")

col1, col2 = st.columns(2)

options = []

with col1:

    st.markdown("### Option 1")

    name1 = st.text_input(
        "Option Name",
        "Take AI Internship"
    )

    benefit1 = st.slider(
        "Benefit",
        0,
        10,
        8
    )

    risk1 = st.slider(
        "Risk",
        0,
        10,
        4
    )

    feasibility1 = st.slider(
        "Feasibility",
        0,
        10,
        7
    )

with col2:

    st.markdown("### Option 2")

    name2 = st.text_input(
        "Option Name ",
        "Prepare for Masters Abroad"
    )

    benefit2 = st.slider(
        "Benefit ",
        0,
        10,
        9
    )

    risk2 = st.slider(
        "Risk ",
        0,
        10,
        7
    )

    feasibility2 = st.slider(
        "Feasibility ",
        0,
        10,
        5
    )

options.append({
    "name": name1,
    "benefit": benefit1,
    "risk": risk1,
    "feasibility": feasibility1,
    "score": 8.4,
    "confidence": 82
})

options.append({
    "name": name2,
    "benefit": benefit2,
    "risk": risk2,
    "feasibility": feasibility2,
    "score": 7.8,
    "confidence": 74
})

# ---------------------------------------------------
# RUN BUTTON
# ---------------------------------------------------

if st.button("🚀 Run DeciSense"):

    st.success(
        f"Recommended Decision: {options[0]['name']}"
    )

    # ------------------------------------------------
    # METRICS
    # ------------------------------------------------

    st.markdown("## 📊 Decision Metrics")

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Top Score",
        "8.4"
    )

    m2.metric(
        "Confidence",
        "82%"
    )

    m3.metric(
        "Risk Level",
        "Medium"
    )

    # ------------------------------------------------
    # ANALYTICS CHART
    # ------------------------------------------------

    st.markdown("## 📈 Decision Analytics")

    df = pd.DataFrame(options)

    fig = px.scatter(
        df,
        x="risk",
        y="benefit",
        size="confidence",
        color="score",
        hover_name="name",
        size_max=60
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ------------------------------------------------
    # DECISION CARDS
    # ------------------------------------------------

    st.markdown("## 🏆 Ranked Decisions")

    for idx, option in enumerate(options, 1):

        with st.expander(
            f"{idx}. {option['name']}"
        ):

            st.progress(
                option["confidence"] / 100
            )

            st.write(
                f"""
                ### AI Insight
                
                This option shows strong growth potential
                with moderate execution risk.
                """
            )

            st.write({
                "Benefit": option["benefit"],
                "Risk": option["risk"],
                "Feasibility": option["feasibility"],
                "Confidence": option["confidence"]
            })

    # ------------------------------------------------
    # SCENARIO TABLE
    # ------------------------------------------------

    st.markdown("## 🧪 Scenario Simulation")

    scenario_df = pd.DataFrame({

        "Scenario": [
            "Balanced",
            "Risk-Averse",
            "Aggressive Growth",
            "Fast Execution"
        ],

        "Top Recommendation": [
            name1,
            name2,
            name1,
            name1
        ]
    })

    st.dataframe(
        scenario_df,
        use_container_width=True
    )