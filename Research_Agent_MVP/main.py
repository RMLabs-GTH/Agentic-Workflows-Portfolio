import os
import sys
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from colorama import Fore, Style, init

# Initialize colors
init(autoreset=True)

# Load environment variables (looks in current and parent dirs)
load_dotenv(find_dotenv())

def print_step(step_name, message):
    print(f"\n{Fore.CYAN}➤ {Style.BRIGHT}{step_name}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}{message}\n")

def main():
    # 2. Setup
    topic = sys.argv[1] if len(sys.argv) > 1 else "Trends in Agentic AI Workflows 2025"
    
    print_step("Initializing Research Agent", f"Target Topic: {topic}")

    # 3. Define Tools (Custom Clean Search to avoid HTTP/2 errors)
    from langchain.tools import tool
    from duckduckgo_search import DDGS

    @tool
    def search_tool(query: str):
        """Searches the web for the given query and returns a summary of results."""
        try:
            # We explicitly use a simple configuration to avoid HTTP/2 / TLS 1.3 protocol errors
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=5))
                if not results:
                    return "No results found."
                
                summary = []
                for r in results:
                    summary.append(f"Title: {r['title']}\nSource: {r['href']}\nSnippet: {r['body']}\n")
                return "\n---\n".join(summary)
        except Exception as e:
            return f"Search failed: {e}. Please try again later or use your internal knowledge."

    tools = [search_tool]

    # 4. Define LLM (Priority: Groq (Speed) -> OpenAI (Quality via flag) -> Local)
    use_premium = "--premium" in sys.argv or "--openai" in sys.argv
    api_key_openai = os.getenv("OPENAI_API_KEY", "")
    api_key_groq = os.getenv("GROQ_API_KEY", "")

    if use_premium and api_key_openai.strip():
        print_step("Model Selection", f"{Fore.GREEN}Using Cloud Model: GPT-4o (OpenAI)")
        llm = ChatOpenAI(model="gpt-4o", temperature=0)
    elif api_key_groq.strip():
        print_step("Model Selection", f"{Fore.CYAN}Using Fast Cloud Model: Llama 3-70b (Groq)")
        from langchain_groq import ChatGroq
        llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)
    elif api_key_openai.strip(): # Fallback to OpenAI if Groq missing but OpenAI present
         print_step("Model Selection", f"{Fore.GREEN}Using Cloud Model: GPT-4o (OpenAI) - (Groq Key missing)")
         llm = ChatOpenAI(model="gpt-4o", temperature=0)
    else:
        print_step("Model Selection", f"{Fore.YELLOW}Using Local Model: Llama 3.2 (No Cost)")
        try:
            from langchain_ollama import ChatOllama
            llm = ChatOllama(model="llama3.2", temperature=0)
        except ImportError:
            print(f"{Fore.RED}Error: Please install langchain-ollama")
            sys.exit(1)
    
    # 5. Define ReAct Prompt (Safer for Llama/Groq)
    from langchain.agents import create_react_agent
    from langchain_core.prompts import PromptTemplate

    template = '''You are a Senior Market Research Analyst. Your goal is to research the topic thoroughly and write a DETAILED, PROFESSIONAL REPORT.

You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I have gathered enough information. I will now write the final report.
Final Answer: 
# [Topic Name] - Market Research Report 2025

## Executive Summary
[Write a comprehensive summary of findings]

## Key Trends & Drivers
* [Trend 1]: [Detail]
* [Trend 2]: [Detail]
* [Trend 3]: [Detail]

## Strategic Implications
[Analysis of what this means for businesses]

## Conclusion
[Final thoughts]

Begin!

Question: {input}
Thought:{agent_scratchpad}'''

    prompt = PromptTemplate.from_template(template)

    agent = create_react_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)

    # 5. Execution
    print_step("Execution", "Agent is researched... (Local models may be slower)")
    
    try:
        result = agent_executor.invoke({"input": f"Research the following topic thoroughly: {topic}"})
        output_content = result["output"]
        
        # 6. Save Report
        filename = "market_research_report.md"
        with open(filename, "w") as f:
            f.write(output_content)
            
        print_step("Success", f"Report saved to {filename}")
        print("-" * 50)
        print(output_content)
        print("-" * 50)
        
    except Exception as e:
        print(f"{Fore.RED}An error occurred execution: {e}")
        if "ollama" in str(e).lower():
             print(f"{Fore.YELLOW}Tip: Make sure Ollama is running! Open a terminal and type 'ollama serve'")

if __name__ == "__main__":
    main()
