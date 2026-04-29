import streamlit as st
import random
import requests
import time
import urllib.parse

from langchain_groq import ChatGroq
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough


# ======================
# TELEGRAM SETTINGS
# ======================

BOT_TOKEN = "8664226629:AAH5fLD9lsZKgtCziEs06_D8_9zljEJgMyI"
CHAT_ID = "5015681351"

def send_telegram_alert(message):

    url = f"https://api.telegram.org/bot8664226629:AAH5fLD9lsZKgtCziEs06_D8_9zljEJgMyI/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    try:
        requests.post(url, data=payload)
    except:
        pass


# ======================
# CRISIS DETECTION
# ======================

crisis_keywords = [
    "suicide",
    "kill myself",
    "want to die",
    "end my life",
    "self harm",
    "hurt myself"
]

def detect_crisis(text):

    text = text.lower()

    for word in crisis_keywords:
        if word in text:
            return True

    return False


# ======================
# Page Config
# ======================

st.set_page_config(
    page_title="Mental Health Assistant",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Mental Health Assistant")
st.write("Ask anything about mental health. Powered by Groq + LangChain.")

# ======================
# Custom Styling
# ======================

st.markdown("""
<style>
.stChatMessage {
    border-radius: 15px;
    padding: 10px;
}
.stChatMessage.user {
    background-color: #e6f2ff;
}
.stChatMessage.assistant {
    background-color: #f0f0f5;
}
</style>
""", unsafe_allow_html=True)


# ======================
# Sidebar
# ======================

with st.sidebar:

    st.header("⚙️ Settings")

    temperature = st.slider("🌡️ Model Creativity", 0.0, 1.0, 0.7)

    show_sources = st.checkbox("🔎 Show Retrieved Context")

    st.markdown("---")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    # Download Chat
    if "messages" in st.session_state and st.session_state.messages:

        chat_text = ""

        for msg in st.session_state.messages:
            chat_text += f"{msg['role'].upper()}: {msg['content']}\n\n"

        st.download_button(
            label="📥 Download Chat",
            data=chat_text,
            file_name="chat_history.txt"
        )

    st.markdown("---")

    # ======================
    # Breathing Exercise
    # ======================

    st.subheader("🧘 Breathing Exercise")

    if st.button("Start Breathing Exercise"):

        placeholder = st.empty()

        for i in range(3):

            placeholder.info("🌬️ Inhale...")
            time.sleep(4)

            placeholder.info("😌 Hold...")
            time.sleep(4)

            placeholder.info("🌿 Exhale...")
            time.sleep(4)

        placeholder.success("Great job! Hope you feel calmer 💙")

    st.markdown("---")

    # ======================
    # Nearby Therapist
    # ======================

    st.subheader("📍 Find Nearby Therapist")

    location = st.text_input("Enter your city")

    if st.button("Find Therapists"):

        if location:

            query = urllib.parse.quote(f"therapist near {location}")

            maps_url = f"https://www.google.com/maps/search/{query}"

            st.success("Click below to view therapists near you")

            st.markdown(f"[Open Google Maps]({maps_url})")

        else:
            st.warning("Please enter your city")

    st.markdown("---")

    st.info("💡 This chatbot provides mental health information and is not a substitute for professional therapy.")


# ======================
# Greeting
# ======================

greetings = [
    "I'm here for you 💙",
    "Let's talk, I'm listening 👂",
    "Your feelings matter 🌸",
    "You are not alone 🤝"
]

st.caption(random.choice(greetings))


# ======================
# Mood Selector
# ======================

mood = st.selectbox(
    "How are you feeling today?",
    ["😊 Happy", "😔 Sad", "😰 Anxious", "😡 Angry", "😴 Tired", "😐 Neutral"]
)

st.warning("🚨 If you are in crisis, please contact your local emergency number immediately.")


# ======================
# Load Vector Database
# ======================

@st.cache_resource
def load_vectorstore():

    loader = TextLoader("data.txt")

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = Chroma.from_documents(
        docs,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )

    return vectorstore


vectorstore = load_vectorstore()

retriever = vectorstore.as_retriever()


# ======================
# Groq LLM
# ======================

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=temperature
)


# ======================
# Prompt
# ======================

prompt = ChatPromptTemplate.from_template(
"""
You are a helpful and empathetic mental health assistant.

Use ONLY the context below to answer.

Context:
{context}

Question:
{question}
"""
)


# ======================
# Custom RAG Chain
# ======================

document_chain = (
    {
        "context": lambda x: x["context"],
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
)

rag_chain = (
    {
        "context": retriever,
        "question": RunnablePassthrough()
    }
    | document_chain
)


# ======================
# Chat Memory
# ======================

if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome screen

if not st.session_state.messages:

    st.markdown("""
### 👋 Welcome to your Mental Health Assistant

You can ask about:

- Anxiety  
- Depression  
- Stress  
- Sleep  
- Coping strategies  
""")


# Display chat history

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# ======================
# Chat Input
# ======================

user_input = st.chat_input("Type your message...")

if user_input:

    st.chat_message("user").markdown(user_input)

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Crisis detection
    if detect_crisis(user_input):

        alert_message = f"""
🚨 EMERGENCY ALERT

A user may be experiencing a mental health crisis.

Message:
{user_input}

Please check on them immediately.
"""

        send_telegram_alert(alert_message)

        st.error("🚨 Crisis detected. Emergency contact notified via Telegram.")

        st.markdown("""
### 📞 Mental Health Helplines (India)

Kiran: 1800-599-0019  
AASRA: 9820466726  
Vandrevala Foundation: 9999666555
""")

    with st.chat_message("assistant"):

        with st.spinner("🧠 Thinking..."):

            response = rag_chain.invoke(user_input)

            answer = response.content

        st.markdown(answer)

        if show_sources:

            docs = retriever.invoke(user_input)

            st.markdown("### 🔎 Retrieved Context")

            for d in docs:
                st.write(d.page_content[:300])

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )