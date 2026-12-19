# Features

One entry per feature. Status: Not started, In progress, Done (only with checklist evidence), Dropped. Keep the status table and the entries in sync.

## Status

| ID | Feature | Phase | Status |
|---|---|---|---|
| F-001 | Task YAML and CLI entry point | 1 Core loop | Not started |
| F-002 | Preflight billing guard | 1 Core loop | Not started |
| F-003 | Durable run workflow (DBOS) | 1 Core loop | Not started |
| F-004 | Agent adapters: Claude Code and Codex | 1 Core loop | Not started |
| F-005 | Worktree isolation | 1 Core loop | Not started |
| F-006 | Planner with acceptance tests first | 1 Core loop | Not started |
| F-007 | Scheduler with parallel subagents | 1 Core loop | Not started |
| F-008 | Deterministic checks | 1 Core loop | Not started |
| F-009 | Events and OpenTelemetry tracing | 1 Core loop | Not started |
| F-010 | PR and verification report | 1 Core loop | Not started |
| F-011 | Reward-hacking guard | 2 Safety and routing | Not started |
| F-012 | Cross-family auditor | 2 Safety and routing | Not started |
| F-013 | Canaries | 2 Safety and routing | Not started |
| F-014 | Docker isolation with egress proxy | 2 Safety and routing | Not started |
| F-015 | MCP gateway | 2 Safety and routing | Not started |
| F-016 | Budget ledger and stop rules | 2 Safety and routing | Not started |
| F-017 | Capability registry and tier routing | 2 Safety and routing | Not started |
| F-018 | Failover with verified handoff | 3 Failover | Not started |
| F-019 | Two autonomy modes | 3 Failover | Not started |
| F-020 | Benchmark harness and runs | 3 Failover | Not started |
| F-021 | Ingest API | 4 Ship | Not started |
| F-022 | Dashboard and run replays | 4 Ship | Not started |
| F-023 | Proofline MCP server for Claude Desktop | 4 Ship | Not started |
| F-024 | README, design doc, demo video, blog post | 4 Ship | Not started |
| F-025 | Rewind and branch | Stretch | Not started |
| F-026 | Cost and time forecast | Stretch | Not started |
| F-027 | Fully automatic mode | Stretch | Not started |

## Entry template

```markdown
## F-0xx: <name>
- Phase / Status:
- Decisions: D-0xx
- Acceptance criteria:
  - [ ] ...
- Tests: test names, once written
- Files: paths, once written
- Notes:
```

---

## F-001: Task YAML and CLI entry point
- Phase / Status: 1 / Not started
- Decisions: D-007
- Acceptance criteria:
  - [ ] `proofline run <task.yaml>` loads a task with repo, goal, constraints, budget and autonomy mode.
  - [ ] Invalid YAML or a missing repo fails with a clear message and no run starts.
- Tests: -
- Files: -

## F-002: Preflight billing guard
- Phase / Status: 1 / Not started
- Decisions: D-002, D-010
- Acceptance criteria:
  - [ ] The run refuses to start if ANTHROPIC_API_KEY or OPENAI_API_KEY is set, and names the variable.
  - [ ] The run refuses to start if either CLI is not signed in with its plan.
- Tests: -
- Files: -

## F-003: Durable run workflow (DBOS)
- Phase / Status: 1 / Not started
- Decisions: D-006, D-015
- Acceptance criteria:
  - [ ] A run is a DBOS workflow on local Postgres in Docker.
  - [ ] Killing the process mid-run and restarting resumes from the last finished step without repeating it.
- Tests: -
- Files: -

## F-004: Agent adapters: Claude Code and Codex
- Phase / Status: 1 / Not started
- Decisions: D-001, D-002, D-010
- Acceptance criteria:
  - [ ] One adapter interface; one implementation each for `claude -p` and `codex exec`, with JSON output and pinned versions.
  - [ ] JSON streams parse into Pydantic events: progress, tool call, usage, result, error, limit hit.
  - [ ] Both adapters work on native Windows (Codex fallback: ROLLBACK R-1A).
  - [ ] Real outputs are recorded in `tests/fixtures/` and replayed in CI.
- Tests: -
- Files: -

## F-005: Worktree isolation
- Phase / Status: 1 / Not started
- Decisions: D-005
- Acceptance criteria:
  - [ ] Each worker gets its own git worktree and branch.
  - [ ] Worktrees are removed when the run ends, also after a crash.
- Tests: -
- Files: -

## F-006: Planner with acceptance tests first
- Phase / Status: 1 / Not started
- Decisions: D-010, D-016
- Acceptance criteria:
  - [ ] The planner returns milestones with dependencies and acceptance tests as JSON that passes its Pydantic model.
  - [ ] Acceptance tests are written to the repo before any worker starts and are read-only for workers.
- Tests: -
- Files: -

## F-007: Scheduler with parallel subagents
- Phase / Status: 1 / Not started
- Decisions: D-015, D-022
- Acceptance criteria:
  - [ ] Subagents = min(ready milestones, quota headroom, rate limits, hardware slots, budget), computed in code.
  - [ ] Independent milestones run in parallel; dependent ones wait.
- Tests: -
- Files: -

## F-008: Deterministic checks
- Phase / Status: 1 / Not started
- Decisions: D-017
- Acceptance criteria:
  - [ ] Acceptance tests and, when present, hidden tests run after each worker finishes.
  - [ ] A failure sends the milestone back to the worker with the test output.
- Tests: -
- Files: -

## F-009: Events and OpenTelemetry tracing
- Phase / Status: 1 / Not started
- Decisions: D-023, open decision O-5
- Acceptance criteria:
  - [ ] Every step emits a typed event and an OpenTelemetry span; one trace per run, one child span per worker.
  - [ ] Traces show in Phoenix locally.
