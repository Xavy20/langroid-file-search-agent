from unittest.mock import patch, Mock
import pytest
from file_tools import ListDirTool, ReadFileTool
from file_search_agent import run_file_search
from search_tool import FileSearchTool


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    root = tmp_path / "workspace"
    root.mkdir()
    (root / "jazz.md").write_text("Jazz piano improvisation", encoding="utf-8")
    monkeypatch.setenv("FILE_SEARCH_WORKSPACE", str(root))
    return root


def test_read_and_list(workspace):
    assert ListDirTool(path=".").handle() == "jazz.md"
    assert ReadFileTool(path="jazz.md").handle() == "Jazz piano improvisation"


def test_outside_workspace(workspace):
    assert ReadFileTool(path="../secret.txt").handle().startswith("Error:")
    assert ListDirTool(path="..").handle().startswith("Error:")


@patch("file_search_agent.lr.Task")
@patch("file_search_agent.create_file_search_agent")
def test_search(agent, task, workspace):
    task.return_value.run.return_value = Mock(content="jazz.md: piano")
    assert run_file_search(".", "piano") == "jazz.md: piano"
    assert "piano" in task.return_value.run.call_args.args[0]


@patch("file_search_agent.lr.Task")
@patch("file_search_agent.create_file_search_agent")
def test_no_matches(agent, task, workspace):
    task.return_value.run.return_value = Mock(content="")
    assert run_file_search(".", "astronomy") == ""


@patch("search_tool.run_file_search", return_value="jazz.md")
def test_delegation(search):
    assert FileSearchTool(directory=".", query="jazz").handle() == "jazz.md"
    search.assert_called_once_with(".", "jazz")
