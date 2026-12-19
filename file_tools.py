"""Read-only tools for a dedicated document workspace."""
import os
from pathlib import Path
import langroid as lr
from langroid.pydantic_v1 import Field


def workspace_path(path: str) -> Path:
    root = Path(os.getenv("FILE_SEARCH_WORKSPACE", "workspace")).resolve()
    target = (root / path).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Path must remain inside the workspace.")
    return target


class ListDirTool(lr.ToolMessage):
    request: str = "list_dir"
    purpose: str = "List directory contents inside the workspace."
    path: str = Field(..., description="Workspace-relative directory path.")

    def handle(self) -> str:
        try:
            return "\n".join(sorted(p.name for p in workspace_path(self.path).iterdir()))
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"


class ReadFileTool(lr.ToolMessage):
    request: str = "read_file"
    purpose: str = "Read a UTF-8 text document inside the workspace."
    path: str = Field(..., description="Workspace-relative document path.")

    def handle(self) -> str:
        try:
            return workspace_path(self.path).read_text(encoding="utf-8")
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"
