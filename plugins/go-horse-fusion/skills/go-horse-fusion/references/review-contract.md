# Review contract

Return `findings: []` for a pass, or a bounded list of findings. Each finding must include:

- severity: `HIGH`, `MEDIUM`, or `LOW`;
- concrete wrong result or risk;
- exact file, symbol, line, plan step, or command evidence;
- smallest practical fix;
- acceptance check proving the fix.

Severity meanings:

- HIGH: can violate safety, security, data integrity, architecture authority, or the milestone exit gate.
- MEDIUM: causes a reproducible functional, compatibility, reliability, or test-coverage failure within scope.
- LOW: maintainability, clarity, or non-blocking robustness issue without a demonstrated wrong result.

Omit praise, process commentary, artifact restatement, speculative concerns, and style-only findings. Missing, malformed, or truncated review output is not a pass.

Correction rules:

- Fix every HIGH and MEDIUM finding before acceptance.
- Record LOW findings in the milestone report; do not run a LOW-only correction loop.
- Reuse the same reviewer for corrected snapshots.
- Stop and surface the review history if the reviewer repeats an addressed finding without new evidence or contradicts accepted evidence.
