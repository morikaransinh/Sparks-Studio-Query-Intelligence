import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import requests
import json
from datetime import datetime

from backend.schemas import QueryCreate, QueryResponse

st.set_page_config(page_title="Query Intelligence", layout="wide")

API_URL = "http://localhost:8000"

APP_CSS = """
<style>
body {
    color: #e2e8f0;
}
.stApp {
    background-color: #05070f;
}
section.main {
    background-color: #07101f;
}
.stButton>button {
    border-radius: 14px;
    background-color: #2563eb;
    color: #ffffff;
    border: none;
    height: 44px;
    box-shadow: 0 10px 30px rgba(37, 99, 235, 0.22);
}
.stButton>button:hover {
    background-color: #1d4ed8;
}
.stTextInput>div>div>input,
.stNumberInput>div>div>input,
.stTextArea>div>div>textarea {
    background-color: #0b1120;
    color: #f8fafc;
    border: 1px solid #334155;
}
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
    color: #f8fafc;
}
.stMarkdown p, .stMarkdown span, .stMarkdown div {
    color: #cbd5e1;
}
.css-1v0mbdj.e16nr0p31, .css-1offfwp.e16nr0p30, .stCard {
    background-color: #08102a;
    border: 1px solid #1f2937;
    border-radius: 18px;
    padding: 18px;
}
.stAlert, .stInfo, .stSuccess, .stWarning, .stError {
    border-radius: 14px;
}
</style>
"""

st.markdown(APP_CSS, unsafe_allow_html=True)

if "selected_query_id" not in st.session_state:
    st.session_state.selected_query_id = None
    st.session_state.selected_query = None
    st.session_state.last_query = None

if "last_query" not in st.session_state:
    st.session_state.last_query = None


def pretty_json(data):
    return json.dumps(data, indent=2, ensure_ascii=False)


