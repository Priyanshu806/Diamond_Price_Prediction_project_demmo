
import streamlit as st
import pandas as pd
import html

from src.pipelines.prediction_pipeline import PredictPipeline, CustomData


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Diamond AI",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. CUSTOM CSS
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #DFE2FC;
    --navy: #172747;
    --secondary: #435477;
    --card: #F5F6FF;
    --input: #354775;
    --border: #C3CCEB;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    font-family: 'Inter', sans-serif;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

.stApp p,
.stApp label,
.stApp span,
.stApp li {
    color: var(--secondary);
}

h1, h2, h3, h4,
.main-title,
.section-title {
    color: var(--navy) !important;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    color: var(--secondary) !important;
    font-size: 15px;
    margin-bottom: 28px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #101C3A !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.sidebar-brand h2 {
    color: white !important;
    font-size: 25px;
}

.sidebar-brand p {
    color: #B9C7E4 !important;
    font-size: 12px;
}

/* Dashboard cards */

.metric-card,
.content-card {
    background: #F5F6FF !important;
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 23px;
    box-shadow: 0 5px 18px rgba(23,39,71,0.08);
}

.metric-card {
    min-height: 135px;
    margin-bottom: 12px;
}

.metric-card h3,
.content-card h3,
.content-card h4 {
    color: var(--navy) !important;
}

.metric-card p,
.content-card p {
    color: var(--secondary) !important;
    line-height: 1.8;
}

/* Metrics */

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: var(--navy) !important;
}

[data-testid="stMetricDelta"] {
    color: #237A54 !important;
}

/* Form labels */

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
.stNumberInput label,
.stSelectbox label {
    color: var(--navy) !important;
    font-weight: 700 !important;
}

/* Number input */

div[data-baseweb="input"] input {
    background: var(--input) !important;
    color: white !important;
    border: 1px solid #7185B4 !important;
    border-radius: 9px !important;
    -webkit-text-fill-color: white !important;
}

div[data-testid="stNumberInput"] button {
    background: #455B8B !important;
    color: white !important;
}

/* Select boxes */

div[data-baseweb="select"] > div {
    background: var(--input) !important;
    border: 1px solid #7185B4 !important;
}

div[data-baseweb="select"] * {
    color: white !important;
}

[role="listbox"] {
    background: #25345B !important;
}

[role="option"] {
    color: white !important;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(100deg, #7049E8, #2868EA) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 45px;
}

.stButton > button *,
.stFormSubmitButton > button * {
    color: white !important;
}

/* Chat */

.chat-user {
    background: #D7E3FF;
    color: #172747 !important;
    border: 1px solid #AFC3ED;
    padding: 16px;
    border-radius: 15px 15px 3px 15px;
    margin: 12px 0 12px 12%;
    overflow-wrap: anywhere;
}

.chat-assistant {
    background: #F5F6FF;
    color: #172747 !important;
    border: 1px solid #C3CCEB;
    padding: 18px;
    border-radius: 15px 15px 15px 3px;
    margin: 12px 12% 12px 0;
    line-height: 1.7;
    overflow-wrap: anywhere;
}

[data-testid="stChatInput"] textarea {
    color: #172747 !important;
    background: #F5F6FF !important;
}

/* Result card */

.result-card {
    background: #D5F3E5;
    border: 1px solid #9BDDBD;
    padding: 25px;
    border-radius: 16px;
    text-align: center;
}

.result-card h2,
.result-card h3 {
    color: #126B4A !important;
}

/* Alerts */

[data-testid="stAlert"] {
    border-radius: 12px;
}

[data-testid="stAlert"] p {
    color: #263957 !important;
}

/* Remove footer */

footer, #MainMenu {
    visibility: hidden;
}

/* Mobile */

