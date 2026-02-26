# 📊 Financial Document Analyzer

## 📌 Project Overview

The Financial Document Analyzer is a FastAPI-based backend application that processes uploaded financial PDF documents and generates structured investment insights using an AI agent powered by CrewAI and OpenAI.

The system allows users to:
- Upload financial PDF documents
- Analyze document content using an AI financial analyst agent
- Receive structured financial insights
- Persist analysis results in a database for future reference

---

## 🛠 Tech Stack

- Python
- FastAPI
- CrewAI
- OpenAI API
- LangChain (PDF Loader)
- SQLAlchemy
- SQLite
- Uvicorn

---

## 🐞 Bugs Found & Fixes

### 1️⃣ Invalid Tool Registration (Runtime Crash)

**Issue:**  
The agent was registering a raw Python function as a tool, which is no longer supported in newer CrewAI versions.

```python
tools=[FinancialDocumentTool.read_data_tool]

Error:

ValidationError: Input should be a valid dictionary or instance of BaseTool

Fix:
Converted the function into a proper BaseTool subclass and instantiated it correctly.

tools=[FinancialDocumentTool()]
2️⃣ Dependency Conflicts in requirements.txt

Issue:
The original project pinned many internal dependencies (e.g., opentelemetry, click, onnxruntime), causing pip dependency resolution failures.

Error:

ResolutionImpossible

Fix:
Simplified requirements.txt to include only top-level dependencies and allowed pip to auto-resolve compatible versions.

3️⃣ Uvicorn Not Recognized on Windows

Issue:
PowerShell could not recognize the uvicorn command.

Fix:
Used module-based execution:

python -m uvicorn main:app
4️⃣ Python 3.12 Reload Crash on Windows

Issue:
The --reload flag caused multiprocessing crashes on Windows.

Fix:
Ran the server without the reload flag:

python -m uvicorn main:app
5️⃣ Missing OpenAI API Key

Issue:
The application failed due to missing environment variables.

Fix:
Added .env configuration and loaded it using python-dotenv.

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone <your-repo-url>
cd financial-document-analyzer
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Create Environment File

Create a .env file in the project root:

OPENAI_API_KEY=your_openai_api_key_here
5️⃣ Run the Application
python -m uvicorn main:app
6️⃣ Open Swagger UI
http://127.0.0.1:8000/docs
📡 API Documentation
🔹 GET /

Returns server status.

Response:

{
  "message": "Financial Document Analyzer API is running"
}
🔹 POST /analyze

Analyzes an uploaded financial PDF document.

Request:

Method: POST

Content-Type: multipart/form-data

File: PDF document

Optional Form Field: query

Response:

{
  "status": "success",
  "analysis_id": 1,
  "filename": "report.pdf",
  "analysis": "Structured financial analysis..."
}
🗄 Database Integration (Bonus)

The application includes persistent storage using SQLite and SQLAlchemy.

Stored Data:

Uploaded file name

User query

AI-generated analysis

Timestamp

Benefits:

Persistent analysis history

Enables future analytics and reporting

Demonstrates real-world backend architecture

Database Details:

Database: SQLite

ORM: SQLAlchemy

Auto-created on first run (analysis.db)

🏗 Architecture Flow

User uploads PDF via API

FastAPI saves file temporarily

CrewAI agent reads document using a custom tool

AI generates financial insights

Results stored in database

Temporary file removed

Response returned to user

