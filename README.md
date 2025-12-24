# Agentic Workflows Portfolio 🤖

A collection of high-impact AI Agentic Workflows designed for Small-to-Medium Businesses (SMBs). This repository demonstrates the 3-Layer Architecture (Directive, Orchestration, Execution) and uses a hybrid LLM backend.

## 📁 Included Agencies

### 1. [Autonomous Research Agent](./Research_Agent_MVP)
* **Goal**: Scrapes the web to generate comprehensive market research reports.
* **Tech**: Python, LangChain, DuckDuckGo, Groq (Llama 3.3).

### 2. [Lead Enrichment & Scoring Agent](./Lead_Enrichment_MVP)
* **Goal**: Research companies from a lead list, score them 1-10, and write personalized icebreakers.
* **Tech**: Python, Pandas, Groq, LangChain.

### 3. [Intelligent Customer Support Agent](./Customer_Support_Agent_MVP)
* **Goal**: Interactive agent that can look up orders and process refunds from a database.
* **Tech**: Python, LangChain, Tool-calling LLMs.

---

## 🚀 How to Run

1. **Clone this repo**:
   ```bash
   git clone [your-repo-url]
   ```

2. **Setup Keys**:
   * Rename `.env.example` to `.env`.
   * Add your **OpenAI** or **Groq** API keys.

3. **Install Requirements**:
   ```bash
   pip install -r Research_Agent_MVP/requirements.txt
   ```

4. **Run an Agent**:
   ```bash
   cd Research_Agent_MVP
   python main.py "The future of AI Agents"
   ```

---

## 🛠 Features
* **Hybrid LLM Backend**: Priority check for Groq (Fast/Free) -> OpenAI (Premium).
* **Deterministic Logic**: Separates instructions (Directives) from execution (Python).
* **Production Ready**: Structured outputs (.md or .csv).
