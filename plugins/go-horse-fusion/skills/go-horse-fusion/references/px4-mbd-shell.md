# PX4 MBD Shell campaign profile

## Authority

Apply this profile only in the `px4-mbd-shell` project. Read the repository's `AGENTS.md`, `docs/ARCHITECTURE.md`, `docs/STATE_ESTIMATOR_CONTRACT.md`, `docs/SAFETY_BOUNDARY.md`, the relevant ADR, and the current `plans/MASTER_PLAN.md` before source changes. Those live files override this profile.

Use milestone order from `plans/MASTER_PLAN.md`. Do not permanently edit `vendor/PX4-Autopilot`. Keep generated code target-independent and preserve `core/include/mbd/fcs_contract.h` as its sole interface.

## Project-wide routing

| Milestone | Writer | Required independent review focus |
|---|---|---|
| M0 repository/ABI/safety core | Terra/medium | Sol/xhigh verifies existing delivery, ABI v2, fail-closed guardian, and host gates |
| M1 SITL safe-stub slice | Terra/medium | Sol/xhigh verifies PX4 v1.17 compatibility, authority exclusions, publisher uniqueness, safe-stub evidence, and clean-clone reproducibility |
| M2 sensor front end/estimator | Terra/medium | Sol/xhigh implementation review plus Sol/max narrow safety review of estimator minimum validity, quaternion direction, timestamp freshness, reset semantics, and guardian inhibition |
| M3 modes/arming/land state | Terra/medium | Sol/max safety review of arming, kill/lockdown/termination, command ownership, and physical-safety semantics |
| M4 guidance/control/actuation | Terra/medium | Sol/max safety review of actuator range, deadline/stall behavior, stale estimator/output, and output guardian authority |
| M5 Pixhawk 6X qualification | Terra/medium | Sol/xhigh evidence review; Sol/max only for newly changed safety/PX4IO behavior |
| M6 hardware-family matrix | Terra/medium | Sol/xhigh per-family evidence review; prohibit universal-support claims from compilation alone |
| M7 real process environment | Terra/medium | Sol/xhigh integration review; invoke `simulink-model-standard` for every Simulink model or build-script task |

## Mandatory milestone gates

For every source milestone:

- add or update acceptance tests before changing core or safety behavior;
- run `python3 tools/mbd.py test-host`;
- run available Python, JSON, and static checks;
- build SITL before accepting PX4-facing work when PX4 is present;
- save publisher, topic-rate, stack, and timing evidence when affected;
- regenerate and commit `generated/mbd_profile_config.h` with any `config/profiles.json` change;
- preserve unrelated working-tree edits and submodule dirt.

Use the exit gate in the current master plan as the milestone acceptance contract. Do not label a milestone complete when an acceptance-critical environment is absent. Report the precise environment blocker and continue only if a locally useful, explicitly partial result remains within the user's authorization.

## Commit and report convention

When commits are authorized, create exactly one terminal commit per accepted milestone. Use explicit staging paths and inspect the staged diff. Place milestone reports where the user's request or repository convention specifies; otherwise use `reports/go-horse-fusion/<milestone>.md` and include that report in the milestone commit.

Do not include the campaign's raw logs, unrelated plan edits, staged PX4 outputs, or uncommitted upstream submodule changes in a milestone commit.
