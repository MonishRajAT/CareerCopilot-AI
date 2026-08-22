# 🚀 CareerCopilot AI

### AI-Powered Career Intelligence Platform

CareerCopilot AI is an end-to-end AI career assistant that analyzes resumes against job descriptions using Retrieval-Augmented Generation (RAG), Vector Search, OCR, and Large Language Models.

The platform helps candidates understand their job readiness, identify missing skills, prepare for interviews, and generate personalized learning roadmaps to improve employability.

---

## 🌟 Key Features

### 📄 Resume Intelligence

* Extract candidate skills, technologies, and qualifications
* Analyze project experience and technical background
* Generate structured candidate profile insights

### 🎯 Candidate Match Evaluation

* Compare resume against target Job Description
* Generate AI-powered compatibility score
* Highlight strengths and weaknesses
* Provide hiring suitability analysis

### 🔍 Skill Gap Analysis

* Identify missing technical skills
* Detect knowledge gaps
* Recommend improvement areas
* Generate actionable career guidance

### 💼 Interview Preparation

Generate personalized interview questions:

* Technical Questions
* Scenario-Based Questions
* HR Questions
* Role-Specific Questions

### 🛣️ Learning Roadmap Generator

Create customized upskilling plans:

* Weekly learning roadmap
* Skill-focused milestones
* Technology learning sequence
* Career growth recommendations

### 📑 OCR-Powered Document Processing

Supports:

* Text PDFs
* Scanned Resumes
* Image-Based Job Descriptions
* Brochure Style Documents

---

# 🏗️ System Architecture

Resume PDF + Job Description PDF

↓

Document Extraction

(PyPDF + OCR Fallback)

↓

Text Chunking

↓

BGE Embeddings

↓

FAISS Vector Database

↓

Semantic Retrieval

↓

Groq LLM

↓

Career Intelligence Engine

↓

Streamlit Dashboard

↓

Candidate Insights & Recommendations

---

# 🧠 AI Components

### Retrieval-Augmented Generation (RAG)

Uses semantic retrieval to fetch the most relevant resume and job description context before generating insights.

### Vector Search

* BAAI BGE Embeddings
* FAISS Vector Store
* Similarity-Based Retrieval

### Large Language Model

* Groq LLM
* Context-Aware Analysis
* Structured Output Generation

### OCR Pipeline

* Tesseract OCR
* PyMuPDF
* Automatic fallback for scanned PDFs

---

# 🛠️ Tech Stack

## AI / Machine Learning

* Retrieval-Augmented Generation (RAG)
* BAAI BGE Embeddings
* FAISS
* Groq LLM

## Document Processing

* PyPDF
* PyMuPDF
* Tesseract OCR

## Frontend

* Streamlit
* Custom CSS
* Interactive Dashboard UI

## Backend

* Python

## Core Libraries

* LangChain
* Sentence Transformers
* FAISS
* Streamlit
* PyMuPDF
* Tesseract OCR

---

# 📂 Project Structure

```text
CareerCopilot-AI/

├── app.py
│
├── ui/
│   ├── styles.py
│   ├── cards.py
│   ├── charts.py
│   ├── sections.py
│   └── components.py
│
├── src/
│   ├── core/
│   ├── analysis/
│   ├── generation/
│   └── services/
│
├── data/
│   ├── resumes/
│   └── jobs/
│
├── temp/
│
├── requirements.txt
├── pyproject.toml
├── README.md
└── uv.lock
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/your-username/CareerCopilot-AI.git

cd CareerCopilot-AI
```

## Create Virtual Environment

```bash
uv venv
```

## Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
uv sync
```

## Run Application

```bash
streamlit run app.py
```

---

# 🎯 Platform Workflow

1. Upload Resume PDF
2. Upload Job Description PDF
3. Run AI Analysis
4. Review Match Evaluation
5. Explore Skill Gap Report
6. Practice Interview Questions
7. Follow Learning Roadmap

---

# 📊 Output Modules

### Resume Analyzer

* Candidate Skills
* Required Skills
* Match Evaluation
* AI Recommendations

### Skill Gap Analysis

* Matching Skills
* Missing Skills
* Improvement Areas

### Interview Preparation

* Technical Questions
* Scenario Questions
* HR Questions

### Learning Roadmap

* Personalized Learning Plan
* Career Growth Path
* Weekly Milestones

---

# 🔮 Future Enhancements

* PDF Report Export
* Resume Builder
* Multi-JD Comparison
* ATS Compatibility Analysis
* Job Recommendation Engine
* User Authentication
* Cloud Database Integration
* Career Progress Tracking

---

# 🏆 Project Highlights

* Built a complete AI Career Intelligence Platform
* Implemented Retrieval-Augmented Generation (RAG)
* Developed semantic search using FAISS
* Integrated Groq LLM for career analysis
* Added OCR support for scanned documents
* Designed a professional Streamlit dashboard
* Generated interview questions and learning roadmaps dynamically
* Created an end-to-end AI-powered career assistant

# Working on FastAPI migration.

---

# 👨‍💻 Author

**Monish Raj A T**

B.Tech Artificial Intelligence & Machine Learning

University Visvesvaraya College of Engineering (UVCE)

Passionate about AI, Machine Learning, RAG Systems, LLM Applications, and Intelligent Career Platforms.
