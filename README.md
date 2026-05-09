# 🧠 Agentic Career Assistant (RAG + Tool-Calling AI)

An intelligent **AI-powered career assistant** that can:

- Understand user queries
- Perform actions (tools)
- Answer questions using your resume (RAG)
- Handle multi-step reasoning

Built using **LLM + RAG + Tool Routing + Gradio UI**

---

## 🚀 Features

### 🤖 Agentic Behavior

- Uses LLM to decide **what action to take**
- Supports:
  - Tool calling (math, user data)
  - Resume search (RAG)
  - Multi-step planning

---

### 📄 Resume Q&A (RAG)

- Upload your resume (PDF)
- Ask natural questions like:
  - _"What projects did I build?"_
  - _"Which companies have I worked for?"_

- Uses:
  - Chunking + Embeddings
  - ChromaDB vector search
  - Context-aware LLM answers

---

### 🛠️ Tool System

Supported tools:

- `add_numbers`
- `get_user_data`
- `save_user_data`
- `search_resume`

---

### 🔄 Multi-Step Planning

Handles complex queries like:

```bash
add 5 and 7 and tell my email
```

→ Executes:

1. Math tool
2. User data tool
3. Combines response

---

### 🧠 Memory (SQLite)

- Stores user info (name, email)
- Used across conversations

---

## 🏗️ Architecture

```
User Input
   ↓
LLM (Decision Layer)
   ↓
Tool Router
   ↓
Tool Execution
   ↓
(Optional) RAG Pipeline
   ↓
LLM (Final Answer)
   ↓
Response
```

---

## 📂 Project Structure

```
Agentic-Career-Assistant/
│
├── agent/
│   ├── chat.py              # Core agent logic
│   ├── prompt.py            # System prompt
│   └── router.py            # Tool routing
│
├── tools/
│   ├── search_resume_tool.py
│   ├── add_numbers.py
│   ├── user_data.py
│
├── rag/
│   ├── ingest.py            # PDF ingestion
│   ├── embed.py             # Embeddings
│   └── db.py                # ChromaDB
│
├── memory/
│   └── db.py                # SQLite memory
│
├── UI/
│   └── upload_resume.py     # Gradio UI
│
├── app.py                   # CLI runner
└── requirements.txt
```

---

## ⚙️ Tech Stack

- **LLM**: Ollama (LLaMA 3)
- **Vector DB**: ChromaDB
- **Embeddings**: Local embedding model
- **Backend**: Python
- **UI**: Gradio
- **Memory**: SQLite

---

## 🧪 How to Run

### 1. Clone repo

```bash
git clone https://github.com/your-username/agentic-career-assistant.git
cd agentic-career-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start Ollama

```bash
ollama run llama3
```

### 4. Run app

```bash
python upload_resume.py
```

---

## 📤 Upload Resume

- Upload your PDF resume via UI
- It will:
  - Chunk text
  - Generate embeddings
  - Store in vector DB

---

## 💬 Example Queries

```text
What projects did I build?
Which companies have I worked for?
What are my skills?
Add 10 and 20
Save my email as test@gmail.com
```

---

## 🎯 Demo

👉 Add your demo link here (after deployment)

Example:

- Live URL: https://your-app-link.com

---

## 📸 Screenshots

### 🖥️ Upload Resume UI

(Add screenshot here)

### 💬 Chat Interface

(Add screenshot here)

### 📊 RAG Response Example

(Add screenshot here)

---

## ⚡ Key Learnings

- Built a **tool-using AI agent**
- Implemented **RAG from scratch**
- Solved:
  - Retrieval issues
  - Chunk ranking problems
  - Hallucination control

- Designed **multi-step reasoning system**

---

## 🚧 Future Improvements

- Add caching (for speed)
- Streaming responses
- Better UI/UX
- Authentication system
- Multi-user support

---

## 🤝 Contributing

Pull requests are welcome!

---

## ⭐ Show your support

If you like this project, give it a ⭐ on GitHub!

---

## 📬 Contact

Akshay Kumar
LinkedIn: https://linkedin.com/in/your-profile
GitHub: https://github.com/your-username
