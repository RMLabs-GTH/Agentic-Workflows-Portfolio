import json
import os
import sys
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain.tools import tool

load_dotenv(find_dotenv())

# --- Mock Database Tools ---
DB_FILE = "orders.json"

def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@tool
def get_order_details(order_id: str):
    """Retrieves details for a specific order ID (e.g., status, price, item)."""
    db = load_db()
    order = db.get(order_id)
    if order:
        return json.dumps(order)
    return "Order ID not found."

@tool
def process_refund(order_id: str, reason: str = "Customer request"):
    """Processes a refund for a given order ID if it is eligible."""
    db = load_db()
    order = db.get(order_id)
    
    if not order:
        return "Order ID not found."
    
    if not order.get("eligible_for_refund"):
        return f"Order {order_id} is NOT eligible for refund. Please apologize to the customer."
    
    # Process "Refund"
    order["status"] = "refunded"
    order["refund_reason"] = reason
    save_db(db)
    
    return f"Refund successfully processed for Order {order_id}. Amount: ${order['price']}."

# --- Agent Setup ---

def main():
    print("🤖 Support Agent Online. (Type 'quit' to exit)")
    print("Test Order IDs: 101 (Eligible), 102 (Shipped/No Refund), 103 (Processing)\n")

    tools = [get_order_details, process_refund]

    api_key_openai = os.getenv("OPENAI_API_KEY", "")
    api_key_groq = os.getenv("GROQ_API_KEY", "")
    use_premium = "--premium" in sys.argv or "--openai" in sys.argv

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
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful Customer Support Agent for an electronics store."),
        ("system", "You have access to tools to look up orders and process refunds."),
        ("system", "Always check order details before taking action. Be polite and professional."),
        ("user", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    agent = create_tool_calling_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=False)

    while True:
        user_input = input("User: ")
        if user_input.lower() in ["quit", "exit"]:
            break
        
        try:
            print("Agent is thinking...", end="\r")
            result = agent_executor.invoke({"input": user_input})
            print(f"Agent: {result['output']}\n")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
