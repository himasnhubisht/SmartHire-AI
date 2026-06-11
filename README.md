# SmartHire AI - Resume Screening System

## Overview

SmartHire AI is an AI-powered Resume Screening System built using FastAPI, LangChain, OpenAI, and FAISS.

The system allows recruiters to upload multiple resumes, search candidates using natural language queries, and receive AI-generated explanations for why a candidate matches the job requirements.

---

## Features

* Upload PDF resumes
* Extract text from resumes
* Automatic chunking of resume content
* OpenAI Embeddings generation
* FAISS Vector Database storage
* Semantic candidate search
* Candidate ranking based on similarity
* AI-generated recruiter explanations
* FastAPI REST API

---

## Tech Stack

### Backend

* FastAPI
* Python

### AI & RAG

* LangChain
* OpenAI Embeddings
* GPT-4o Mini

### Vector Database

* FAISS

### PDF Processing

* PyPDFLoader

---

## Project Architecture

Resume Upload
↓
PDF Extraction
↓
Text Chunking
↓
OpenAI Embeddings
↓
FAISS Vector Store
↓
Semantic Search
↓
Candidate Ranking
↓
GPT Explanation

---

## API Endpoints

### Upload Resume

POST `/upload-pdf`

Uploads a PDF resume and stores its embeddings in the vector database.

### Search Candidates

POST `/query`

Searches candidates using natural language.

Example Query:

```json
{
    "question": "Need a FastAPI developer with AWS experience"
}
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/SmartHire-AI.git
cd SmartHire-AI
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/Mac:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Future Improvements

* PostgreSQL Integration
* React Frontend
* Job Description Upload
* MMR Retrieval
* Reranking Models
* Authentication & Authorization
* Docker Deployment

---

## Author

Himanshu Bisht

![alt text](image.png)

---
