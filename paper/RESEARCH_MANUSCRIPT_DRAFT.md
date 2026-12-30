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
