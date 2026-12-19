# AI File Search Agent with Langroid

A Python project demonstrating LLM-assisted document discovery and delegation to a specialized search agent.

## Architecture
```mermaid
flowchart TD
 U[User or parent agent] --> T[FileSearchTool]
 T --> A[Fresh search agent]
 A --> L[List directory]
 A --> R[Read text file]
 L --> A
 R --> A
 A --> D[DoneTool results]
```

The agent explores directories, reads text documents, evaluates relevance to a natural-language query and returns matching filenames with explanations. No matches are represented by an empty string. This is agent-driven retrieval, not a vector database or embedding-based RAG system.

## Setup
Use Python 3.11+ in an activated virtual environment.

```bash
pip install -e .
```

Copy .env.example to .env and configure your own authorized model and API credentials. Run from the repository root:

```bash
python file_search_agent.py . "jazz piano"
python -m pytest -v
```

The search command requires a working model endpoint and may incur provider charges. Unit tests use mocks and temporary files without live API requests.

## Sample corpus
The workspace contains original short demonstration documents about classical music, jazz and budgeting. For the example query, jazz.md is an expected relevant result, not a verified model output.

## Design and limitations
A fresh agent is created per request to avoid shared conversation history. Only read-only tools are enabled. Resolved paths must remain inside the configured workspace. These are basic local-demo safeguards, not a hardened sandbox. Use only non-sensitive documents: their contents may be transmitted to the model provider. Search coverage and relevance depend on the model and are not guaranteed. No live API calls or tests have been executed for this portfolio adaptation.

## Skills
Python, Langroid, agent delegation, LLM tool calling, document retrieval, task orchestration and automated testing.

## Academic context
Adapted from completed university coursework. Portfolio documentation, sample documents, CLI, workspace checks and mock-based tests were prepared with AI assistance.
