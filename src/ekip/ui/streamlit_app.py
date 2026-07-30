import requests
import streamlit as st
from ekip.memory.conversation_memory import (
    ConversationMemory,
)

API_URL = "http://127.0.0.1:8000/api/v1/query"


st.set_page_config(
    page_title="EKIP",
    page_icon="🤖",
    layout="centered",
)


st.title(
    "Enterprise Knowledge Intelligence Platform"
)

st.caption(
    "Ask questions about your enterprise documents."
)

# Initialize conversation memory

if "memory" not in st.session_state:

    st.session_state.memory = ConversationMemory()


# Clear Conversation Button

if st.sidebar.button(
    "Clear Conversation"
):

    st.session_state.memory.clear()

    st.rerun()



# Display previous messages

messages = (
    st.session_state.memory
    .get_messages()
)


for message in messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

# User input

question = st.chat_input(
    "Ask a question about your documents..."
)


if question:

    # Store user message

    # st.session_state.memory.add_user_message(question)

    # Display user message
    history = (st.session_state.memory.get_messages())
    st.write("DEBUG HISTORY:", history)

    with st.chat_message("user"):

        st.markdown(question)


    # Call FastAPI

    try:

        with st.spinner("Searching enterprise knowledge base..."):
            response = requests.post(
                API_URL,
                json={
                        "question": question,
                        "history": history,
                },
                timeout=120,
            )


        response.raise_for_status()
        data = response.json()
        answer = data["answer"]
        sources = data.get(
            "sources",
             [],
        )


    except requests.exceptions.RequestException:

        answer = (
            "Unable to connect to the "
            "EKIP backend API."
        )
        sources = []


    except Exception:

        answer = (
            "An unexpected error occurred "
            "while processing your question."
        )
        sources = []


    # Display AI response

    with st.chat_message("assistant"):

        st.markdown(answer)
        
        if sources:

            st.markdown(
                "### 📚 Sources"
            )

            for source in sources:

                file_name = source.get(
                    "file_name",
                    "Unknown",
                )

                page_number = source.get(
                    "page_number",
                    "Unknown",
                )

                st.markdown(
                    f"📄 **{file_name}**  \n"
                    f"📖 Page {page_number}"
                )
    
    ## Store user message
    
    st.session_state.memory.add_user_message(
        question
    )


    # Store AI response

    st.session_state.memory.add_assistant_message(
    answer
    )