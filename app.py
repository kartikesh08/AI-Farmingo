import streamlit as st

from brain import generate_advice

# ---------------------------
# Page config
# ---------------------------
st.set_page_config(
    page_title="🌱 AI Farmingo",
    page_icon="🌱"
)

st.title("🌱 AI Farmingo")
st.subheader(
    "Your Smart Farming and Gardening Assistant 🚜🌾"
)

# ---------------------------
# Initialize chat history
# ---------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------
# Display previous messages
# ---------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ---------------------------
# User input
# ---------------------------
question = st.chat_input(
    "Ask anything about farming, weather, seeds..."
)

# ---------------------------
# Process question
# ---------------------------
if question:

    # Show user message
    with st.chat_message("user"):

        st.markdown(question)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner(
            "Analyzing weather and generating advice..."
        ):

            response = generate_advice(question)

        st.markdown(response)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )