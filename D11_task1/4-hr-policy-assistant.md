# Proposal 4: HR Policy Q&A Assistant

| Numeric target | Build time | Business value |
|---|---|---|
| **Correct, cited answers ≥ 90%** | 4 weeks | Low: Helpful, but the time saved is small. |

## Problem
Employees ask HR the same questions about leave, benefits and travel. HR loses time and employees wait for answers that are already in policy documents.

## Approach
Retrieval-augmented generation: search the policy documents, then an LLM answers only from the retrieved text and cites it.

**Why:** Policies change often. Updating a search index is easy, while fine-tuning a model on policies is costly and gives no source to check.

## Data needed
About 50 current policy documents and 200 real questions with HR-approved answers for testing.

## Success metric
Correct, cited answers ≥ 90%. HR scores all 200 test answers. A correct answer must also cite the right section.

## Build plan
- Week 1: collect documents, write test set
- Week 2: indexing and retrieval
- Week 3: answer generation and refusals
- Week 4: HR review and pilot

## Trade-offs
- The LLM can still state things the source does not say
- Each question has a running API cost
- Outdated documents give outdated answers

## Biggest risk
Confident wrong answers. Mitigation: Show citations and refuse when no relevant passage is found.

## Human in the loop
Exceptions only: Sensitive or unanswered questions go to HR, because wrong advice on sensitive matters can harm an employee.

## Assumptions
- Documents are digital and approved
- Company permits an LLM service for this content
- Same policies apply to all employees
- HR can score the test set
