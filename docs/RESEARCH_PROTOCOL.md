# Research protocol (pre-registration draft)

## Status

This is a protocol draft. It is not evidence of completed experiments.

## Primary question

Do evaluation dimensions that inspect evidence support and intermediate execution traces reveal reliability failures that final-task success alone misses?

## Planned study

1. Define a bounded task domain and inclusion/exclusion criteria.
2. Build a dataset with authoritative source documents and reference answers.
3. Have at least two annotators independently label claim correctness and evidence support; adjudicate disagreements.
4. Compare at least two agent configurations under the same task and tool constraints.
5. Repeat stochastic runs where feasible and report uncertainty.
6. Preserve prompts, model identifiers, parameters, timestamps, traces, and dataset version.

## Primary outcomes

- Task success rate.
- Claim accuracy.
- Evidence support rate.

## Secondary outcomes

- Unsupported-claim rate.
- Contradiction rate.
- Step-level failure categories.
- Recovery success, defined before annotation.

## Validity safeguards

- Do not use model-generated labels as the sole ground truth.
- Separate evaluator development data from final evaluation data.
- Report missing labels and denominators.
- Do not tune prompts on the held-out evaluation set.
- Publish limitations and negative results.

## Open decisions

The task domain, sample size, annotation handbook, agent implementations, statistical analysis plan, and baseline model selection must be finalized before confirmatory experiments.