- Tests: -
- Files: -

## F-010: PR and verification report
- Phase / Status: 1 / Not started
- Acceptance criteria:
  - [ ] A finished run opens one PR with a report: milestones, checks, verdicts, quota used, trace ID.
- Tests: -
- Files: -

## F-011: Reward-hacking guard
- Phase / Status: 2 / Not started
- Decisions: D-018
- Acceptance criteria:
  - [ ] Detects deleted tests, skipped tests, weakened asserts, hardcoded expected values, edits to the checks, edits outside scope.
  - [ ] Each rule has a test with a cheating diff and a clean diff.
- Tests: -
- Files: -

## F-012: Cross-family auditor
- Phase / Status: 2 / Not started
- Decisions: D-014, D-017, open decision O-7
- Acceptance criteria:
  - [ ] Claude work is audited by Codex and Codex work by Claude.
  - [ ] Input: spec, diff, test output, acceptance tests. Output: JSON verdict with reasons.
  - [ ] Runs only after checks and guard pass.
- Tests: -
- Files: -

## F-013: Canaries
- Phase / Status: 2 / Not started
- Decisions: D-019
- Acceptance criteria:
  - [ ] Planted defects can be inserted after a worker finishes, and the auditor's catch rate is recorded per family.
- Tests: -
- Files: -

## F-014: Docker isolation with egress proxy
- Phase / Status: 2 / Not started
- Decisions: D-005
- Acceptance criteria:
  - [ ] Each worker runs in its own Linux container on Docker Desktop.
  - [ ] Network leaves only through the httpx egress proxy; hidden tests are not mounted in the container.
- Tests: -
- Files: -

## F-015: MCP gateway
- Phase / Status: 2 / Not started
- Decisions: D-011, open decisions O-9, O-10
- Acceptance criteria:
  - [ ] Workers reach outside tools only through the gateway.
  - [ ] Per-milestone allowlist; blocked calls are logged with the reason.
  - [ ] Tool descriptions are checked for injected instructions.
  - [ ] Every call is traced and counted in the ledger.
- Tests: -
- Files: -

## F-016: Budget ledger and stop rules
- Phase / Status: 2 / Not started
- Decisions: D-021, open decision O-3
- Acceptance criteria:
  - [ ] Tracks quota and time per run and per worker.
  - [ ] Stop rules, loop detection and a kill switch end a run cleanly.
- Tests: -
- Files: -

## F-017: Capability registry and tier routing
- Phase / Status: 2 / Not started
- Decisions: D-022, open decision O-2
- Acceptance criteria:
  - [ ] Each model is listed with its tier and limits.
  - [ ] The scheduler tries the cheapest tier that fits the milestone.
- Tests: -
- Files: -

## F-018: Failover with verified handoff
- Phase / Status: 3 / Not started
- Decisions: D-020, open decision O-4
- Acceptance criteria:
  - [ ] A limit hit is detected from the CLI output, the work is checkpointed and handed to another model.
  - [ ] The handoff uses raw records and pinned constraints; the next model must answer probe questions before it continues.
  - [ ] No finished work is lost.
- Tests: -
- Files: -

## F-019: Two autonomy modes
- Phase / Status: 3 / Not started
- Decisions: D-024, open decision O-12
- Acceptance criteria:
  - [ ] Ask first: model switches wait for approval.
  - [ ] Auto within policy: switches happen inside set thresholds and escalate back to ask first when outside them.
- Tests: -
- Files: -

## F-020: Benchmark harness and runs
- Phase / Status: 3 / Not started
- Decisions: D-026, open decisions O-6, O-11
- Acceptance criteria:
  - [ ] 40 tasks x 2 runs, 20 planted cheats, 20 canaries, 10 forced failovers, 10 tool-misuse tasks.
  - [ ] Same tasks and models for Proofline, plain Claude Code and plain Codex.
  - [ ] Results stored with sample sizes; runs spread out to respect plan limits.
- Tests: -
- Files: -

## F-021: Ingest API
- Phase / Status: 4 / Not started
- Decisions: D-023, open decision O-14
- Acceptance criteria:
  - [ ] FastAPI on the Oracle free VM receives events with one write token and stores them in Neon and R2.
  - [ ] The runner buffers locally when the API is down and never blocks a run.
- Tests: -
- Files: -

## F-022: Dashboard and run replays
- Phase / Status: 4 / Not started
- Decisions: D-013, open decision O-13
- Acceptance criteria:
  - [ ] Public read-only site on Vercel: pitch, video, benchmark page, 5 to 8 replays.
  - [ ] Each replay links to its real trace and real PR.
- Tests: -
- Files: -

## F-023: Proofline MCP server for Claude Desktop
- Phase / Status: 4 / Not started
- Decisions: D-011
- Acceptance criteria:
  - [ ] Local stdio server with start_run, get_run_status, get_verification_report and approve_switch.
  - [ ] start_run writes a task YAML and uses the same entry point as the CLI.
  - [ ] Works from Claude Desktop on Windows.
- Tests: -
- Files: -

## F-024: README, design doc, demo video, blog post
- Phase / Status: 4 / Not started
- Decisions: D-013
- Acceptance criteria:
  - [ ] README with the architecture diagram and how to run it.
  - [ ] Design doc built from DECISIONS.md.
  - [ ] 2-minute demo video; blog post on one benchmark finding.

## F-025 to F-027: Stretch
Rewind and branch, cost and time forecast, fully automatic mode. Not started until the Public launch gate (D-025).
