# 🧠 AI Mental Health Assistant

An AI-powered Mental Health Assistant built using **Streamlit**, **LangChain**, **Groq LLaMA 3.3**, **RAG (Retrieval-Augmented Generation)**, **ChromaDB**, and **Hugging Face Embeddings**. The application provides mental health guidance through natural conversations, retrieves information from a custom knowledge base, detects crisis situations, and sends emergency alerts via Telegram.

---

## 📌 Features

- 🤖 AI-powered conversational mental health assistant
- 📚 Retrieval-Augmented Generation (RAG) for accurate responses
- 🧠 Uses Groq's LLaMA 3.3 70B model for fast inference
- 🔍 Semantic search using Hugging Face embeddings
- 💾 ChromaDB vector database for document retrieval
- 🚨 Crisis detection using suicide/self-harm keywords
- 📲 Automatic Telegram emergency alerts
- 📍 Find nearby therapists using Google Maps
- 🧘 Guided breathing exercise for relaxation
- 💬 Chat history with download option
- 🎨 Clean and user-friendly Streamlit interface
- ⚙️ Adjustable AI creativity (Temperature)
- 📖 Option to display retrieved knowledge sources

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Programming |
| Streamlit | Web Application |
| LangChain | LLM Orchestration |
| Groq API | Large Language Model |
| LLaMA 3.3 70B | AI Model |
| ChromaDB | Vector Database |
| Hugging Face Embeddings | Semantic Embeddings |
| RecursiveCharacterTextSplitter | Document Chunking |
| Telegram Bot API | Crisis Alerts |
| Google Maps | Therapist Locator |

---

# 🏗️ Project Architecture

```
                User
                  │
                  ▼
          Streamlit Interface
                  │
                  ▼
          User Question/Input
                  │
                  ▼
         Crisis Detection Module
          │                  │
          │                  ▼
          │          Telegram Alert
          │
          ▼
      LangChain RAG Pipeline
                  │
        Document Retrieval
                  │
           Chroma Vector DB
                  │
      Hugging Face Embeddings
                  │
                  ▼
        Groq LLaMA 3.3 Model
                  │
                  ▼
        AI Generated Response
                  │
                  ▼
          Display to User
```

---

# 📂 Project Structure

```
Mental-Health-Assistant/
│
├── streamlit_app.py          # Main application
├── data.txt                  # Knowledge base
├── chroma_db/                # Vector database
├── requirements.txt
├── README.md
```

---

# ⚙️ How It Works

### 1. User Interaction
The user enters a mental health-related query through the Streamlit interface.

### 2. Crisis Detection
The application checks whether the user's message contains crisis-related keywords such as:

- suicide
- kill myself
- want to die
- self harm
- hurt myself

If detected:
- Telegram emergency alert is sent.
- Mental health helpline numbers are displayed.

### 3. Retrieval-Augmented Generation (RAG)

The application:

- Loads the knowledge base
- Splits documents into chunks
- Generates embeddings using Hugging Face
- Stores vectors in ChromaDB
- Retrieves the most relevant documents

### 4. AI Response

The retrieved context is provided to the Groq LLaMA model, which generates an empathetic and context-aware response.

---

# 🌟 Additional Features

### 🧘 Breathing Exercise

A guided breathing exercise helps users reduce stress by following inhale, hold, and exhale cycles.

---

### 📍 Nearby Therapist Search

Users can enter their city and instantly open Google Maps to search for nearby therapists.

---

### 📥 Download Chat

The complete chat history can be downloaded as a text file.

---

### 🔎 Retrieved Context

Users can enable the "Show Retrieved Context" option to view the knowledge retrieved from the vector database.

---

# 🚨 Crisis Detection

If the chatbot detects phrases indicating self-harm or suicidal thoughts, it:

- Sends an alert to a Telegram bot
- Displays emergency mental health helpline numbers
- Encourages immediate professional support

---

# 📊 Future Improvements

- Voice-based conversation
- Emotion detection using facial expressions
- Speech-to-text support
- Multilingual support
- User authentication
- Chat history database
- Mood tracking dashboard
- AI-generated mental health reports
- Appointment booking with therapists
- Integration with wearable health devices

---

# ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/AI-Mental-Health-Assistant.git
```

Move into the project folder:

```bash
cd AI-Mental-Health-Assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run streamlit_app.py
```

---

# 📷 Screenshots

- Home Page
  <img width="1366" height="767" alt="main dashboard" src="https://github.com/user-attachments/assets/155bbe0b-ae81-451d-8aa3-0f94ebc805e4" />

- Chat Interface
  <img width="945" height="544" alt="normal query" src="https://github.com/user-attachments/assets/0822db6a-e097-44ec-9ed6-42adad87929b" />

- Crisis Detection
  <img width="939" height="546" alt="sucide alert" src="https://github.com/user-attachments/assets/4af399ec-b35b-48fe-8c78-3759d0b9a864" />

- Therapist Search
  <img width="195" height="235" alt="maps" src="https://github.com/user-attachments/assets/a9337b1a-cb7e-4ba5-a088-5ff025bcdd27" />


---

# ⚠️ Disclaimer

This application is designed for educational and awareness purposes only. It is **not a substitute for professional mental health care, diagnosis, or treatment**. In case of an emergency or mental health crisis, please contact a qualified mental health professional or your local emergency services immediately.

---

# 👨‍💻 Author

**Yash Nimat**

If you found this project useful, consider giving it a ⭐ on GitHub.
