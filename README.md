# 🧠 AI Question-Answer Helper

This project is a simple AI-powered Question-Answer helper built using **FastAPI** and a basic **HTML/CSS/JavaScript** frontend.  
The system can answer both conversational and factual questions using a custom dictionary-based tool and stores the last 10 user queries as memory.

---

## 🚀 Features
- Chat interface for asking questions
- Detects factual queries (example: capital of India → New Delhi)
- Normal conversational responses for general messages
- Memory sidebar showing the last 10 queries
- FastAPI backend with REST endpoint `/chat`

---

## 🧩 Tech Stack
- Python, FastAPI, Uvicorn
- HTML, CSS, JavaScript
- Git & GitHub

---

## 📁 Project Structure


AI_QA_Helper/
│
├── main.py
├── agent.py
├── tools.py
├── memory.py
├── requirements.txt
│
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js




---

## ▶️ How to Run
```bash
uvicorn main:app --reload
Then open:

http://127.0.0.1:8000

🧪 Sample API Test

curl -X POST http://127.0.0.1:8000/chat \
-H "Content-Type: application/json" \
-d '{"message": "capital of India"}'


# Author
Dolla Chaitra