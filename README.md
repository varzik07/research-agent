# AI Web Research Agent

A powerful autonomous research assistant built with **LangChain**, **LangGraph**, and **OpenAI**. This agent can search the internet, browse specific webpages using BeautifulSoup, and synthesize information to answer complex questions or summarize scientific articles.

## 🚀 Features

- **Autonomous Search**: Uses DuckDuckGo to find the most relevant information.
- **Web Scraping**: Navigates to discovered URLs to extract full text content.
- **Intelligent Synthesis**: Powered by GPT-4o-mini to reason through multiple search results.
- **Docker Support**: Easy deployment using containerization.

## 🛠️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/varzik07/research-agent.git
cd research-agent
```

### 2. Setup Environment Variables
Create a `.env` file from the template:
```bash
cp .env.example .env
```
Open `.env` and add your OpenAI API Key:
```env
OPENAI_API_KEY=your_sk_key_here
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 💻 Usage

Run the agent directly from your terminal:
```bash
python main.py
```

## 🐳 Docker Usage

If you prefer using Docker:

1. **Build the image**:
   ```bash
   docker build -t research-agent .
   ```

2. **Run the container**:
   ```bash
   docker run -it --env-file .env research-agent
   ```

## 🔧 Technologies Used

- **Framework**: [LangChain](https://github.com/langchain-ai/langchain) & [LangGraph](https://github.com/langchain-ai/langgraph)
- **LLM**: OpenAI GPT-4o-mini
- **Search**: DuckDuckGo Search
- **Scraping**: BeautifulSoup4 & Requests
