import json
import pytest

from agent_reliability_bench.dataset import load_jsonl


def test_load_jsonl(tmp_path) -> None:
    path = tmp_path / "tasks.jsonl"
    path.write_text(json.dumps({"task_id": "t1", "prompt": "Find the source."}) + "\n", encoding="utf-8")
    tasks = list(load_jsonl(path))
    assert len(tasks) == 1
    assert tasks[0].task_id == "t1"


def test_invalid_line_reports_line_number(tmp_path) -> None:
    path = tmp_path / "bad.jsonl"
    path.write_text('{"task_id": "ok", "prompt": "x"}\nnot-json\n', encoding="utf-8")
    with pytest.raises(ValueError, match=":2:"):
        list(load_jsonl(path))
