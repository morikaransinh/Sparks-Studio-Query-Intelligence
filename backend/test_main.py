from unittest.mock import patch

FAKE_EXTRACTED = {
    "industry": "Artificial Intelligence / Machine Learning",
    "keywords": ["AI", "ML", "startups"],
    "location": "Ahmedabad, India",
    "query_type": "search",
    "summary": "User is looking for AI/ML startups in Ahmedabad.",
}


def create_sample_query(client, query_text="Find AI/ML startups in Ahmedabad"):
    with patch("main.extract_query_structure", return_value=FAKE_EXTRACTED):
        return client.post("/queries", json={"query_text": query_text})


def test_read_root(client):
    response = client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Query Intelligence Endpoint"
    assert "version" in body


def test_create_query_success(client):
    response = create_sample_query(client)
    assert response.status_code == 200
    body = response.json()
    assert body["query_text"] == "Find AI/ML startups in Ahmedabad"
    assert body["extracted_data"] == FAKE_EXTRACTED
    assert "id" in body
    assert "created_at" in body


def test_create_query_calls_extraction_with_text(client):
    with patch("main.extract_query_structure", return_value=FAKE_EXTRACTED) as mock_extract:
        client.post("/queries", json={"query_text": "battery startups in Pune"})
        mock_extract.assert_called_once_with("battery startups in Pune")


def test_create_query_missing_text_returns_422(client):
    response = client.post("/queries", json={})
    assert response.status_code == 422


def test_get_query_success(client):
    created = create_sample_query(client).json()
    response = client.get(f"/queries/{created['id']}")
    assert response.status_code == 200
    assert response.json()["id"] == created["id"]
    assert response.json()["extracted_data"] == FAKE_EXTRACTED


def test_get_query_not_found(client):
    response = client.get("/queries/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Query not found"


def test_list_queries_empty(client):
    response = client.get("/queries")
    assert response.status_code == 200
    assert response.json() == []


def test_list_queries_returns_created_items(client):
    create_sample_query(client, "Find fintech startups in Bangalore")
    create_sample_query(client, "Find healthtech startups in Ahmedabad")

    response = client.get("/queries")
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 2
    # QueryList schema should NOT include extracted_data
    assert "extracted_data" not in body[0]


def test_list_queries_search_filter(client):
    create_sample_query(client, "Find fintech startups in Bangalore")
    create_sample_query(client, "Find healthtech startups in Ahmedabad")

    response = client.get("/queries", params={"search": "fintech"})
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert "fintech" in body[0]["query_text"]


def test_list_queries_pagination(client):
    for i in range(5):
        create_sample_query(client, f"Query number {i}")

    response = client.get("/queries", params={"skip": 2, "limit": 2})
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_delete_query_success(client):
    created = create_sample_query(client).json()

    response = client.delete(f"/queries/{created['id']}")
    assert response.status_code == 200
    assert response.json() == {"message": "Query deleted", "id": created["id"]}

    # Confirm it's actually gone
    follow_up = client.get(f"/queries/{created['id']}")
    assert follow_up.status_code == 404


def test_delete_query_not_found(client):
    response = client.delete("/queries/999999")
    assert response.status_code == 404


def test_search_query_success(client):
    created = create_sample_query(client).json()

    fake_search_results = {
        "status": "success",
        "query": created["query_text"],
        "total_results": 2,
        "results": [
            {"title": "Result 1", "link": "https://example.com/1", "snippet": "...", "position": 1},
            {"title": "Result 2", "link": "https://example.com/2", "snippet": "...", "position": 2},
        ],
    }

    with patch("main.search_web", return_value=fake_search_results) as mock_search:
        response = client.get(f"/search/{created['id']}")

    assert response.status_code == 200
    body = response.json()
    assert body["query_id"] == created["id"]
    assert body["search_results"] == fake_search_results
    mock_search.assert_called_once_with(created["query_text"], num_results=10)


def test_search_query_not_found(client):
    response = client.get("/search/999999")
    assert response.status_code == 404
