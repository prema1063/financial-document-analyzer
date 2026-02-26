from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM
from tools import FinancialDocumentTool

llm = LLM(
    model="gpt-3.5-turbo",
    temperature=0.3
)

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents and provide investment insights.",
    backstory="You are an experienced CFA-certified financial analyst.",
    verbose=True,
    memory=True,
    tools=[FinancialDocumentTool()],   # ✅ instantiate tool properly
    llm=llm,
    allow_delegation=False
)