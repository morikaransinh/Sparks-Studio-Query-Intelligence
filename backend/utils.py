import anthropic
import os
import json
import re
import requests

MODEL_NAME = "claude-sonnet-4-6"


def _extract_json_object(text: str) -> str | None:
    match = re.search(r"\{.*\}", text, re.S)
    if match:
        json_text = match.group(0)
        json_text = re.sub(r",\s*\}", "}", json_text)
        json_text = re.sub(r",\s*\]", "]", json_text)
        return json_text.strip()
    return None


def extract_query_structure(query_text: str) -> dict:
    """
    Use Claude to extract structured data from natural language query.
    Extracts: industry, keywords, location, query_type, summary
    """
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    prompt = f"""
You are an expert query extraction assistant. Extract structured information from the following query.
Return ONLY a valid JSON object with these fields:
- industry: The industry or sector mentioned, or null
- keywords: A list of important keywords from the query
- location: Geographic location(s) if mentioned, or null
- query_type: Type of query (search, analysis, research, describe, compare, etc.)
- summary: One-sentence summary of the user's intent

Query: "{query_text}"
"""

    message = client.messages.create(
        model=MODEL_NAME,
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )

    response_text = message.content[0].text if hasattr(message, 'content') else str(message)
    extracted = None

    try:
        json_text = _extract_json_object(response_text)
        if json_text:
            extracted = json.loads(json_text)
    except json.JSONDecodeError:
        extracted = None

    if not extracted or not isinstance(extracted, dict):
        extracted = {
            "industry": None,
            "keywords": [term.strip() for term in re.split(r"[,;]\s*|\s+", query_text) if term.strip()][:5],
            "location": None,
            "query_type": "general",
            "summary": query_text.strip()
        }

    extracted.setdefault("industry", None)
    extracted.setdefault("keywords", [])
    extracted.setdefault("location", None)
    extracted.setdefault("query_type", "general")
    extracted.setdefault("summary", query_text.strip())

    return extracted

def search_web(query_text: str, num_results: int = 10) -> dict:
    """
    Use SERP API to search the web for query results.
    Returns top search results with titles, snippets, and links.
    """
    serp_api_key = os.environ.get("SERP_API_KEY")
    if not serp_api_key:
        return {
            "status": "error",
            "message": "SERP_API_KEY not configured",
            "results": []
        }

    url = "https://serpapi.com/search"
    params = {
        "q": query_text,
        "api_key": serp_api_key,
        "num": num_results
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Extract relevant results
        results = []
        if "organic_results" in data:
            for result in data["organic_results"][:num_results]:
                results.append({
                    "title": result.get("title"),
                    "link": result.get("link"),
                    "snippet": result.get("snippet"),
                    "position": result.get("position")
                })

        return {
            "status": "success",
            "query": query_text,
            "total_results": data.get("search_metadata", {}).get("result_count", 0),
            "results": results
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": f"Search failed: {str(e)}",
            "results": []
        }
