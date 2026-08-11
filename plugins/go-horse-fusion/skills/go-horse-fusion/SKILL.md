---
name: go-horse-fusion
description: Run fast, autonomous, multi-milestone software delivery with one Terra Medium source writer, selective high-reasoning Sol plan and implementation reviews, bounded correction loops, reproducible gates, milestone commits, and concise reports. Use when the user invokes Go-Horse Fusion, asks for a controlled Go-Horse workflow, or wants a substantial project delivered faster and with less ceremony than Piro Fusion while retaining focused quality and safety reviews. Do not use for trivial edits, read-only questions, or serial debugging unless explicitly requested.
---

# Go-Horse Fusion

Deliver working milestones quickly without discarding evidence, repository rules, or safety gates.

## Load the applicable profile

Read [references/campaign-protocol.md](references/campaign-protocol.md) completely before campaign work. Read [references/review-contract.md](references/review-contract.md) before the first review.

If the project root is `px4-mbd-shell`, also read [references/px4-mbd-shell.md](references/px4-mbd-shell.md) completely and treat it as project-specific routing layered below the repository's `AGENTS.md` and current `plans/MASTER_PLAN.md`.

## Start autonomously

1. Read applicable `AGENTS.md`, the active project plan, the working-tree status, and only the documents required by repository rules.
2. Infer a bounded delivery contract from the user's request. Ask only when a missing decision would change architecture, destructive scope, external effects, or acceptance.
3. Record campaign state under `<project>/.go-horse-fusion/<campaign-id>/`. Keep bulky logs there and out of chat. Preserve unrelated user changes.
4. Use the current lead for decisions, routing, gates, commits, and reports. The lead must not edit source while the delegated Terra Medium writer owns it.

## Use the Terra Medium writer

Use [scripts/run_terra.py](scripts/run_terra.py) to start and resume the sole source writer with `gpt-5.6-terra` at `medium` reasoning. Give it a self-contained brief naming exact ownership, required tests, project rules, report paths, and a no-commit/no-push rule.

Start:

```powershell
python <skill-dir>\scripts\run_terra.py start --project <root> --brief <brief.md> --artifacts <artifact-dir>
```

Resume the same writer after review:

```powershell
python <skill-dir>\scripts\run_terra.py resume --project <root> --brief <correction.md> --artifacts <artifact-dir>
```

Do not silently substitute another writer model or reasoning effort. If Terra Medium is unavailable, report the concrete failure and stop for user direction.

## Review selectively

- Use one fresh `gpt-5.6-sol` reviewer with `xhigh` reasoning for each milestone's actual diff. Keep it read-only and context-free.
- Use Sol/high for a pre-implementation plan check only when the milestone changes architecture, ABI, persistent data, public interfaces, security, or safety.
- Use Sol/max once for a milestone whose repository rules trigger explicit safety review. Keep this review narrowly scoped to the triggered boundary.
- Reuse the same reviewer for correction rounds. Do not spawn reviewers for mechanical changes already covered by deterministic gates.
- Send HIGH and MEDIUM findings to the same Terra Medium session. Record LOW findings without a LOW-only correction round.

## Finish each milestone

1. Freeze writer activity and inspect the complete live-tree diff.
2. Run every required gate on the final tree. Do not replace a required acceptance test with a static claim.
3. Apply the review contract. Allow at most two ordinary correction rounds. If a material finding remains, split the fix into a smaller brief and continue once; checkpoint only for a scope or architecture decision.
4. Create the authorized milestone report with scope, changed files, commands/results, review findings, evidence limits, and residual risk.
5. Commit only campaign-owned files when the user authorized commits. Never include unrelated dirty-tree changes.
6. Continue to the next milestone without requesting routine confirmation.

## Stop conditions

Stop only for an unavailable acceptance-critical environment, a destructive/external action not authorized by the user, a material expansion of scope, a repository safety rule requiring a user decision, or repeated contradictory review. Otherwise choose the smallest safe assumption, record it, and keep moving.
