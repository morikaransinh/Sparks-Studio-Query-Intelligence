from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import Query
from schemas import QueryCreate, QueryResponse, QueryList
from utils import extract_query_structure, search_web

import os
from dotenv import load_dotenv

load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Query Intelligence Endpoint")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Query Intelligence Endpoint", "version": "1.0"}

@app.post("/queries", response_model=QueryResponse)
def create_query(query: QueryCreate, db: Session = Depends(get_db)):
    """
    Submit a natural language query.
    Extracts structured data using Claude and stores it.
    """
    
    extracted_data = extract_query_structure(query.query_text)

    
    db_query = Query(
        query_text=query.query_text,
        extracted_data=extracted_data
    )
    db.add(db_query)
    db.commit()
    db.refresh(db_query)

    return db_query

@app.get("/queries/{query_id}", response_model=QueryResponse)
def get_query(query_id: int, db: Session = Depends(get_db)):
    """Retrieve a specific query and its extracted data."""
    db_query = db.query(Query).filter(Query.id == query_id).first()
    if not db_query:
        raise HTTPException(status_code=404, detail="Query not found")
    return db_query

@app.get("/queries", response_model=list[QueryList])
def list_queries(skip: int = 0, limit: int = 10, search: str = None, db: Session = Depends(get_db)):
    """
    List all stored queries.
    Optional search parameter to filter by query text.
    """
    query = db.query(Query)

    if search:
        query = query.filter(Query.query_text.ilike(f"%{search}%"))

    return query.offset(skip).limit(limit).all()

@app.delete("/queries/{query_id}")
def delete_query(query_id: int, db: Session = Depends(get_db)):
    """Delete a query."""
    db_query = db.query(Query).filter(Query.id == query_id).first()
    if not db_query:
        raise HTTPException(status_code=404, detail="Query not found")

    db.delete(db_query)
    db.commit()
    return {"message": "Query deleted", "id": query_id}

@app.get("/search/{query_id}")
def search_query(query_id: int, db: Session = Depends(get_db)):
    """
    Search the web for a stored query using SERP API.
    Takes a query_id and returns web search results.
    """
    db_query = db.query(Query).filter(Query.id == query_id).first()
    if not db_query:
        raise HTTPException(status_code=404, detail="Query not found")

  
    search_results = search_web(db_query.query_text, num_results=10)

    return {
        "query_id": query_id,
        "query_text": db_query.query_text,
        "extracted_data": db_query.extracted_data,
        "search_results": search_results
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
