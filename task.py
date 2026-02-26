from crewai import Task
from agents import financial_analyst

analyze_financial_document = Task(
    description=(
        "Analyze the financial document located at {path}. "
        "Answer the user's query: {query}. "
        "Your analysis should include:\n"
        "- Revenue trends\n"
        "- Profitability\n"
        "- Risks\n"
        "- Investment outlook"
    ),
    expected_output=(
        "A structured, factual financial analysis strictly based on the document."
    ),
    agent=financial_analyst
)