import requests
from bs4 import BeautifulSoup
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

# Initialize the DuckDuckGo search tool
search_tool = DuckDuckGoSearchRun()

@tool
def scrape_webpage(url: str) -> str:
    """Useful when you need to read the specific content of a webpage.
    Input should be a URL. Returns the text content of the webpage."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.extract()
            
        text = soup.get_text(separator=' ', strip=True)
        # Limiting characters to avoid context overflow for the LLM
        return text[:15000] 
    except Exception as e:
        return f"Error scraping the webpage: {str(e)}"

# List of tools to provide to the agent
tools = [search_tool, scrape_webpage]
