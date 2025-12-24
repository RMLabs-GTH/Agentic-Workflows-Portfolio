# 🎯 Autonomous Lead Enrichment Agent

This MVP demonstrates a **Sales Automation Workflow**. It takes a raw list of potential client domains/names and uses AI to "enrich" them with actionable data for sales teams.

### ⚡ workflow
1.  **Ingest**: Reads a CSV of target companies (`leads.csv`).
2.  **Research**: An Agent visits the company website (via Search) and analyzes their "About Us" page.
3.  **Qualify**: Uses LLM logic to score the lead (1-10) based on fit for your service.
4.  **Enrich**: Drafts a personalized 1-sentence "icebreaker" for a cold email.
5.  **Output**: Saves the enriched data to `enriched_leads.csv`.

### 🛠 Tech Stack
*   **LangChain** (Chains & Agents)
*   **Pandas** (Data Processing)
*   **OpenAI GPT-4o** (Lead Scoring & Copywriting)

### 🚀 Usage

1.  Add your leads to `leads.csv`.
2.  Run the enrichment loop:
    ```bash
    python enrich.py
    ```
