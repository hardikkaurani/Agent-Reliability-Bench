# Evaluating Reliability and Evidence Grounding in Long-Horizon AI Agents: A Reproducible Evaluation Framework

**Author:** Hardik Kaurani  
**Affiliation:** MIT ADT University, Pune, India  
**Status:** Conceptual and methodological draft; not a completed empirical paper.

## Abstract

Large language model agents increasingly perform tasks involving retrieval, tool use, planning, and multi-step reasoning. Final-task success alone can conceal unsupported claims and intermediate execution failures. This work proposes a framework that evaluates task completion, claim correctness, evidence support, and execution traces as separate dimensions. The accompanying software prototype provides typed task and run schemas, JSONL loading, and transparent metric calculations. The framework has not yet been validated on a representative benchmark. No empirical performance claims are made in this draft.

## 1. Introduction

An agent can produce a plausible final answer despite relying on incorrect intermediate observations or unsupported claims. In long-horizon workflows, these errors may propagate across subsequent steps. Evaluations focused only on final outputs therefore provide an incomplete account of system reliability.

This work asks: **Do evidence-level and trace-level evaluations expose reliability failures that final-task success metrics miss?**

## 2. Proposed framework

The framework reports four dimensions separately:

1. Task success: whether the task's predefined success condition is met.
2. Claim correctness: whether assessed claims are factually correct.
3. Evidence support: whether claims are supported by the designated evidence corpus.
4. Execution traces: the sequence of actions, observations, and errors.

The dimensions should not be collapsed into a composite score without empirical justification.

## 3. Method

A benchmark task should specify an objective, authoritative evidence corpus, expected output, and success criteria. Agent runs should preserve model identifiers, prompts, tool configuration, intermediate actions, observations, and errors.

Claims should be annotated using a documented handbook. At least two independent annotators are recommended, with disagreements adjudicated. Evaluators should be calibrated on a separate development set.

## 4. Metrics

For a set of runs, task success rate is the number of successful runs divided by the total number of runs. Claim accuracy is the number of correct labelled claims divided by all claims with correctness labels. Evidence support rate is the number of fully supported labelled claims divided by all claims with support labels. Partially supported, unsupported, and contradicted labels should also be reported separately in the final study.

## 5. Experimental plan

The planned study compares direct LLM execution, retrieval-augmented generation, and tool-using agent workflows on a common task set. It will examine baseline performance, evidence grounding, and intermediate error propagation. Model versions, prompts, decoding parameters, dataset versions, sample sizes, and uncertainty estimates must be reported.

## 6. Limitations

The framework's validity depends on task representativeness, evidence quality, annotation consistency, and model coverage. Automated evaluators may introduce bias. Results on a bounded benchmark cannot establish universal agent reliability.

## 7. Conclusion

A robust evaluation of long-horizon agents should inspect not only whether a task was completed, but also whether claims were correct, evidence-backed, and produced through reliable execution. The proposed framework is a starting point for controlled empirical validation.

## References for literature review

The following references are starting points and must be checked against the original publications before submission:

- Lewis et al. (2020), “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.”
- Yao et al. (2023), “ReAct: Synergizing Reasoning and Acting in Language Models.”
- Schick et al. (2023), “Toolformer: Language Models Can Teach Themselves to Use Tools.”
- Liu et al. (2024), “AgentBench: Evaluating LLMs as Agents.”
- Mialon et al. (2023), “GAIA: A Benchmark for General AI Assistants.”

**Publication note:** This is not yet a validated research paper. Complete the literature review, dataset construction, experiments, annotation, and results before submitting it as empirical research.
