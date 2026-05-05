from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os
import sqlite3

load_dotenv()

app = FastAPI(title="SJBIT Q&A API")

# ── GROQ CLIENT ────────────────────────────────────────────────
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# ── DATABASE SETUP ─────────────────────────────────────────────
def init_db():
    conn = sqlite3.connect("sjbit.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS qa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL
        )
    """)

    sjbit_data = [
    ("What is SJBIT?",
     "SJBIT (SJB Institute of Technology) is an engineering college in Bangalore, Karnataka, India. Affiliated to VTU, established in 2008 by SJB Trust."),

    ("Where is SJBIT located?",
     "SJBIT is located at BGS Health and Education City, Uttarahalli-Kengeri Road, Bangalore - 560060."),

    ("What courses does SJBIT offer?",
     "SJBIT offers B.E. in CSE, ECE, EEE, ME, CE, ISE, AI&ML. Also offers MCA, MBA, and M.Tech."),

    ("What is the contact information for SJBIT?",
     "Phone: 080-28437973, Email: info@sjbit.edu.in, Website: www.sjbit.edu.in"),

    # Cultural Activities
    ("What is VARCHASVA fest in SJBIT?",
     "VARCHASVA is the intercollegiate techno-cultural fest of SJBIT. It is a two-day annual event featuring technical and cultural activities, attracting students from around 60 engineering colleges. It includes competitions, celebrity shows, and DJ nights."),

    ("What is Nada Laya Sangama?",
     "Nada Laya Sangama is a grand musical concert organized at SJBIT with an audience of over 1000 people. It features classical music performances, including by Sri Sri Sri Dr. Nirmalanandanatha Mahaswamiji, along with music competitions and prizes."),

    ("What is BGS UTSAV?",
     "BGS UTSAV is an annual cultural fest organized by BGS institutions. It brings together students from all BGS schools and colleges to participate in dance and cultural competitions, and the institution with the highest points wins the overall trophy."),

    ("What is Ethnic Day at SJBIT?",
     "Ethnic Day is a cultural celebration at SJBIT that promotes traditional values and heritage. Students participate in vibrant activities wearing traditional attire to revive respect for culture."),

    ("What other cultural activities are conducted in SJBIT?",
     "SJBIT also conducts department fests, intercollegiate cultural competitions, and hostel fests. Students are encouraged to participate in external college and university events."),

    # MCA Department - Faculty
    ("Who is the Head of MCA department in SJBIT?",
     "Dr. Nagamani S is the Associate Professor and Head of the MCA Department with over 21 years of experience."),

    ("List of MCA department faculty in SJBIT?",
     "The MCA faculty includes Dr. Nagamani S, Mr. Siva Rama Krishna, Ms. Shwetha M, Mrs. Chaithra R.S, Mrs. Swetha Shri K, Mrs. Pavithra T.S, and Ms. Nandini B."),

    ("What are the qualifications of MCA faculty in SJBIT?",
     "MCA faculty members hold qualifications such as B.Sc, BCA, MCA, M.Sc in Computer Science, and some are pursuing or completed Ph.D."),

    ("What is the experience of MCA faculty in SJBIT?",
     "The MCA faculty have experience ranging from less than 1 year to over 21 years in teaching and academics."),

    ("Who are the non-teaching staff in MCA department SJBIT?",
     "The non-teaching staff includes Ms. Bhoomika Y (Computer Programmer), Mrs. Sowbhagya N (Office Assistant), and Mrs. Savithri (Helper).")
]

    cursor.execute("SELECT COUNT(*) FROM qa")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO qa (question, answer) VALUES (?, ?)",
            sjbit_data
        )
        print(f"✅ Loaded {len(sjbit_data)} SJBIT records into database")

    conn.commit()
    conn.close()


# ── SEARCH DATABASE ────────────────────────────────────────────
def search_db(question: str):
    conn = sqlite3.connect("sjbit.db")
    cursor = conn.cursor()

    # Match full question directly
    cursor.execute("""
        SELECT answer FROM qa
        WHERE LOWER(question) LIKE LOWER(?)
        LIMIT 1
    """, (f"%{question.lower()}%",))
    
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None


# ── ASK GROQ AI ────────────────────────────────────────────────
def ask_groq(question: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """You are an expert assistant for SJBIT 
(SJB Institute of Technology), Bangalore, India.
ONLY answer questions related to SJBIT.
If the question is NOT about SJBIT, say:
'I can only answer SJBIT-related questions.'
Be factual, helpful, and concise."""
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.4,
        max_tokens=600
    )
    return response.choices[0].message.content


# ── REQUEST BODY ───────────────────────────────────────────────
class Question(BaseModel):
    question: str


# ── MAIN ENDPOINT ──────────────────────────────────────────────
@app.post("/ask")
def ask_sjbit(q: Question):
    if not q.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    try:
        # STEP 1 — check database first
        db_answer = search_db(q.question)
        if db_answer:
            return {
                "question": q.question,
                "answer": db_answer,
                "source": "database"
            }

        # STEP 2 — not in DB, ask Groq AI
        ai_answer = ask_groq(q.question)
        return {
            "question": q.question,
            "answer": ai_answer,
            "source": "groq_ai"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ── HEALTH CHECK ───────────────────────────────────────────────
@app.get("/")
def root():
    return {"status": "SJBIT Q&A API is running"}


# ── INIT DB ON STARTUP ─────────────────────────────────────────
init_db()




















