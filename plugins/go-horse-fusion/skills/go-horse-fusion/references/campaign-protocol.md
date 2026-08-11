# Go-Horse Fusion campaign protocol

## Operating objective

Optimize for completed, reviewable milestones per unit of time and context. Preserve one source writer, focused independent review, acceptance evidence, and recoverable commits. Remove repeated intent gates, separate plan ownership, mandatory handovers, broad reconnaissance, and LOW-only correction loops.

## Seats

| Seat | Model and effort | Responsibility |
|---|---|---|
| Lead | current primary session | Scope, autonomous decisions, routing, gates, commits, reports |
| Writer | `gpt-5.6-terra` / medium | Sole source writer; tests and implementation evidence |
| Milestone reviewer | `gpt-5.6-sol` / xhigh | Blind review of the actual milestone diff |
| Plan reviewer | `gpt-5.6-sol` / high | Only for risky architecture/interface plans |
| Safety reviewer | `gpt-5.6-sol` / max | One narrow terminal review when safety rules trigger it |

Do not swap the writer silently. A review seat may be omitted when the task is purely mechanical and deterministic gates completely cover it.

## Campaign admission

Confirm from local evidence:

- project root and applicable instructions;
- requested outcome and authorization boundaries;
- dirty-tree ownership;
- milestone source of truth;
- required tools and acceptance environments;
- whether commit, push, publish, deploy, or external writes are authorized.

Write a short campaign record. User confirmation is not required when the request already establishes scope and authority and local evidence resolves the rest.

## Milestone preparation

The lead creates a compact milestone brief containing:

- outcome and non-goals;
- exact owned files or modules where discoverable;
- invariants and project rules;
- acceptance tests and evidence paths;
- known dirty-tree exclusions;
- no-commit/no-push constraint for the writer.

Ask Sol/high to review the brief only when wrong planning could change architecture, ABI, public compatibility, data integrity, security, or safety. Fix demonstrated HIGH or MEDIUM plan problems directly in the brief. Do not iterate on style.

## Implementation

Start one Terra Medium session using `scripts/run_terra.py`; reuse its session state for all correction work in that milestone. The writer may inspect and edit only in scope, run explicitly required checks, and save verbose logs to the artifact directory. It reports changed files, test results, deviations, and remaining risks.

The lead performs a bounded diff check before review. Return obvious omissions to the same Terra Medium writer immediately; do not spend a Sol review on an incomplete snapshot.

## Review and correction

Pause the writer. Give a fresh Sol/xhigh reviewer the milestone brief, repository rules, writer summary, and actual working tree. Withhold prior opinions and expected findings.

Apply `review-contract.md`. Return all HIGH and MEDIUM findings and their fixes to the same Terra Medium session. Include LOW findings for awareness but do not require LOW fixes. Reuse the same reviewer after corrections.

Ordinary limit: two review-correction rounds. If a material issue remains, the lead decomposes it into one smaller correction brief and obtains one terminal review. Stop only when the remaining issue needs a user-owned architecture or authorization decision.

## Gates, commit, and report

On the final live tree, the lead independently runs required acceptance gates. Environmental failures are evidence, not passes. A milestone may be committed only when required gates pass or the user's confirmed contract explicitly defines a documented partial disposition.

Stage explicit campaign-owned paths. Inspect the staged diff and commit once per milestone. Never use broad staging in a dirty tree.

The report records:

- milestone outcome and commit ID;
- files and behavior changed;
- exact gate commands and results;
- review findings and correction rounds;
- generated evidence paths;
- deviations, limitations, and residual risks;
- status of push, publish, deploy, and external actions.

Continue automatically to the next milestone.

## Context and token discipline

- Use context-free child briefs and pass file paths instead of full logs.
- Keep one Terra Medium writer session per milestone; start a fresh session at milestone boundaries.
- Use `rg` and targeted reads; do not inventory the entire repository without a concrete question.
- Store raw build logs under the campaign directory.
- Require reviewers to return findings only, not project summaries.
- Use Sol/max only for a narrow, repository-triggered safety boundary.
- Do not create a separate planning agent or mandatory handover.
