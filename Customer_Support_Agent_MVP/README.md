# 🎧 Autonomous Customer Support Agent

This MVP demonstrates a **Task-Oriented Agent** capable of taking actions on behalf of a user. unlike a standard Chatbot, this agent has "Tools" (functions) it can call to modify a database.

### 🤖 Capabilities
1.  **Look up Orders**: Can query a mock database to find order status.
2.  **Process Refunds**: If an order is eligible (e.g., status is "delivered" but within 30 days), it can process a refund.
3.  **Update Address**: Can modify shipping details for pending orders.

### 🧠 Logic Flow
*   User: "I want a refund for order #123."
*   Agent: *Calls `get_order_details(123)`* -> Sees order is "Delivered".
*   Agent: *Calls `process_refund(123)`* -> Updates DB.
*   Agent: "I have processed your refund of $50. It should arrive in 3-5 days."

### 🛠 Tech Stack
*   **LangChain** (Tool Calling Agent)
*   **SQLite** (Mock Database, implemented as a JSON file for simplicity)
*   **OpenAI GPT-4o**

### 🚀 Usage

Run the interactive CLI chat:
```bash
python support_agent.py
```
