# AgentReliabilityBench

A research prototype for evaluating reliability in multi-step AI agents, with emphasis on evidence grounding, execution traces, consistency, and recovery.

**Status:** Early research infrastructure. This repository does not contain validated benchmark results or establish that the proposed metrics are empirically valid.

## Research question

How can long-horizon AI agents be evaluated beyond final-task completion, particularly with respect to evidence support and intermediate execution correctness?

## Current scope

- Typed benchmark task and execution-trace schemas.
- JSONL dataset loading with validation.
- Transparent metric calculations for task success and evidence support.
- Unit tests for deterministic components.

## Quick start

Requires Python 3.12+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Dataset format
