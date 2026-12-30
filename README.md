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

Each JSONL line is a `BenchmarkTask` object. See `data/example_tasks.jsonl`.

## Metrics

The current implementation computes:
- task success rate,
- evidence support rate over claims with a known support label,
- claim accuracy over claims with a known correctness label.

Missing labels are excluded from the relevant denominator. The library intentionally does not infer truth from text.

## Research integrity

Do not report scores from the example dataset as research findings. It is a schema smoke-test fixture, not a representative benchmark. Publish empirical claims only after documenting dataset construction, annotation procedures, sample sizes, model versions, prompts, run conditions, and uncertainty.

## Roadmap

1. Define benchmark scope and annotation guidelines.
2. Construct and independently review a task dataset.
3. Add agent adapters and trace capture.
4. Run controlled, repeated experiments.
5. Analyse failure modes and publish results with limitations.

## Citation

A formal citation will be added after a stable research release. This repository is currently a research prototype, not a peer-reviewed publication.
