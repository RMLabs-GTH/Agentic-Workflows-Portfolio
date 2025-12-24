import pandas as pd
import os
import sys
import json
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

# Load env
load_dotenv(find_dotenv())

# Define output structure
class LeadInfo(BaseModel):
    summary: str = Field(description="One sentence summary of what the company does")
    lead_score: int = Field(description="Score 1-10 on how tech-forward/modern the company is")
    icebreaker: str = Field(description="A personalized opening line for a cold email referencing their specific product")

def main():
    # Load Data
    input_file = "leads.csv"
    output_file = "enriched_leads.csv"
    
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
        return

    print(f"Loaded {len(df)} leads to enrich.\n")
    
    # Setup Tools (Custom Search to avoid protocol errors)
    from langchain.tools import tool
    from duckduckgo_search import DDGS

    @tool
    def search_tool(query: str):
        """Searches the web for help with lead enrichment."""
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=3))
                return "\n\n".join([f"Snippet: {r['body']}" for r in results]) if results else "No results."
        except Exception as e:
            return f"Search error: {e}"

    search = search_tool
    
    # Hybrid LLM Selection
    use_premium = "--premium" in sys.argv or "--openai" in sys.argv
    api_key_openai = os.getenv("OPENAI_API_KEY", "")
    api_key_groq = os.getenv("GROQ_API_KEY", "")

    if use_premium and api_key_openai.strip():
        print("Using Cloud Model: GPT-4o (OpenAI)")
        llm = ChatOpenAI(model="gpt-4o", temperature=0)
    elif api_key_groq.strip():
        print("Using Fast Cloud Model: Llama 3.1 8B (Groq)")
        from langchain_groq import ChatGroq
        llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)
    elif api_key_openai.strip():
        print("Using Cloud Model: GPT-4o (OpenAI) - (Groq Key missing)")
        llm = ChatOpenAI(model="gpt-4o", temperature=0)
    else:
        print("Using Local Model: Llama 3.2 (No Cost)")
        from langchain_ollama import ChatOllama
        llm = ChatOllama(model="llama3.2", temperature=0)
        
    parser = JsonOutputParser(pydantic_object=LeadInfo)
    
    prompt = ChatPromptTemplate.from_template(
        """
        You are a Sales Research AI.
        
        Task: Analyze the company '{company}' (Website: {website}).
        
        Search Results about the company:
        {search_results}
        
        Based on this, generate a lead profile.
        {format_instructions}
        """
    )
    
    chain = prompt | llm | parser

    results = []
    
    for index, row in df.iterrows():
        company = row['Company']
        website = row['Website']
        print(f"🔎 Enriching: {company}...")
        
        # 1. Search Manual Step (Simulating Agent browsing)
        try:
            search_query = f"{company} {website} what do they do company overview"
            search_data = search.invoke(search_query)
            
            # 2. Synthesize
            response = chain.invoke({
                "company": company,
                "website": website,
                "search_results": search_data,
                "format_instructions": parser.get_format_instructions()
            })
            
            # Merge output with original data
            enriched_row = row.to_dict()
            enriched_row.update(response)
            results.append(enriched_row)
            print(f"   ✅ Score: {response['lead_score']}/10 | Icebreaker: {response['icebreaker']}\n")
            
        except Exception as e:
            print(f"   ❌ Failed: {e}")
            
    # Save
    enriched_df = pd.DataFrame(results)
    enriched_df.to_csv(output_file, index=False)
    print(f"Done! Saved enriched data to {output_file}")

if __name__ == "__main__":
    main()
