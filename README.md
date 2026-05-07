SJBIT Q&A AI Assistant API

An AI-powered Question & Answer API built using FastAPI, SQLite, and Groq AI.

The system answers ONLY SJBIT-related questions.

It first checks answers from a local database.
If the answer is not available, it fetches the response using Groq AI.

---

Features

FastAPI backend  
SQLite database integration  
Groq AI integration  
Domain-restricted AI assistant  
Database-first retrieval  
AI fallback support  
Swagger API documentation  
Secure API key using .env  
Cultural events information support  
MCA department information support  

---

Project Flow

1. User sends a question
2. API checks local database
3. If answer exists → return database answer
4. If answer not found:
   - send request to Groq AI
   - get response
   - return AI answer
5. Non-SJBIT questions are restricted

---

Technologies Used

- Python
- FastAPI
- SQLite
- Groq API
- Pydantic
- dotenv

---

Project Structure

```text
sjbit-ai-api/
│
├── main.py
├── sjbit.db
├── .env
└── README.md
````

---

Installation

Create Project Folder

cd sjbit-ai-api

---

Install Dependencies
---

Setup Environment Variable

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

---

Get Groq API Key

1. Visit:
   [https://console.groq.com/](https://console.groq.com/)

2. Sign in

3. Create API Key

4. Copy the key into `.env`

---

Run the Server

```bash
uvicorn main:app --reload
```

Server runs at:

```text
http://127.0.0.1:8000
```

---

Swagger API Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

Swagger UI allows testing APIs directly from browser.

---

API Endpoint

## POST /ask

### Request Body

```json
{
  "question": "What is SJBIT?"
}
```

---

### Sample Response (Database)

```json
{
  "question": "What is SJBIT?",
  "answer": "SJBIT is an engineering college in Bangalore.",
  "source": "database"
}
```

---

### Sample Response (Groq AI)

```json
{
  "question": "Who is the principal of SJBIT?",
  "answer": "The principal of SJBIT is ...",
  "source": "groq_ai"
}
```

---

### Sample Response (Restricted)

```json
{
  "answer": "I can only answer SJBIT-related questions."
}
```

---

# Cultural Events Information

The database contains details about SJBIT cultural activities such as:

* VARCHASVA fest
* Nada Laya Sangama
* BGS UTSAV
* Ethnic Day
* Department fests
* Intercollegiate competitions

Example Questions:

```text
What is VARCHASVA fest in SJBIT?
What is BGS UTSAV?
What is Ethnic Day at SJBIT?
```

---

# MCA Department Information

The system also stores MCA department details including:

* HOD information
* Faculty details
* Qualifications
* Experience
* Non-teaching staff

Example Questions:

```text
Who is the Head of MCA department in SJBIT?
List of MCA department faculty in SJBIT?
What is the experience of MCA faculty in SJBIT?
```

---

# Prompt Engineering

The AI is controlled using a system prompt:

```text
ONLY answer questions related to SJBIT.
If unrelated, reply:
'I can only answer SJBIT-related questions.'
```

This ensures the AI behaves like a domain-specific assistant instead of a general chatbot.

---

# Database Usage

SQLite database stores:

* Questions
* Answers
* SJBIT-related information

Examples:

* Courses
* MCA department
* Faculty
* Cultural events
* Contact information
* Campus activities

---

# System Architecture

```text
User
  ↓
FastAPI Endpoint
  ↓
Database Search
  ↓
Found? ── Yes → Return Answer
  ↓ No
Groq AI API
  ↓
Return AI Response
```

---

# Real-World Use Cases

* College helpdesk chatbot
* Student support assistant
* FAQ automation system
* Department information assistant
* Admission query assistant
* Cultural event information system

---

# Security

* API keys stored securely using `.env`
* Sensitive credentials not hardcoded

---

