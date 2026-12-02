# Trusted Entailment-Preserving Knowledge Graph Repair under SHACL Constraints

A master's research project for the Semantic Web course.

## Research Problem

Different additions and deletions of RDF triples can resolve the same SHACL constraint violation. However, minimizing the number of changes does not necessarily preserve trusted logical entailments or important query answers.

## Research Objective

This project aims to develop and evaluate a method for selecting repairs that considers:

- The number of added and deleted triples.
- The loss of trusted entailments.
- Newly introduced entailments from an independently defined forbidden set.
- The loss of priority query answers.

SHACL conformance and ontological consistency are mandatory requirements for every selected repair.

## Initial Scope

- Finite RDF graphs.
- OWL 2 RL reasoning.
- Non-recursive SHACL Core shapes.
- Initial focus on sh:minCount, sh:maxCount, sh:class, sh:datatype, and simple property paths.
- Changes to explicitly stored ABox triples only; the TBox and shapes remain fixed.
- SHACL validation over the OWL RL closure.
- A finite pool of permitted candidate additions.

## Current Status

The project is at the initial research stage. The goals for Weeks 1–2 are to review related work, implement a small working example, define research questions and hypotheses, and prepare an experimental protocol.

The proposed contribution will be assessed against existing research. No confirmed novelty or experimental improvement is claimed at this stage.

## Progress Tracking

Weekly research logs will document completed tasks, findings, encountered problems, and next steps.

## Planned Evaluation

The method will be compared with minimum-change and existing ASP-based repair approaches across at least two domains. Evaluation will consider entailment preservation, query-answer preservation, repair validity, edit cost, runtime, and memory use.
