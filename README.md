# Autonomous Multi-Agent AI Research & Report Generation System

Enter a topic and six cooperating agents plan the research, search the web and arXiv, analyze the sources, check claims against retrieved passages and write a cited report, which you can download as a PDF.

**Live demo:** [your Streamlit link, or remove this line] · **Demo video:** [link]

![Report screenshot](docs/screenshots/report.png)

## Features
- Breaks a topic into research questions and search queries
- Collects web sources (Tavily) and academic papers (arXiv), labelled separately
- Retrieves the most relevant passages with embeddings and ChromaDB (RAG)
- Finds claims, groups them by theme and flags possible conflicts
- Fact checking in two steps: code confirms each quote appears in its source, then an LLM judges whether the quote supports the claim
- Report with abstract, methodology, findings, limitations and references
- PDF download, SQLite research history and graceful handling of API failures

## Architecture
```mermaid
flowchart LR
    A[Planner] --> B[Web research]
    B --> C[Academic research]
    C --> D[Analyst + RAG]
    D --> E[Fact checker]
    E -->|nothing verified, retry once| B
    E --> F[Report writer]
    F --> G[(SQLite + PDF)]
```
The workflow is built with LangGraph. If planning, searching or analysis fails, it stops and shows the error.

## Tech stack
Python 3.13 · Streamlit · LangGraph · Google Gemini API · Tavily API · arXiv API · BeautifulSoup · Sentence Transformers · ChromaDB · ReportLab · SQLite

## Run locally
```
git clone https://github.com/[YOUR_USERNAME]/ai-research-agent.git
cd ai-research-agent
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
python -m streamlit run app.py
```
On macOS or Linux, use `python3.13 -m venv .venv`, `source .venv/bin/activate` and `cp .env.example .env`. Add your own keys to `.env`; the free tiers of Tavily and Gemini are enough, but they have limits.

## Evaluation
One run on each of 5 topics, using the final code:

| Measure | Result |
|---|---|
| Runs that produced a report | 5 of 5 |
| Claims the automated checker marked fully supported | 22 of 33 (67%) |
| Average time per run | 65.0 seconds |
| Manual check of 5 citations | [X of 5 matched, fill in after checking] |

Results varied widely by topic (from 1 of 7 to 7 of 8 claims), and an earlier run on the healthcare topic scored higher. This is a small test, so don't treat it as a benchmark.

## Limitations
- "Supported" means the AI checker judged that a quote backs the claim. It does not mean the claim is true or the source reliable or relevant.
- Many web sources are company blogs, and arXiv papers may be preprints.
- Only the start of each web page and the abstract of each paper are analyzed.
- The narrative sections are AI-written and not fact-checked separately.
- Research history is shared by all users and may be erased when the hosted app restarts.
- Free API tiers can limit or delay requests.

## Project structure
`agents/` the six agents · `tools/` search, scraping, LLM and PDF helpers · `workflow/` LangGraph state and graph · `rag/` chunking and vector store · `database/` SQLite · `tests/` failure tests and evaluation script