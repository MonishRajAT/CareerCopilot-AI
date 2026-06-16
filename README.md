# 🚀 CareerCopilot AI

An AI-powered Resume Intelligence Platform that uses Retrieval-Augmented Generation (RAG), Vector Search, OCR, and Large Language Models to analyze resumes against job descriptions and generate actionable career insights.

---

## 📌 Overview

CareerCopilot AI helps candidates evaluate how well their resumes align with a target job description.

The system performs:

* Resume Analysis
* Job Description Analysis
* Candidate-Job Match Evaluation
* Skill Gap Identification
* Interview Question Generation
* Personalized Learning Roadmap Creation

The platform supports both:

* Text-based PDFs
* Scanned/Image-based PDFs (OCR Enabled)

---

## ✨ Features

### 📄 Resume Analysis

* Extract candidate skills
* Generate candidate summaries
* Identify project experience

### 🎯 Skill Gap Analysis

* Compare resume skills against JD requirements
* Identify missing skills
* Generate improvement recommendations

### 💼 Interview Preparation

* Technical Questions
* Scenario-Based Questions
* HR Questions

### 🛣️ Learning Roadmap

* Personalized upskilling roadmap
* AI-generated learning plan
* Targeted career improvement guidance

### 🔍 OCR Support

Supports:

* Scanned resumes
* Image-based job descriptions
* Brochure-style PDFs
* Traditional text PDFs

---

## 🏗️ Architecture

Resume / JD PDF

↓

PDF Extraction (PyPDF)

↓

OCR Fallback (Tesseract)

↓

Chunking

↓

BGE Embeddings

↓

FAISS Vector Store

↓

RAG Retrieval

↓

Groq LLM

↓

Career Intelligence Engine

↓

Streamlit Dashboard

---

## 🛠️ Tech Stack

### AI / ML

* Retrieval-Augmented Generation (RAG)
* BAAI BGE Embeddings
* FAISS
* Groq LLM

### Document Processing

* PyPDF
* PyMuPDF
* Tesseract OCR

### Frontend

* Streamlit

### Backend

* Python

---

## 📂 Project Structure

resume-rag-assistant/

├── app.py

├── data/

├── src/

│ ├── analysis/

│ ├── core/

│ ├── generation/

│ └── services/

├── temp/

├── README.md

├── pyproject.toml

└── uv.lock

---

## 🚀 Installation

### Clone Repository

```bash
git clone <repository-url>
cd CareerCopilot-AI
```

### Create Environment

```bash
uv venv
```

### Activate Environment

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
uv sync
```

### Run Application

```bash
streamlit run app.py
```

---

## 🎯 Key Highlights

- Built an end-to-end RAG application from scratch.
- Implemented semantic retrieval using FAISS vector search.
- Integrated Groq LLM for intelligent candidate-job analysis.
- Added OCR support for scanned and image-based PDFs.
- Developed a complete Streamlit-based AI dashboard.
- Generated interview questions and personalized learning roadmaps.

---

## 🔮 Future Improvements

* Dynamic Match Score Extraction
* PDF Report Export
* Resume Recommendations
* Multi-JD Comparison
* Cloud Deployment
* User Authentication

---

## 👨‍💻 Author

Built as an end-to-end AI Engineering project demonstrating:

* RAG Pipelines
* Vector Search
* OCR Integration
* LLM Applications
* AI Product Development
