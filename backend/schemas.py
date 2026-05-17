from pydantic import BaseModel
from typing import Any, Dict
from datetime import datetime

class QueryCreate(BaseModel):
    query_text: str

class QueryResponse(BaseModel):
    id: int
    query_text: str
    extracted_data: Dict[str, Any]
    created_at: datetime

    class Config:
        from_attributes = True

class QueryList(BaseModel):
    id: int
    query_text: str
    created_at: datetime

    class Config:
        from_attributes = True