st.markdown(
    """
    <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:24px; margin-bottom:24px;">
        <div style="max-width:720px;">
            <p style="margin:0; letter-spacing:0.24em; text-transform:uppercase; color:#94a3b8;">Enterprise AI Research</p>
            <h1 style="margin:8px 0 10px; font-size:3.6rem; line-height:1.05;">Query Intelligence Platform</h1>
            <p style="margin:0; font-size:1.05rem; color:#cbd5e1; max-width:680px;">Extract structured intelligence from natural language research queries, then explore history, raw JSON, and web search results all in one sleek dashboard.</p>
        </div>
        <div style="text-align:right; min-width:220px;">
            <p style="margin:0 0 8px; color:#94a3b8;">Built with</p>
            <div style="display:inline-flex; gap:8px; flex-wrap:wrap; justify-content:flex-end;">
                <span style="background:#111827; color:#ffffff; padding:10px 14px; border-radius:999px; font-size:0.95rem;">FastAPI</span>
                <span style="background:#111827; color:#ffffff; padding:10px 14px; border-radius:999px; font-size:0.95rem;">Claude</span>
                <span style="background:#111827; color:#ffffff; padding:10px 14px; border-radius:999px; font-size:0.95rem;">Streamlit</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


tab1, tab2, tab3 = st.tabs(["Submit Query", "View Results", "Query Explorer"])


with tab1:
    col_main, col_aside = st.columns([3, 1], gap="large")

    with col_main:
        st.markdown("### Research query")
        query_text = st.text_area(
            "Enter your query:",
            placeholder="e.g., Find battery technology startups in Southeast Asia",
            height=150,
        )

        if st.button("Analyze query", use_container_width=True, key="submit_query"):
            if query_text.strip():
                try:
                    with st.spinner("Analyzing your query and extracting structure..."):
                        response = requests.post(
                            f"{API_URL}/queries",
                            json={"query_text": query_text.strip()},
                            timeout=30,
                        )

                    if response.status_code == 200:
                        result = response.json()
                        st.success("✅ Query processed successfully!")
                        st.session_state.last_query = result
                        st.session_state.selected_query = result
                        st.session_state.selected_query_id = result["id"]
                    else:
                        st.error(f"Error: {response.status_code} - {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("❌ Cannot connect to backend. Make sure `python main.py` is running on localhost:8000")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
            else:
                st.warning("Please enter a query!")

        if st.session_state.last_query:
            st.divider()
            st.markdown("### Structured intelligence")
            extracted = st.session_state.last_query.get("extracted_data", {})
            col1, col2 = st.columns([1, 1], gap="large")
            with col1:
                st.markdown(f"**Industry**\n{extracted.get('industry', 'N/A') or 'N/A'}")
                st.markdown(f"**Location**\n{extracted.get('location', 'N/A') or 'N/A'}")
                st.markdown(f"**Query Type**\n{extracted.get('query_type', 'N/A') or 'N/A'}")
            with col2:
                st.markdown("**Keywords**")
                keywords = extracted.get("keywords") or []
                if keywords:
                    keyword_cols = st.columns([1] * min(len(keywords), 4), gap="small")
                    for idx, kw in enumerate(keywords[:4]):
                        keyword_cols[idx].markdown(f"<div style='padding:8px 14px; background:#0f172a; border-radius:12px;'>`{kw}`</div>", unsafe_allow_html=True)
                else:
                    st.write("No keywords detected")
                st.markdown(f"**Summary**\n{extracted.get('summary', 'N/A') or 'N/A'}")

            st.markdown("### Extracted JSON")
            st.code(pretty_json(extracted), language="json")

    with col_aside:
        st.markdown("### Recent query snapshot")
        if st.session_state.last_query:
            query = st.session_state.last_query
            st.markdown(f"**ID:** {query['id']}")
            st.markdown(f"**Submitted:** {query['created_at']}")
            st.markdown(f"**Text:** {query['query_text']}")
        else:
            st.info("Your latest extracted query will appear here.")


with tab2:
    st.markdown("### Web search from stored query")
    col1, col2 = st.columns([4, 1], gap="large")
    with col1:
        query_id = st.number_input("Enter Query ID:", min_value=1, step=1)
    with col2:
        st.write("")
        search_btn = st.button("🔎 Search Web", use_container_width=True, key="search_web")

    if search_btn:
        try:
            with st.spinner("Fetching query and searching the web..."):
                response = requests.get(f"{API_URL}/search/{query_id}", timeout=30)

            if response.status_code == 200:
                result = response.json()
                st.success("✅ Results loaded!")

                st.markdown(f"### Query #{result['query_id']}")
                st.markdown(f"**Text:** {result['query_text']}")

                with st.expander("📊 Extracted Data", expanded=True):
                    extracted = result.get("extracted_data", {})
                    col1, col2 = st.columns(2, gap="large")
                    with col1:
                        st.markdown(f"**Industry**\n{extracted.get('industry', 'N/A') or 'N/A'}")
                        st.markdown(f"**Location**\n{extracted.get('location', 'N/A') or 'N/A'}")
                    with col2:
                        st.markdown(f"**Type**\n{extracted.get('query_type', 'N/A') or 'N/A'}")
                        st.markdown(f"**Summary**\n{extracted.get('summary', 'N/A') or 'N/A'}")

                st.divider()
                st.markdown("### 🌐 Web Search Results")
                search_data = result.get("search_results", {})
                if search_data.get("status") == "success":
                    st.info(f"Found {search_data.get('total_results', 0)} results")
                    if search_data.get("results"):
                        for idx, item in enumerate(search_data.get("results", []), 1):
                            with st.container():
                                st.markdown(f"**{idx}. {item.get('title', 'No title')}**")
                                st.write(item.get('snippet', ''))
                                if item.get('link'):
                                    st.markdown(f"[Read more]({item['link']})")
                    else:
                        st.info("No results found for this query.")
                else:
                    st.warning(search_data.get("message", "Search service unavailable."))
                    st.info("Add SERP_API_KEY to .env to enable web search.")
            elif response.status_code == 404:
                st.error(f"❌ Query ID {query_id} not found")
            else:
                st.error(f"Error: {response.status_code}")
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to backend. Make sure `python main.py` is running")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")


with tab3:
    st.markdown("### Query Explorer")
    left, middle, right = st.columns([1.1, 1.4, 1], gap="large")

    with left:
        st.markdown("#### Recent Queries")
        filter_text = st.text_input("Filter by keyword", placeholder="e.g., startup, AI")
        if st.button("Refresh", use_container_width=True, key="refresh_queries"):
            st.rerun()

        try:
            params = {"skip": 0, "limit": 50}
            if filter_text:
                params["search"] = filter_text

            response = requests.get(f"{API_URL}/queries", params=params, timeout=10)
            if response.status_code == 200:
                queries = response.json()
                if queries:
                    for query in queries:
                        with st.container():
                            st.markdown(f"**ID {query['id']}**")
                            st.write(query['query_text'])
                            st.caption(query['created_at'])
                            if st.button("View", key=f"view_{query['id']}", use_container_width=True):
                                detail_response = requests.get(f"{API_URL}/queries/{query['id']}", timeout=10)
                                if detail_response.status_code == 200:
                                    st.session_state.selected_query = detail_response.json()
                                    st.session_state.selected_query_id = query['id']
                                    st.rerun()
                                else:
                                    st.error("Unable to load query details.")
                            if st.button("Delete", key=f"del_{query['id']}", use_container_width=True):
                                del_response = requests.delete(f"{API_URL}/queries/{query['id']}")
                                if del_response.status_code == 200:
                                    st.success("Deleted!")
                                    if st.session_state.selected_query_id == query['id']:
                                        st.session_state.selected_query = None
                                        st.session_state.selected_query_id = None
                                    st.rerun()
                else:
                    st.info("No stored queries found yet.")
            else:
                st.error(f"Error: {response.status_code}")
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to backend. Make sure `python main.py` is running")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

    with middle:
        st.markdown("#### Structured intelligence")
        selected = st.session_state.selected_query
        if selected:
            st.markdown(f"**Query ID:** {selected['id']}")
            st.markdown(f"**Query text:** {selected['query_text']}")
            st.caption(selected['created_at'])
            extracted = selected.get("extracted_data", {})
            st.markdown("**Extracted details**")
            col1, col2 = st.columns(2, gap="large")
            with col1:
                st.markdown(f"**Industry**\n{extracted.get('industry', 'N/A') or 'N/A'}")
                st.markdown(f"**Location**\n{extracted.get('location', 'N/A') or 'N/A'}")
            with col2:
                st.markdown(f"**Query Type**\n{extracted.get('query_type', 'N/A') or 'N/A'}")
                st.markdown(f"**Summary**\n{extracted.get('summary', 'N/A') or 'N/A'}")
            st.markdown("**Keywords**")
            if extracted.get('keywords'):
                kw_cols = st.columns(min(len(extracted.get('keywords')), 4), gap="small")
                for idx, kw in enumerate(extracted.get('keywords', [])):
                    kw_cols[idx % len(kw_cols)].markdown(f"<div style='padding:8px 12px; background:#0f172a; border-radius:12px;'>`{kw}`</div>", unsafe_allow_html=True)
            else:
                st.write("No keywords extracted.")
        else:
            st.info("Select a query from the left panel to view structure and raw JSON.")

    with right:
        st.markdown("#### Raw JSON")
        selected = st.session_state.selected_query
        if selected:
            st.code(pretty_json(selected), language="json")
        else:
            st.write("Raw query JSON will appear here after you select a query.")

st.divider()
st.markdown(
    """
    **How to use:**
    1. Go to **Submit Query** tab → Enter a natural language query and analyze it.
    2. Visit **View Results** tab → Run a web search using a stored query ID.
    3. Use **Query Explorer** tab → Browse history, inspect structured output, and preview raw JSON.
    """
)
