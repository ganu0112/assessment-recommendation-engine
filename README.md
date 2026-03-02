Assessment Recommendation Engine

An AI-powered backend system that recommends suitable assessments based on a given Job Description (JD).
The system uses NLP, machine learning similarity scoring, and rule-based logic to provide reliable and explainable recommendations.

🧠 Problem Statement

Selecting the right assessments for a job role is often manual, time-consuming, and inconsistent.
Recruiters need a system that can automatically analyze job descriptions and recommend relevant assessments based on required skills and experience.

🚀 Solution Overview

This project provides a FastAPI-based Assessment Recommendation Engine that:

Accepts raw job descriptions as input

Extracts skills and experience using an LLM (OpenAI)

Uses rule-based fallbacks for reliability

Ranks assessments using TF-IDF similarity

Applies experience-based weighting

Logs every request and response to a database for traceability

✨ Key Features

📄 Job Description–based recommendations

🤖 AI-based skill extraction (OpenAI)

🧠 Rule-based experience inference (fallback)

📊 TF-IDF similarity scoring

🎯 Experience-level weighting

🗄️ SQLite database logging

⚡ FastAPI REST interface

🏗️ System Architecture (High Level)

Job Description
↓
Skill Extraction (LLM)
↓
Rule-based Fallback (Experience)
↓
TF-IDF Similarity Scoring
↓
Experience Weighting
↓
Final Recommendations
↓
Database Logging
↓
API Response

🛠️ Tech Stack
Component	Technology
Backend API	FastAPI
NLP / ML	scikit-learn (TF-IDF, cosine similarity)
AI / LLM	OpenAI API
Database	SQLite
ORM / DB Access	SQLAlchemy
Server	Uvicorn
Language	Python 3.12
📂 Project Structure

assessment-recommendation-engine/
├── api/
│ └── app.py
├── data/
│ └── shl_catalog.csv
├── db/
│ └── database.py
├── model/
│ └── recommender.py
├── utils/
│ ├── preprocess.py
│ └── skill_extractor.py
├── recommendations.db
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation & Setup
1️⃣ Clone Repository
git clone https://github.com/ganu0112/assessment-recommendation-engine.git
cd assessment-recommendation-engine
2️⃣ Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Set OpenAI API Key
setx OPENAI_API_KEY "your_api_key_here"
5️⃣ Run the Application
uvicorn api.app:app --reload
📌 API Usage
Endpoint

POST /recommend-from-jd

Request Body
{
  "job_description": "Backend engineer with Java, REST APIs and 2-4 years of experience"
}
Response Example
{
  "extracted_skills": ["Java", "REST APIs"],
  "experience": "2-4 years",
  "recommended_assessments": [
    "Verify G+",
    "Coding Simulation"
  ]
}
🗄️ Database Logging

Each API request is logged into SQLite (recommendations.db) with:

Job description

Extracted skills

Experience level

Final recommendations

Timestamp

This enables:

Auditability

Debugging

Future analytics

🧪 Reliability Design

If AI-based skill extraction fails, the system uses a rule-based fallback to infer experience

Ensures recommendations are always generated

Prevents API crashes and empty outputs

📈 Future Enhancements

Confidence score per recommendation

Skill-level weighting (core vs optional skills)

Admin dashboard for analytics

Frontend UI

Cloud deployment
