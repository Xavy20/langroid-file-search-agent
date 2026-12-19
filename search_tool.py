"""Delegate document retrieval to a fresh specialized agent."""
import langroid as lr
from langroid.pydantic_v1 import Field
from file_search_agent import run_file_search


class FileSearchTool(lr.ToolMessage):
    request: str = "file_search"
    purpose: str = "Delegate a document relevance search to a specialized agent."
    query: str = Field(..., description="Keywords or topics to search for.")
    directory: str = Field(..., description="Workspace-relative directory.")

    def handle(self) -> str:
        try:
            return run_file_search(self.directory, self.query)
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"
