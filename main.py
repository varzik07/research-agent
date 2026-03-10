import os
os.environ['KMP_DUPLICATE_LIB_OK'] = 'True'
from dotenv import load_dotenv
from agent import create_research_agent

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    # Check if OPENAI_API_KEY is set
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not found. Please add your API key to the .env file.")
        print("(You can use '.env.example' as a template)")
        return
        
    print("=" * 60)
    print("🌐 Welcome to the Web Research Agent!")
    print("I can search the internet, read articles, and provide summaries.")
    print("Type 'quit' or 'exit' to stop.")
    print("=" * 60)
    
    # Initialize the agent
    api_key = os.getenv("OPENAI_API_KEY")
    agent = create_research_agent(api_key=api_key)
    
    while True:
        user_input = input("\nSiz: ")
        if user_input.lower() in ['quit', 'exit']:
            print("Goodbye!")
            break
            
        if not user_input.strip():
            continue
            
        try:
            print("\nAgent is thinking and searching...\n")
            
            # Formulate the input for the langgraph agent
            inputs = {"messages": [("user", user_input)]}
            
            # Stream the events slightly to show progress (optional, but using invoke for simplicity here)
            response = agent.invoke(inputs, config={"recursion_limit": 50})
            
            # Output the agent's final message
            print(f"🤖 Agent:\n{response['messages'][-1].content}")
            
        except Exception as e:
            print(f"\nAn error occurred: {str(e)}")

if __name__ == "__main__":
    main()
