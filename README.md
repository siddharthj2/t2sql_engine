# Text2SQL RAG Application

A full-stack application that allows users to query a PostgreSQL database using natural language. It leverages Retrieval-Augmented Generation (RAG) to understand the database schema and Azure OpenAI to generate and execute SQL queries.

## 🏗 Architecture

The application consists of three main services:

1.  **Frontend (React)**: User interface for chatting with the bot.
2.  **Backend (Node.js/Express)**: API Gateway that proxies requests to the LLM service.
3.  **LLM Service (Python/FastAPI)**: The core intelligence engine handling:
    *   **Intent Classification**: Distinguishes between general chat and data queries.
    *   **RAG**: Retrieves relevant table schemas from a Vector DB (Chroma).
    *   **SQL Generation**: Converts natural language to SQL.
    *   **SQL Execution**: Safely executes queries on PostgreSQL.
    *   **Response Generation**: Summarizes results in natural language.

## 🚀 Prerequisites

-   **Node.js** (v16+)
-   **Python** (v3.10+)
-   **PostgreSQL** Database
-   **Azure OpenAI** Access

## 🛠 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd text2sqlRag
```

### 2. LLM Service (Python)
```bash
cd llm_service
# Create virtual environment (optional but recommended)
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup Environment Variables
# Create a .env file in llm_service/ based on the example
```

**`llm_service/.env` Example:**
```ini
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=your_endpoint
AZURE_OPENAI_API_VERSION=2024-12-01-preview
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=your_db
POSTGRES_HOST=your_host
POSTGRES_PORT=5432
POSTGRES_SSLMODE=require
CHROMA_PERSIST_DIRECTORY=./chroma_db
```

### 3. Backend (Node.js)
```bash
cd ../backend
npm install
# Create a .env file
```
**`backend/.env` Example:**
```ini
PORT=3001
LLM_SERVICE_URL=http://localhost:8000
```

### 4. Frontend (React)
```bash
cd ../frontend
npm install
```

## 🏃‍♂️ Running the Application

You need to run all three services simultaneously in separate terminals.

**Terminal 1: LLM Service**
```powershell
# From project root
$env:PYTHONPATH="."; python llm_service/app.py
```

**Terminal 2: Backend**
```powershell
cd backend
npm start
```

**Terminal 3: Frontend**
```powershell
cd frontend
npm start
```

Access the application at **http://localhost:3000**.

## 🧠 Database Indexing

If you update the schema (`llm_service/metadata/logical_schema.json`), you must regenerate the vector embeddings:

```powershell
# From project root
$env:PYTHONPATH="."; python llm_service/rag/indexer.py
```

## 📂 Project Structure

```
text2sqlRag/
├── frontend/           # React Application
├── backend/            # Node.js Express API
├── llm_service/        # Python FastAPI RAG Service
│   ├── agents/         # AI Logic (SQL Gen, Execution, etc.)
│   ├── prompts/        # Text Prompts for LLM
│   ├── rag/            # Vector DB & Embedding Logic
│   ├── db/             # Database Connection
│   └── metadata/       # Logical Schema JSON
└── scripts/            # Verification & Utility Scripts
```
