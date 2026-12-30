from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Sequence

from .models import AgentRun, SupportLabel


@dataclass(frozen=True)
class EvaluationMetrics:
    run_count: int
    task_success_rate: float | None
    evidence_support_rate: float | None
    claim_accuracy: float | None


def _ratio(numerator: int, denominator: int) -> float | None:
    return numerator / denominator if denominator else None


def evaluate_runs(runs: Sequence[AgentRun]) -> EvaluationMetrics:
    labelled_support = [
        claim for run in runs for claim in run.claims if claim.support is not None
    ]
    labelled_correctness = [
        claim for run in runs for claim in run.claims if claim.correct is not None
    ]

    supported = sum(
        claim.support == SupportLabel.SUPPORTED for claim in labelled_support
    )
    correct = sum(claim.correct is True for claim in labelled_correctness)

    return EvaluationMetrics(
        run_count=len(runs),
        task_success_rate=_ratio(sum(run.succeeded for run in runs), len(runs)),
        evidence_support_rate=_ratio(supported, len(labelled_support)),
        claim_accuracy=_ratio(correct, len(labelled_correctness)),
    )
