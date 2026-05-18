# 🔬 Autonomous Research Agent

An AI agent that autonomously plans research questions, searches for information, extracts insights, and synthesizes a full research report — all from a single topic input.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red)

## 🚀 Features

- 🧠 Auto-generates focused research questions from a topic
- 🔍 Searches and extracts insights for each question
- 📝 Synthesizes a full structured markdown report
- 📥 Download the report as a `.md` file
- ⚙️ Configurable research depth (Quick / Standard / Deep)
- 📊 Live progress tracking with step-by-step logs

## 🧠 What You Learn

| Topic | Concept |
|-------|---------|
| Agent Loop | Plan → Search → Extract → Synthesize |
| Tool Use | Web search as an agent tool |
| Prompt Chaining | Multi-step LLM pipelines |
| Report Generation | Structured markdown output |

## 💡 Agent Loop

```
Topic Input
    ↓
🧠 Plan: Generate N research questions
    ↓
🔍 For each question:
      → Web Search
      → Extract key insights
    ↓
📝 Synthesize: Write full research report
    ↓
📥 Download as Markdown
```

## ⚙️ Setup

```bash
git clone https://github.com/pramod019g-oss/autonomous-research-agent.git
cd autonomous-research-agent
pip install -r requirements.txt
cp .env.example .env
# Add your OpenAI API key to .env
streamlit run app.py
```

### Optional: Real Web Search
Replace the simulated search with Tavily API for live results:
```bash
pip install tavily-python
```
Then add `TAVILY_API_KEY` to `.env` and update `web_search()` in `researcher.py`.

## 📁 Project Structure

```
autonomous-research-agent/
├── app.py          # Streamlit UI with progress tracking
├── researcher.py   # Agent loop: plan, search, extract, synthesize
├── requirements.txt
├── .env.example
└── README.md
```

## 🗺️ Part of 30 AI Projects Series

**Project 9/30** in the [AI Engineer Projects](https://github.com/pramod019g-oss) series.

| # | Project | Topic |
|---|---------|-------|
| 01 | [Resume Analyzer](https://github.com/pramod019g-oss/resume-analyzer) | Prompt engineering |
| 02 | [YouTube Summarizer](https://github.com/pramod019g-oss/youtube-summarizer) | Summarization |
| 03 | [PDF Chat RAG](https://github.com/pramod019g-oss/pdf-chat-rag) | Basic RAG |
| 04 | [Multi-Doc RAG](https://github.com/pramod019g-oss/multi-doc-rag) | Multi-source RAG |
| 05 | [Hybrid Search](https://github.com/pramod019g-oss/hybrid-search) | BM25 + Vector |
| 06 | [AI Contract Reviewer](https://github.com/pramod019g-oss/ai-contract-reviewer) | Document understanding |
| 07 | [Chatbot with Memory](https://github.com/pramod019g-oss/chatbot-with-memory) | Redis memory |
| 08 | [LangGraph Multi-Agent](https://github.com/pramod019g-oss/langgraph-multi-agent) | Agent orchestration |
| 09 | Autonomous Research Agent ← you are here | Agent loop + tool use |
