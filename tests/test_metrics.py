from agent_reliability_bench.metrics import evaluate_runs
from agent_reliability_bench.models import AgentRun, ClaimAssessment, SupportLabel


def test_metrics_use_only_labelled_claims() -> None:
    runs = [
        AgentRun(
            task_id="t1",
            succeeded=True,
            claims=[
                ClaimAssessment(claim="A", support=SupportLabel.SUPPORTED, correct=True),
                ClaimAssessment(claim="B", support=SupportLabel.UNSUPPORTED, correct=False),
                ClaimAssessment(claim="C"),
            ],
        ),
        AgentRun(task_id="t2", succeeded=False),
    ]
    result = evaluate_runs(runs)
    assert result.run_count == 2
    assert result.task_success_rate == 0.5
    assert result.evidence_support_rate == 0.5
    assert result.claim_accuracy == 0.5


def test_empty_runs_return_none_rates() -> None:
    result = evaluate_runs([])
    assert result.run_count == 0
    assert result.task_success_rate is None
    assert result.evidence_support_rate is None
    assert result.claim_accuracy is None
