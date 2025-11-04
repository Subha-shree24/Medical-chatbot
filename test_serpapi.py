import os
import requests

SERPAPI_KEY = "9844e6519be297a4e3f25b33eabeac589787cac3934e1197ca919e9dc82f784c"  # Replace with your key

def test_search(question):
    url = "https://serpapi.com/search.json"
    params = {
        "q": question,
        "engine": "google",
        "api_key": SERPAPI_KEY,
        "num": 3
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        for result in data.get("organic_results", []):
            print("Title:", result.get("title"))
            print("Link:", result.get("link"))
            print("Snippet:", result.get("snippet"))
            print("-" * 50)
    else:
        print("Error:", response.status_code, response.text)

# Test with a sample question
test_search("fever symptoms in adults")
