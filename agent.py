from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from tools import tools

def create_research_agent(api_key: str = None):
    """
    Initializes and returns a compiled LangGraph ReAct agent equipped with
    search and web scraping tools.
    """
    # Initialize the LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=api_key)
    
    # Set the system message to guide the agent's behavior
    system_message = (
        "You are a helpful, intelligent, and thorough research assistant. "
        "Your primary task is to search the internet for information, read and synthesize "
        "web page content, and accurately answer user questions.\n\n"
        "Instructions:\n"
        "1. Use the search tool to find relevant URLs and general information.\n"
        "2. If an article or page seems highly relevant, use the scrape_webpage tool to read its detailed content.\n"
        "3. Always try to provide well-reasoned and detailed answers based on your findings. "
        "4. Summarize the information clearly and provide context.\n"
        "5. If answering specifically about a scientific article, extract key findings, methodologies, and conclusions.\n"
        "6. Answer in clear, professional English."
    )
    
    # Create the ReAct agent using LangGraph
    agent_executor = create_react_agent(llm, tools, prompt=system_message)
    
    return agent_executor
