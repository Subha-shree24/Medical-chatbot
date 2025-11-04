import requests

SERPAPI_KEY = "9844e6519be297a4e3f25b33eabeac589787cac3934e1197ca919e9dc82f784c"

def get_answer(question: str):
    """Fetch answer + citations using SerpAPI"""
    url = "https://serpapi.com/search.json"
    params = {
        "q": question,
        "hl": "en",
        "api_key": SERPAPI_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    snippets = []
    citations = []

    for result in data.get("organic_results", []):
        snippet = result.get("snippet")
        link = result.get("link")
        if snippet and link:
            snippets.append(snippet)
            citations.append(link)

    answer = "\n".join(snippets) if snippets else "No relevant info found."
    return answer, citations
