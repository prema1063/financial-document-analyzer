from crewai.tools import BaseTool
from langchain_community.document_loaders import PyPDFLoader
import os


class FinancialDocumentTool(BaseTool):
    name: str = "Financial Document Reader"
    description: str = "Reads and extracts text from a financial PDF document."

    def _run(self, path: str) -> str:
        if not os.path.exists(path):
            return "File not found."

        loader = PyPDFLoader(path)
        pages = loader.load()

        text = ""
        for page in pages:
            text += page.page_content.strip() + "\n"

        return text