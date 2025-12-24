# 🕵️‍♂️ Autonomous Market Research Agent

This is an MVP (Minimum Viable Product) of an autonomous AI agent designed to conduct deep market research on any given topic.

It uses a multi-step **Agentic Workflow** to:
1.  **Plan**: Analyze the user's request and check for missing information.
2.  **Search**: Use search tools (DuckDuckGo/Tavily) to gather real-time data.
3.  **Synthesize**: Aggregate multiple sources into a coherent narrative.
4.  **Report**: Generate a professional markdown report with references.

## 🏗 Architecture
Built using:
*   **Python 3.10+**
*   **LangChain** (for orchestration)
*   **OpenAI GPT-4o** (for reasoning)
*   **DuckDuckGo Search** (for browsing)

## 🚀 Quick Start

### Prerequisites
*   Python installed
*   OpenAI API Key

### Installation

1.  Clone the repo:
    ```bash
    git clone https://github.com/your-username/research-agent-mvp.git
    cd research-agent-mvp
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Set up environment:
    ```bash
    export OPENAI_API_KEY="sk-..."
    ```

### Usage

Run the agent with a topic:

```bash
python main.py "The future of AI Agent adoption in SMBs 2024-2025"
```

The agent will print its thinking process to the console and save a final report to `report.md`.
