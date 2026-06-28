# tools/unsplash_tool.py
import requests
from langchain.tools import tool
from config import UNSPLASH_ACCESS_KEY


@tool
def find_relevant_image(query: str) -> str:
    """Search for a relevant image on Unsplash.
    Args:
        query: Search term to find a relevant image.
    Returns:
        Image URL if found, or error message.
    """
    if not UNSPLASH_ACCESS_KEY:
        return "Unsplash API key not configured."

    url = "https://api.unsplash.com/search/photos"
    headers = {"Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"}
    params = {
        "query": query,
        "per_page": 1,
        "orientation": "landscape",
    }
    try:
        response = requests.get(url, headers=headers, params=params, timeout=15)
        data = response.json()
        results = data.get("results", [])
        if not results:
            return f"No images found for: {query}"
        image = results[0]
        image_url = image["urls"]["regular"]
        photographer = image["user"]["name"]
        return f"Image found!\nURL: {image_url}\nPhotographer: {photographer}"
    except Exception as e:
        return f"Error: {str(e)}"