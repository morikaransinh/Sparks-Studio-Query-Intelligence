# The Challenge

## Take-Home Assessment: Query Intelligence Endpoint

### Required:

Build:

### `POST /queries`

* Accept user natural language query
* Use LLM for structured extraction
* Persist query + extracted data
* Return useful response

### `GET /queries/{id}`

* Retrieve stored query + intelligence

---

# My Execution Strategy

## Instead of stopping at the minimum spec...

### I expanded it into a mini production-grade intelligence platform.

---

# What I Built Beyond the Task

## 🔧 Backend Intelligence Layer

### Core Endpoints:

```txt
POST   /queries
GET    /queries/{id}}
```
GET    /queries
GET    /queries/search/{keyword}
GET    /queries/{id}/web-search
DELETE /queries/{id

---
## Frontend Dashboard

### Built with Streamlit:

* Submit Query
* View Results + Web Search
* Query Explorer + History

---

# Architecture Flow

```mermaid
graph LR
    A[Natural Query] --> B[FastAPI Ingress<br/>Pydantic Validation]
    B --> C[Claude AI Engine<br/>Intent & Entity Parse]
    C --> D[SQLite Database<br/>SQLAlchemy Persistence]
    D --> E[SERP Lookup<br/>Live Web Enrichment]
    E --> F[Streamlit Dash<br/>Multi-Tab Analytics]
    
    style A fill:#E8F4F8,stroke:#2C3E50,stroke-width:2px,color:#000
    style B fill:#D5E8D4,stroke:#2C3E50,stroke-width:2px,color:#000
    style C fill:#FFF2CC,stroke:#2C3E50,stroke-width:2px,color:#000
    style D fill:#F8CECC,stroke:#2C3E50,stroke-width:2px,color:#000
    style E fill:#E1D5E7,stroke:#2C3E50,stroke-width:2px,color:#000
    style F fill:#E6F0FA,stroke:#2C3E50,stroke-width:3px,color:#000
```

# Example Query Intelligence

## User Input:

```txt
Find AI/ML startups in Ahmedabad
```

## Structured Output:

```json
{
  "id": 1,
  "query_text": "find ai/ml startups in ahemdabad",
  "extracted_data": {
    "industry": "Artificial Intelligence / Machine Learning",
    "keywords": [
      "AI",
      "ML",
      "startups",
      "artificial intelligence",
      "machine learning"
    ],
    "location": "Ahmedabad, India",
    "query_type": "search",
    "summary": "User is looking for AI/ML-focused startup companies located in Ahmedabad, India."
  },
  "created_at": "2026-05-16T13:32:38.140043"
}
```

---

# Core Features

# AI Intelligence Extraction

* Industry classification
* Keyword extraction
* Geographic intelligence
* Query type analysis
* AI summarization

# Data Infrastructure

* Persistent SQLite storage
* Searchable query history
* JSON retrieval
* Delete support
* Query filtering

# Research Expansion

* Live SERP web search
* Real-world company discovery
* Search result previews

# UX Layer

* Enterprise-style dashboard
* Multi-tab navigation
* JSON inspector
* Recent query snapshots

# Quality Assurance

* Automated pytest suite covering every endpoint
* Isolated test database (no impact on production data)
* Mocked LLM and SERP calls (fast, free, deterministic runs)

---

# Product Showcase

# 1. Submit Query Dashboard

### Purpose:
Convert raw natural language into structured enterprise intelligence instantly.

### Highlights:
- Clean enterprise interface  
- Metadata cards  
- Extracted JSON  
- Query snapshots  

### 📷 Screenshot:
<p align="center">
  <img src="https://github.com/user-attachments/assets/0fd858d4-9136-4624-90c1-ed3d43f07301" alt="Submit Query Dashboard" width="850">
</p>

---

# 2. Query Explorer

### Purpose:
Browse, inspect, filter, and manage historical intelligence queries.

### Highlights:
- Query history  
- Keyword filtering  
- Structured breakdown  
- Raw JSON inspector  

### Screenshot:
<p align="center">
  <img src="https://github.com/user-attachments/assets/57a90b77-0829-4bfb-bacf-838cf379cb6f" alt="Query Explorer" width="850">
</p>

---

# 3. Live Web Search Intelligence

### Purpose:
Use stored intelligence queries to trigger external search and discover real companies.

### Highlights:
- Search by query ID  
- Live web insights  
- Research extension  
- AI + Web synergy  

### Screenshot:
<p align="center">
  <img src="https://github.com/user-attachments/assets/16927d3a-50bf-4ef3-b85c-a8e91a634325" alt="Live Web Search Intelligence" width="850">
</p>

---

# Tech Stack

[![Streamlit](https://img.shields.io/badge/Frontend_Framework-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/) — Build stateful interface modules, clean dashboard summary blocks, and reactive JSON tables.

[![FastAPI](https://img.shields.io/badge/API_Ingress_Routing-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/) — Asynchronous-ready server routing featuring built-in Swagger documentation generation.

[![Pydantic](https://img.shields.io/badge/Data_Validation_Scaffolding-Pydantic-E11D48?style=flat-square&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/) — Strict runtime parsing engine mapping raw data streams to rigid system models.

[![Anthropic Claude](https://img.shields.io/badge/Foundation_Reasoning_Models-Anthropic_Claude_API-D97706?style=flat-square&logo=anthropic&logoColor=white)](https://www.anthropic.com/)— Parses core intent text, abstracts summaries, and structures chaotic syntax into reliable keys.

[![SERP API](https://img.shields.io/badge/Search_Augmentation_Engine-SERP_API-2563EB?style=flat-square)](https://serpapi.com/) — External metadata fetcher for injecting real-time market signals into historical items.

[![Pytest](https://img.shields.io/badge/Automated_Testing-Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)](https://docs.pytest.org/) — Isolated, mocked test suite validating every endpoint's contract and error handling.

---

# Project Structure

```txt
claude/
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   ├── utils.py
│   ├── test.py
│   ├── conftest.py
│   ├── test_main.py
│   └── requirements.txt
│
├── frontend/
│   └── streamlit_app.py
│
├── .env
├── queries.db
└── README.md
```

---

# Quick Start

# 1️ Setup

```bash
git clone <your-repo>
cd claude
cp .env.example .env
```

## Add Keys:

```env
ANTHROPIC_API_KEY=your_key
SERP_API_KEY=your_key
```

---

# 2️ Run Backend

```bash
cd backend
pip install -r requirements.txt
python main.py
```

### Backend:

```txt
http://localhost:8000
```

### Swagger Docs:

```txt
http://localhost:8000/docs
```

---

# 3️ Run Frontend

```bash
cd frontend
python -m venv ../venv_streamlit
../venv_streamlit/Scripts/activate
pip install streamlit requests
streamlit run streamlit_app.py
```

### Frontend:

```txt
http://localhost:8501
```

---

# 4️ Run Tests

The backend ships with an automated `pytest` suite (`conftest.py` + `test_main.py`) covering every endpoint — success paths, 404s, validation errors, search filtering, pagination, and delete flows.

Tests run against an isolated SQLite database (`test_queries.db`) that's created fresh and torn down after every test, so they never touch production data. The Anthropic and SERP API calls are mocked, so the suite runs instantly with **no API keys required and zero external cost**.

```bash
cd backend
pip install -r requirements.txt
pytest -v
```

### Sample Output:

```txt
test_main.py::test_read_root PASSED
test_main.py::test_create_query_success PASSED
test_main.py::test_get_query_not_found PASSED
test_main.py::test_list_queries_search_filter PASSED
test_main.py::test_delete_query_success PASSED
test_main.py::test_search_query_success PASSED
...
14 passed in 0.26s
```

---

# API Example

```bash
curl -X POST http://localhost:8000/queries \
-H "Content-Type: application/json" \
-d '{"query_text":"Find battery technology startups in Southeast Asia"}'
```

---

# Challenges & Problem Solving

| Challenge                 | Solution                                | Lesson                               |
| -------------------------- | ---------------------------------------- | ------------------------------------- |
| Claude model deprecation   | Tested available models                  | Validate APIs early                  |
| Dependency conflicts       | Separate Streamlit venv                  | Isolation matters                    |
| SERP API auth errors       | Proper provisioning                      | External integrations need debugging |
| Config issues              | dotenv                                   | Environment discipline               |
| Testing without burning API cost | Mocked LLM/SERP calls with isolated test DB | Fast feedback shouldn't depend on external services |

---

# What This Demonstrates

## Technical Depth:

* REST API Design
* LLM Orchestration
* Data Modeling
* Search Systems
* Frontend Integration
* Automated Testing
* Product Thinking

## Professional Strength:

* Spec expansion
* Ownership mindset
* Real debugging
* Shipping under time constraints
* Quality-first engineering habits

---

# Future Upgrades

* Semantic vector search
* Embedding similarity
* User authentication
* Export system
* Analytics dashboard
* Async pipelines
* CI pipeline running pytest on every push

---

# One Major Improvement

## Next version:

Replace keyword-only retrieval with **embedding-powered semantic intelligence**, enabling conceptual query matching beyond exact terms.

---

# Engineering Philosophy

## Built intentionally simple. Built completely.

### Included:

* Functional architecture
* Real AI
* Full-stack workflow
* Search + persistence
* Usable interface
* Automated tests

### Avoided:

* Overengineering
* Microservices
* Redis
* Kubernetes
* Premature complexity

---

# Final Reflection

## This began as:

### “Build 2 endpoints.”

## It became:

### “Design a usable AI-powered research intelligence product.”

---

# Build Mindset

### Understand the spec.

### Deliver the requirement.

### Expand intelligently.

### Ship cleanly.

---

<div align="center">

### Built by Karansinh
### Created as part of the Spark Studios Internship Assignment.

</div>