@media(max-width: 768px) {
    .main-title {
        font-size: 26px;
    }

    .content-card,
    .metric-card {
        padding: 18px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. COMMON FUNCTIONS
# ==================================================

def page_header(title, subtitle):
    st.markdown(
        f'<div class="main-title">{title}</div>'
        f'<div class="subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def metric_card(icon, title, description):
    st.markdown(f"""
        <div class="metric-card">
            <h3>{icon} {title}</h3>
            <p>{description}</p>
        </div>
    """, unsafe_allow_html=True)


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
        <div class="sidebar-brand">
            <h2>💎 Diamond AI</h2>
            <p>PRICE INTELLIGENCE PLATFORM</p>
        </div>
        <hr style="border-color:#344466;">
    """, unsafe_allow_html=True)

    st.markdown("### MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "🏠 Overview",
            "💎 Price Prediction",
            "🤖 Agentic AI Advisor"
        ],
        label_visibility="collapsed"
    )

    st.write("")
    st.write("")

    st.success("Application Ready")
    st.caption("Machine Learning Prediction Engine")


# ==================================================
# 5. OVERVIEW PAGE
# ==================================================

if page == "🏠 Overview":

    page_header(
        "💎 Diamond Price Prediction",
        "Smart diamond price estimation powered by Machine Learning and Artificial Intelligence."
    )

    c1, c2, c3, c4 = st.columns(4, gap="medium")

    with c1:
        metric_card(
            "🤖", "ML Powered",
            "Intelligent price estimation"
        )

    with c2:
        metric_card(
            "💎", "9 Features",
            "Diamond quality parameters"
        )

    with c3:
        metric_card(
            "✨", "Agentic AI",
            "Intelligent recommendations"
        )

    with c4:
        metric_card(
            "⚡", "Fast & Easy",
            "Simple user experience"
        )

    st.write("")
    st.write("")

    left, right = st.columns([1, 1.4], gap="large")

    with left:

        st.markdown("""
            <div class="content-card">
                <h3>📘 Project Overview</h3>
                <p>
                    Diamond AI is a Machine Learning application
                    designed to estimate diamond prices using
                    physical and quality characteristics.
                </p>
                <hr style="border-color:#C3CCEB;">
                <h4>💎 Features Used</h4>
                <p>
                    Carat • Cut • Color • Clarity • Depth •
                    Table • X • Y • Z
                </p>
            </div>
        """, unsafe_allow_html=True)

    with right:

        st.markdown("""
            <div class="content-card">
                <h3>📊 Diamond Intelligence</h3>
        """, unsafe_allow_html=True)

        a, b, c = st.columns(3)

        with a:
            st.metric("Features", "9")

        with b:
            st.metric("Problem Type", "Regression")

        with c:
            st.metric("AI Assistant", "Available")

        st.markdown("""
                <p>
                    Explore diamond characteristics, estimate prices
                    and get intelligent diamond recommendations.
                </p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("""
        <div class="content-card">
            <h3>🚀 Explore Diamond AI</h3>
            <p>
                Use Price Prediction to estimate diamond value
                or Agentic AI Advisor to get diamond-related insights.
            </p>
        </div>
    """, unsafe_allow_html=True)


# ==================================================
# 6. PRICE PREDICTION PAGE
# ==================================================

elif page == "💎 Price Prediction":

    page_header(
        "💎 Diamond Price Prediction",
        "Enter diamond specifications to calculate an estimated price."
    )

    st.markdown("""
        <div class="content-card">
            <h3>💎 Diamond Specifications</h3>
            <p>Provide all nine features of your diamond below.</p>
        </div>
    """, unsafe_allow_html=True)

    with st.form("diamond_prediction_form"):

        col1, col2, col3 = st.columns(3, gap="medium")

        with col1:

            carat = st.number_input(
                "💎 Carat",
                min_value=0.1,
                max_value=5.0,
                value=0.50,
                step=0.01
            )

            x = st.number_input(
                "📏 X (mm)",
                min_value=0.0,
                value=5.15,
                step=0.01
            )

            cut = st.selectbox(
                "✨ Cut Quality",
                ["Fair", "Good", "Very Good", "Premium", "Ideal"]
            )

        with col2:

            depth = st.number_input(
                "📐 Depth (%)",
                min_value=0.0,
                max_value=100.0,
                value=61.5,
                step=0.1
            )

            y = st.number_input(
                "📏 Y (mm)",
                min_value=0.0,
                value=5.10,
                step=0.01
            )

            color = st.selectbox(
                "🎨 Color Grade",
                ["D", "E", "F", "G", "H", "I", "J"]
            )

        with col3:

            table = st.number_input(
                "📊 Table (%)",
                min_value=0.0,
                max_value=100.0,
                value=55.0,
                step=0.1
            )

            z = st.number_input(
                "📏 Z (mm)",
                min_value=0.0,
                value=3.15,
                step=0.01
            )

            clarity = st.selectbox(
                "🔍 Clarity Grade",
                [
                    "I1", "SI2", "SI1", "VS2",
                    "VS1", "VVS2", "VVS1", "IF"
                ]
            )

        predict = st.form_submit_button(
            "✨ Predict Diamond Price",
            use_container_width=True
        )

    # Actual trained ML prediction

    if predict:

        try:

            if x <= 0 or y <= 0 or z <= 0:

                st.error(
                    "Diamond dimensions X, Y and Z must be greater than zero."
                )

            elif depth <= 0 or table <= 0:

                st.error(
                    "Depth and Table must be greater than zero."
                )

            else:

                with st.spinner("Predicting diamond price..."):

                    # Create CustomData object
                    data = CustomData(
                        carat=carat,
                        depth=depth,
                        table=table,
                        x=x,
                        y=y,
                        z=z,
                        cut=cut,
                        color=color,
                        clarity=clarity
                    )

                    # Convert input into DataFrame
                    input_data = data.get_data_as_dataframe()

                    # Load and execute trained prediction pipeline
                    prediction_pipeline = PredictPipeline()

                    prediction = prediction_pipeline.predict(input_data)

                    predicted_price = float(prediction[0])

                # Validate model output
                if not pd.notna(predicted_price):
                    raise ValueError(
                        "Model returned an invalid prediction."
                    )

                if predicted_price < 0:
                    raise ValueError(
                        "Model returned a negative prediction."
                    )

                st.success("Diamond Price Predicted Successfully!")

                st.markdown(f"""
                    <div class="result-card">
                        <h3>💎 Estimated Diamond Price</h3>
                        <h2 style="font-size:36px;">
                            {predicted_price:,.2f}
                        </h2>
                        <p>
                            Generated by your trained Machine Learning model.
                        </p>
                    </div>
                """, unsafe_allow_html=True)

                with st.expander("View Submitted Diamond Specifications"):

                    st.dataframe(
                        input_data,
                        use_container_width=True
                    )

        except Exception as e:

            st.error("Unable to predict diamond price.")

            with st.expander("View technical error"):

                st.exception(e)


# ==================================================
# 7. AGENTIC AI ADVISOR PAGE
# ==================================================


elif page == "🤖 Agentic AI Advisor":

    st.title("💎 Diamond AI Advisor")

    st.write(
        "Ask questions about diamonds, prices, quality and recommendations."
    )

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Suggested questions
    st.subheader("Suggested Questions")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Recommend a diamond for ₹50,000"):
            st.session_state.pending_question = (
                "Recommend suitable diamond specifications "
                "for a budget of ₹50,000."
            )

    with col2:
        if st.button("Explain diamond cut and clarity"):
            st.session_state.pending_question = (
                "Explain diamond cut and clarity in simple language."
            )

    with col3:
        if st.button("Which diamond gives better value?"):
            st.session_state.pending_question = (
                "Explain how to compare two diamonds for better value."
            )

    st.divider()

    # Display previous messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Get user input
    user_input = st.chat_input("Ask Diamond AI anything...")

    # Handle suggested questions
    if "pending_question" in st.session_state:
        user_input = st.session_state.pop("pending_question")

    # Process user message
    if user_input:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):

            try:
                from src.agents.diamond_agent import ask_diamond_agent

                with st.spinner("💎 Diamond AI is thinking..."):

                    response = ask_diamond_agent(user_input)

                st.markdown(response)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as error:

                st.error(f"Agent Error: {error}")

    # Clear chat
    if st.button("🗑️ Clear Chat"):

        st.session_state.chat_history = []

        st.rerun()
