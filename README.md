# SmartHire — Agentic RAG HR Assistant

SmartHire is a production-ready, local-first monorepo for an Agentic RAG (Retrieval-Augmented Generation) HR Assistant. The system securely ingests HR documents, exposes intelligent agentic workflows for querying policies, and provides a polished UI—all running completely locally with no external cloud dependencies.

## Architecture & Tech Stack

This project adopts a Clean Architecture approach to ensure separation of concerns, scalability, and maintainability across four main pillars:

1. **Frontend (React + Vite)**: A modern, glassmorphism-inspired UI with a custom dark theme. Connects securely to the backend via Axios.
2. **Backend API (NestJS)**: Serves as the primary gateway. Handles user authentication (JWT), routing, and orchestrates requests between the frontend and the Python AI services.
3. **AI & RAG Service (Python FastAPI)**: Handles heavy AI/ML tasks, local LLM orchestration, and MCP integration.
   - **Ingestion Pipeline**: Apache Spark (PySpark) + `pdfplumber` for processing local PDFs.
   - **RAG Pipeline**: LangChain + PGVector for intelligent context retrieval and generation.
   - **Agent Engine**: LangGraph DAG-based decision engine for interpreting intent and routing queries securely.
   - **MCP Server**: Implements the Model Context Protocol to expose the knowledge base as an interoperable tool.
4. **Data Layer (Dockerized)**: Completely local-first infrastructure utilizing PostgreSQL with the `pgvector` extension for both relational data and vector embeddings.

## Project Structure

```text
smarthire/
├── backend-nestjs/       # NestJS Gateway & Auth service
├── frontend-react/       # React + Tailwind frontend UI
├── rag-service-python/   # Python AI core
│   ├── app/              # FastAPI REST endpoints
│   ├── agent/            # LangGraph DAG routing logic
│   ├── ingestion/        # PySpark PDF ingestion pipeline
│   ├── mcp_integration/  # Model Context Protocol (MCP) server & client
│   └── rag_pipeline/     # LangChain generation & PGVector retrieval
├── data/                 # Local volume mounts for database storage
├── docker/               # Docker Compose infrastructure configurations
├── docs/                 # Documentation directory
├── .env.example          # Environment variables template
└── .gitignore            # Monorepo ignore rules
```

## Getting Started

### 1. Prerequisites
Ensure you have the following installed on your host machine:
- Docker and Docker Compose
- Node.js (v20+)
- Python (v3.11+)

### 2. Environment Setup
Clone the repository and prepare the configuration:
```bash
cp .env.example .env
```
*(Optionally tweak the `.env` to configure your specific local LLM settings.)*

### 3. Start Local Infrastructure
Boot up the PostgreSQL (pgVector) database, the Python RAG service, and the NestJS backend via Docker:
```bash
cd docker
docker-compose up --build -d
```
*Note: Make sure your local LLM (e.g., Ollama running `llama3`) is active on your host if configured for local embeddings and generation.*

### 4. Run the Frontend
In a new terminal, install dependencies and start the React application:
```bash
cd frontend-react
npm install
npm run dev
```
Navigate to **`http://localhost:5173`** to access the SmartHire Assistant. 
> **Demo Credentials**: Username: `admin` | Password: `password`

## Key Subsystems Detailed

### Data Ingestion (PySpark)
Located in `rag-service-python/ingestion/`. Drop HR PDFs into the `data/` folder and run `spark_pipeline.py` to chunk and structure documents securely on your local machine.

### Agentic Flow (LangGraph)
Located in `rag-service-python/agent/`. A strict DAG workflow that routes user queries dynamically: deciding between fetching documents via RAG, asking for clarification, providing a direct answer, or escalating urgent issues directly to human HR.

### Model Context Protocol (MCP)
Located in `rag-service-python/mcp_integration/`. Exposes the RAG pipeline over `stdio` as a standardized tool (`hr_knowledge_search`) allowing any MCP-compatible external AI agent (like Claude Desktop) to query the HR knowledge base seamlessly.
