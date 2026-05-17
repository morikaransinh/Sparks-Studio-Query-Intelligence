# Query Intelligence Endpoint

**Extract structured insights from natural language queries using Claude AI.**

A complete full-stack project showing backend API design, LLM integration, database work, and frontend UI—all in clean, simple code.

---

## Why I Built This

This was an assessment task: *"Build a backend that extracts structured data from natural language queries."* I could've stopped there, but I wanted to build something complete: backend + frontend + bonus features. It challenged me to think full-stack, debug real problems, and ship something actually usable instead of a code snippet.

---

## What It Does

```
User Query → Claude AI extracts structure → Stored in Database → 
Retrieved/Searched → Optional Web Search → Display Results
```

Users submit questions like *"Find battery startups in Southeast Asia"* and get back structured data: industry, location, keywords, query type. Can search web for results, browse history, and filter stored queries.

---

## Features

- **Submit Queries** - Natural language input → Claude extracts structure → Instant results
- **Store & Retrieve** - All queries saved with extracted data, searchable by ID
- **Search Queries** - Filter history by keywords across stored data
- **Web Search** - SERP API integration to find real web results for any query
- **Clean UI** - Streamlit frontend with 3 tabs (Submit, View Results, Query History)
- **Full API** - 5 endpoints for all operations

---

## Tech Stack

| Layer | Technology | Why |
|-------|-----------|-----|
| Backend | FastAPI | Simple, fast, automatic API docs |
| LLM | Claude AI (Sonnet 4.6) | Accurate text extraction |
| Database | SQLite + SQLAlchemy | No setup, clean ORM |
| Web Search | SERP API | Real search results |
| Frontend | Streamlit | Python-based, quick UI |

---

## Quick Start

```bash
# 1. Setup environment
cp .env.example .env
# Edit .env - add your ANTHROPIC_API_KEY and SERP_API_KEY

# 2. Backend (Terminal 1)
cd backend
pip install -r requirements.txt
python main.py

# 3. Frontend (Terminal 2 - separate venv to avoid conflicts)
cd frontend
python -m venv ../venv_streamlit
../venv_streamlit\Scripts\activate  # On Windows
# source ../venv_streamlit/bin/activate  # On Mac/Linux
pip install streamlit requests
streamlit run streamlit_app.py
```

**Then:**
- Backend API: `http://localhost:8000` (docs at `/docs`)
- Frontend UI: `http://localhost:8501`

---

## Example

**Submit query:**
```bash
curl -X POST http://localhost:8000/queries \
  -H "Content-Type: application/json" \
  -d '{"query_text": "Find AI startups in India"}'
```

**Get back:**
```json
{
  "id": 1,
  "query_text": "Find AI startups in India",
  "extracted_data": {
    "industry": "Artificial Intelligence",
    "keywords": ["AI", "startups", "India"],
    "location": "India",
    "query_type": "search",
    "summary": "Looking for AI startups operating in India"
  }
}
```

---

## Screenshots

*[Add screenshots of Streamlit UI here - Submit tab, Results tab, History tab]*

---

## What I Actually Built

**Backend (main.py):**
- 5 API endpoints: create, retrieve, list, search-web, delete
- Claude integration for intelligent extraction
- Clean request/response validation with Pydantic
- Error handling for all edge cases

**Frontend (streamlit_app.py):**
- Tab 1: Submit queries, see extracted data instantly
- Tab 2: Search web for any stored query
- Tab 3: Browse history, search, delete old queries

**Database:**
- Single clean schema (Query table)
- SQLAlchemy ORM for type safety
- SQLite for zero-setup persistence

**Utils:**
- Claude API integration (extract_query_structure)
- SERP API integration (search_web)
- JSON parsing with fallback handling

**Total:** ~500 lines of code, intentionally simple and readable.

---

## Challenges I Overcame

| Problem | Solution | Learned |
|---------|----------|---------|
| Claude model deprecated | Tested all available models, found working version | Always test dependencies early |
| Starlette version conflict | Separate venv for Streamlit | Dependency management matters |
| SERP API 401 error | Got real API key from serpapi.com | Config/auth debugging |
| Reading .env file | Used python-dotenv package | Environment variable handling |

---

## Key Takeaways

1. **Full-stack thinking** - Built complete project (backend → database → frontend), not isolated pieces
2. **Problem-solving** - Faced real issues (deprecated models, dependency conflicts) and debugged them
3. **Code simplicity** - Chose 1 table, 5 endpoints, no caching/microservices—focused on what matters
4. **Independent learning** - Used Claude to build but debugged my own issues, read error messages carefully

---

## Project Structure

```
claude/
├── backend/
│   ├── main.py              # FastAPI server (5 endpoints)
│   ├── models.py            # SQLAlchemy Query model  
│   ├── schemas.py           # Pydantic validation
│   ├── database.py          # SQLite connection
│   ├── utils.py             # Claude + SERP integration
│   ├── test.py              # Model availability testing
│   └── requirements.txt     # Backend dependencies
├── frontend/
│   └── streamlit_app.py     # Frontend UI (3 tabs)
├── venv_streamlit/          # Isolated virtual environment
├── .env                     # API keys (not committed)
├── queries.db               # SQLite database (auto-created)
└── README.md                # This file
```

---

## What's Next (If I Had More Time)

- Add semantic search using embeddings (find similar queries faster)
- User authentication (each user has private query history)
- Response caching (save API calls on repeated queries)
- Result ranking (score web results by relevance)
- Export data (CSV/JSON download for analysis)

---

## Why This Approach?

**Simple doesn't mean incomplete:**
- ✅ Fully functional end-to-end
- ✅ All core features working
- ✅ Handles errors gracefully
- ✅ Clean, readable code

**What I avoided (intentionally):**
- ❌ Microservices (overkill for this)
- ❌ Redis caching (SQLite good enough)
- ❌ Complex patterns (KISS principle)
- ❌ Over-documentation (let code speak)

Philosophy: Build what's actually needed, not what looks impressive on paper.

---

**Ready to run?** Follow Quick Start. Questions? Check the error messages—they're helpful! 

Built by a 3rd year student | May 2026 | ~5 hours with AI assist
