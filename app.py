
import streamlit as st

from chatbot import get_response, update_history
from property_data import PROPERTIES, format_price


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="EstateBot | Dream Homes Realty",
    page_icon="🏡",
    layout="wide"
)


# -------------------------------
# CUSTOM CSS
# -------------------------------

st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #123c35, #26745e);
    padding: 35px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: #e2f5eb;
    font-size: 17px;
}

.property-title {
    font-size: 21px;
    font-weight: 700;
}

.small-text {
    color: #64748b;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: #f1f5f9;
    padding: 12px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# SESSION STATE
# -------------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "messages" not in st.session_state:
    st.session_state.messages = []


# -------------------------------
# SIDEBAR
# -------------------------------

with st.sidebar:

    st.title("🏡 EstateBot")

    st.caption("Dream Homes Realty")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Explore Properties",
            "AI Chat Assistant",
            "About"
        ]
    )

    st.divider()

    st.caption("Chennai Property Assistant")
    st.caption("Powered by Python + LangChain + Groq")


# -------------------------------
# PROPERTY LISTINGS
# -------------------------------

if page == "Explore Properties":

    st.markdown("""
    <div class="hero">
        <h1>Find Your Dream Home 🏡</h1>
        <p>
        Explore residential properties across Chennai
        and discover a home that matches your needs.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Summary metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Properties Listed", len(PROPERTIES))

    with col2:
        st.metric(
            "Locations",
            len(set(p["location"] for p in PROPERTIES))
        )

    with col3:
        st.metric(
            "Starting Price",
            format_price(
                min(p["price"] for p in PROPERTIES)
            )
        )

    st.divider()

    st.subheader("Explore Properties")

    # Filters
    f1, f2, f3 = st.columns(3)

    locations = ["All"] + sorted(
        set(p["location"] for p in PROPERTIES)
    )

    with f1:
        selected_location = st.selectbox(
            "Preferred Location",
            locations
        )

    with f2:
        selected_bhk = st.selectbox(
            "Bedrooms",
            ["All", "2", "3"]
        )

    with f3:
        max_budget = st.slider(
            "Maximum Budget (₹ Lakhs)",
            min_value=50,
            max_value=150,
            value=150,
            step=5
        )

    # Filter properties
    filtered_properties = []

    for p in PROPERTIES:

        if selected_location != "All":
            if p["location"] != selected_location:
                continue

        if selected_bhk != "All":
            if p["bhk"] != int(selected_bhk):
                continue

        if p["price"] > max_budget * 100000:
            continue

        filtered_properties.append(p)

    st.write(
        f"Showing {len(filtered_properties)} properties"
    )

    # Property cards
    for i in range(0, len(filtered_properties), 2):

        cols = st.columns(2)

        for j, col in enumerate(cols):

            index = i + j

            if index >= len(filtered_properties):
                break

            p = filtered_properties[index]

            with col:

                with st.container(border=True):

                    st.markdown(
                        f"### 🏢 {p['name']}"
                    )

                    st.caption(
                        f"📍 {p['location']}, Chennai"
                    )

                    st.markdown(
                        f"## {format_price(p['price'])}"
                    )

                    c1, c2 = st.columns(2)

                    c1.metric("Bedrooms", f"{p['bhk']} BHK")

                    c2.metric("Area", f"{p['area']} sq.ft")

                    st.write("**Amenities**")

                    st.write(
                        " · ".join(p["amenities"])
                    )

                    st.write(p["description"])

                    st.caption(
                        "Demo listing — availability and "
                        "details require verification."
                    )


# -------------------------------
# AI CHAT ASSISTANT
# -------------------------------

elif page == "AI Chat Assistant":

    st.title("💬 Chat with EstateBot")

    st.caption(
        "Ask me about properties, prices, locations and amenities."
    )

    if st.button("🗑️ Clear Conversation"):

        st.session_state.chat_history = []
        st.session_state.messages = []

        st.rerun()

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    user_input = st.chat_input(
        "Ask something about Chennai properties..."
    )

    if user_input:

        with st.chat_message("user"):
            st.markdown(user_input)

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        try:

            with st.chat_message("assistant"):

                with st.spinner("EstateBot is thinking..."):

                    response = get_response(
                        user_input,
                        st.session_state.chat_history
                    )

                st.markdown(response)

            update_history(
                user_input,
                response,
                st.session_state.chat_history
            )

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:

            st.error("Unable to generate response.")

            st.caption(str(e))


# -------------------------------
# ABOUT PAGE
# -------------------------------

elif page == "About":

    st.title("About EstateBot")

    st.markdown("""
    EstateBot is an AI-powered real estate assistant
    built to help users explore residential properties
    in Chennai.

    ### Technology

    - Python
    - LangChain
    - Groq API
    - Llama-compatible / GPT-OSS model access
    - Streamlit

    ### Features

    - AI-powered property assistance
    - Property search and filtering
    - Conversational memory
    - Budget-based property exploration

    ### Disclaimer

    All properties displayed in this portfolio
    demonstration are fictional sample listings.
    They are not verified real-world properties.
    """)

    st.info(
        "EstateBot AI — A GenAI portfolio project."
    )
