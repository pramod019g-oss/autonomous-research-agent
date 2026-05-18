import os
from openai import OpenAI

client = OpenAI()


def llm(system: str, user: str, max_tokens: int = 1500) -> str:
    """Simple LLM call helper."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user}
        ],
        temperature=0.3,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content.strip()


def web_search(query: str) -> str:
    """
    Simulates web search using GPT-4 knowledge.
    In production, replace with: Tavily, SerpAPI, or Bing Search API.
    """
    return llm(
        system="""You are a web search engine. Given a search query, return realistic, 
        factual search results as if you retrieved them from the web. 
        Include specific facts, numbers, recent developments, and cite sources naturally.
        Format as 3-4 paragraphs of search result content.""",
        user=f"Search query: {query}",
        max_tokens=800
    )


def plan_research(topic: str, max_searches: int) -> list:
    """Generate focused research questions for the topic."""
    response = llm(
        system=f"""You are a research strategist. Generate exactly {max_searches} 
        specific, focused research questions for the given topic.
        Each question should explore a different angle.
        Return ONLY a numbered list, one question per line.""",
        user=f"Research topic: {topic}"
    )
    questions = []
    for line in response.strip().split("\n"):
        line = line.strip()
        if line and line[0].isdigit():
            # Remove numbering
            q = line.split(".", 1)[-1].strip()
            if q:
                questions.append(q)
    return questions[:max_searches]


def extract_insights(question: str, search_result: str) -> str:
    """Extract key insights from a search result."""
    return llm(
        system="""You are a research analyst. Extract the most important insights, 
        facts, and findings from the search result. Be specific and concise.
        Format as bullet points.""",
        user=f"""Research question: {question}

Search result:
{search_result}

Extract key insights:""",
        max_tokens=500
    )


def synthesize_report(topic: str, questions: list, insights: list) -> str:
    """Synthesize all insights into a structured research report."""
    qa_pairs = "\n\n".join([
        f"**Q: {q}**\n{i}" for q, i in zip(questions, insights)
    ])

    return llm(
        system="""You are an expert research writer. Write a comprehensive, 
        well-structured research report in markdown format.
        Include: Executive Summary, Key Findings, Detailed Analysis sections, 
        Implications, and Conclusion. Use headers, bullet points, and clear prose.
        Make it professional and insightful.""",
        user=f"""Research Topic: {topic}

Research findings:
{qa_pairs}

Write the full research report:""",
        max_tokens=2000
    )


def run_research(topic: str, max_searches: int, update_fn=None) -> dict:
    """Main research agent loop."""

    # Step 1: Plan
    if update_fn:
        update_fn("🧠 Planning research questions...", 10)
    questions = plan_research(topic, max_searches)

    # Step 2: Search + Extract
    insights = []
    for i, question in enumerate(questions):
        pct = 10 + int((i + 1) / len(questions) * 60)
        if update_fn:
            update_fn(f"🔍 Researching: {question[:60]}...", pct)

        search_result = web_search(question)
        insight = extract_insights(question, search_result)
        insights.append(insight)

    # Step 3: Synthesize
    if update_fn:
        update_fn("📝 Writing research report...", 85)
    report = synthesize_report(topic, questions, insights)

    # Count sections in report
    sections = [line for line in report.split("\n") if line.startswith("## ")]

    return {
        "report": report,
        "questions": questions,
        "insights": insights,
        "questions_count": len(questions),
        "searches_count": len(questions),
        "insights_count": len(insights),
        "sections_count": len(sections)
    }
