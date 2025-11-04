from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from serpapi import GoogleSearch

# Initialize FastAPI
app = FastAPI(
    title="Medical Chatbot API",
    description="An AI-powered backend that fetches medical information using SerpAPI",
    version="2.0"
)

# Allow all origins (for mobile/frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input model for POST request
class QueryRequest(BaseModel):
    query: str

# 🔑 Your SerpAPI Key
SERP_API_KEY = "9844e6519be297a4e3f25b33eabeac589787cac3934e1197ca919e9dc82f784c"

@app.post("/get_answer")
async def get_answer(request: QueryRequest):
    """
    Fetches medical-related answers and citations from Google via SerpAPI.
    """
    try:
        query = request.query
        search = GoogleSearch({
            "q": query,
            "api_key": SERP_API_KEY
        })
        results = search.get_dict()

        # Extract answer sections
        answer_box = results.get("answer_box", {})
        organic_results = results.get("organic_results", [])

        snippets = []
        citations = []

        # 🧠 Collect answers from different sections
        if "answer" in answer_box:
            snippets.append(answer_box["answer"])
        elif "snippet" in answer_box:
            snippets.append(answer_box["snippet"])

        # Collect multiple snippets for a paragraph-like answer
        for r in organic_results[:5]:  # take top 5
            snippet = r.get("snippet")
            link = r.get("link")
            if snippet:
                snippets.append(snippet)
            if link:
                citations.append(link)

        # Join snippets to make one coherent answer
        if snippets:
            answer = " ".join(snippets)
        else:
            answer = "Sorry, I couldn’t find any detailed information for that."

        # Return combined answer with citations
        return {
            "answer": answer,
            "citations": citations
        }

    except Exception as e:
        return {"error": str(e)}
