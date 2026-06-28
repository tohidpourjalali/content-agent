# tools/tavily_tool.py
import os
from langchain_community.tools.tavily_search import TavilySearchResults
from config import TAVILY_API_KEY

os.environ["TAVILY_API_KEY"] = TAVILY_API_KEY


def get_search_tool():
    tool = TavilySearchResults(
        max_results=5,
        search_depth="advanced",
        include_answer=True,
    )
    return tool