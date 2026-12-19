# Decisions

Every real choice gets an entry before the code that depends on it lands. Code points to entries with `# see D-014`. Never delete an entry: if a decision changes, add a new one and mark the old one `Superseded by D-0xx`.

## Template

```markdown
## D-0xx: <short title>
- Date: YYYY-MM-DD
- Status: Accepted | Superseded by D-0xx | Proposed
- Context: what problem forced a choice
- Decision: what we chose
- Why: the reason, in one or two sentences
- Rejected: other options and why not
- Revisit when: the signal that should reopen this
```

---

# Build decisions

## D-001: Dev machine is Windows 11, native
- Date: 2026-12-14
- Status: Accepted
- Context: Proofline runs agents on Sahil's machine.
- Decision: Windows 11, native. No WSL. Docker Desktop for Postgres and later for worker containers.
- Why: It is the machine Sahil works on.
- Rejected: WSL2 Ubuntu (Sahil's choice: native); macOS and Linux (not his machine).
- Revisit when: Codex CLI or Docker misbehave on native Windows. Fallback in ROLLBACK R-1A.

## D-002: Workers are driven through the headless CLIs
- Date: 2026-12-14
- Status: Accepted
- Context: Proofline must start, watch and stop Claude Code and Codex without paid API billing.
- Decision: Run `claude -p` and `codex exec` as subprocesses with JSON output, versions pinned, behind one adapter interface.
- Why: Runs on the subscription logins at no extra cost. No beta SDKs. Real outputs can be recorded once and replayed in tests, so CI never spends quota.
- Rejected: Claude Agent SDK and Codex SDK (Sahil removed them); Agent Client Protocol (extra adapter programs, support unverified); Codex as an MCP server (Claude Code side does not match); driving the interactive terminal apps (brittle); direct model APIs (need paid API keys).
- Revisit when: a CLI changes its output format in a way recorded fixtures cannot absorb.

## D-003: Python for Proofline and for the benchmark tasks
- Date: 2026-12-14
- Status: Accepted
- Context: The guard parses diffs and the benchmark needs hidden tests.
- Decision: Proofline in Python. Benchmark tasks are Python repos only.
- Why: The stack is Python. One test runner (pytest) and one set of guard rules.
- Rejected: Rust for Proofline (no fit with the stack, slower build, rare in AI job postings); multi-language tasks (more guard rules, slower runs).
- Revisit when: after the Public launch gate, as a possible "works beyond Python" extension with Rust tasks.

## D-004: uv and one monorepo
- Date: 2026-12-14
- Status: Accepted
- Decision: uv for Python packaging. One repo for runner, ingest API, dashboard and benchmark.
- Why: Fast installs, one lockfile, one CI pipeline.
- Rejected: Poetry (slower); separate repos (more setup for one person).
- Revisit when: the dashboard build slows CI enough to hurt.

## D-005: Git worktrees first, Docker containers from phase 2
- Date: 2026-12-14
- Status: Accepted
- Context: Workers need isolation, but containers slow down early work.
- Decision: Phase 1 uses one git worktree per worker. From phase 2, each worker runs in a Docker Linux container with an httpx egress proxy.
- Why: Speed while building the core loop. Before the guard, the MCP gateway and any benchmark run, workers must not see hidden tests or reach the network directly.
- Rejected: worktrees only (hidden tests readable on disk, gateway can be bypassed, benchmark numbers unreliable); Docker from day 1 (slower start); Windows Sandbox (heavy, poor for parallel workers); gVisor (Linux only).
- Revisit when: container start time makes the benchmark impractical.

## D-006: Local Postgres in Docker
- Date: 2026-12-14
- Status: Accepted
- Decision: The runner's durable state lives in Postgres running in Docker on Sahil's machine.
- Why: DBOS needs Postgres. Neon stays for the public side only.
- Rejected: Postgres installed on Windows (harder to reset); SQLite (would mean dropping DBOS).
- Revisit when: never likely.

## D-007: Tasks come in as YAML files
- Date: 2026-12-14
- Status: Accepted
- Decision: A YAML file per task: repo, goal, constraints, budget, autonomy mode.
- Why: Runs are repeatable and the benchmark uses the same format.
- Rejected: CLI prompt and flags only (hard to repeat exactly).
- Revisit when: the MCP server needs to start runs from chat; it writes a YAML file first.

## D-008: Public GitHub repo from day 1
- Date: 2026-12-14
- Status: Accepted
- Decision: The repo is public from the first commit.
- Why: Free CI minutes and visible history for recruiters.
- Rejected: private until launch (limited free CI, no visible progress).
- Revisit when: never. Secrets rules in CLAUDE.md apply.

## D-009: No local models for now
- Date: 2026-12-14
- Status: Accepted
- Decision: Ollama and Qwen are left out. Workers are Claude Code and Codex.
- Why: Fewer moving parts. The cheap tier uses the smallest model each CLI offers.
- Rejected: Qwen via Ollama as the cheap tier (removed by Sahil for now).
- Revisit when: quota runs short during the benchmark. A local adapter fits the same interface.

## D-010: Every model call inside Proofline goes through the CLIs
- Date: 2026-12-14
- Status: Accepted
- Context: The planner and the auditor also need model calls. Claude Pro and ChatGPT Pro do not include API access.
- Decision: Planner and auditor calls run through `claude -p` and `codex exec` with JSON output, checked against Pydantic models. No direct model API calls anywhere.
- Why: No API keys means no paid billing. The plan stays at $0.
- Rejected: Pydantic AI or any library that calls model APIs directly (needs API keys).
- Revisit when: a plan change gives API credits on Pro, or Sahil decides to pay for API usage.

## D-011: MCP on both sides, both in the core
- Date: 2026-12-14
- Status: Accepted
- Decision: An MCP gateway between workers and their tools (phase 2), and a local Proofline MCP server so Claude Desktop can control runs (phase 4).
- Why: The gateway is a guardrail with a measurable result. The server gives chat control for demos. Together they show MCP client and server work.
- Rejected: server only (repeats what Sahil's resume already shows); either one as a stretch goal (Sahil wants both in the core).
- Revisit when: never likely.

---

# Design decisions

## D-012: Name stays Proofline
- Date: 2026-12-13
- Status: Accepted
- Why: "Proof" for verification, "line" for the run of milestones.
- Rejected: Foreman, Ratchet, Waypoint and others.

## D-013: Solo resume build for recruiters, not a product for strangers
- Date: 2026-12-11
- Status: Accepted
- Decision: No accounts, no hosted control plane, no GitHub app, no public API. A public read-only site shows replays, traces and benchmark results.
- Why: The audience is recruiters and interviewers. A link that works in 30 seconds and numbers that hold up for 30 minutes matter more than adoption.
- Revisit when: Sahil decides to turn it into a product (the separate Proofline v2 brief holds that design).

## D-014: The auditor comes from a different model family
- Date: 2026-12-11
- Status: Accepted
- Decision: Work done by a Claude worker is audited by Codex, and the other way round.
- Why: A model judging its own family's work shares its blind spots. Research on unreliable judges ranked this among the top 5 problems.
- Rejected: same-model self-check; same-family auditor (kept only as the comparison arm in the benchmark).
- Revisit when: canary results show cross-family is no better than same-family.

## D-015: The LLM proposes, code decides
- Date: 2026-12-11
- Status: Accepted
- Decision: Scheduling, routing, budgets, stop rules, failover triggers and gateway policy are deterministic code. LLMs plan, write code and audit.
- Why: Decisions that cost quota or break safety must be predictable and testable.
- Revisit when: never.

## D-016: Acceptance tests are written before coding
- Date: 2026-12-11
- Status: Accepted
- Decision: The planner writes acceptance tests per milestone first. Workers cannot edit them.
- Why: Targets false completion, the top-ranked problem: the agent says "done" when the work fails.

## D-017: A milestone passes only on checks plus auditor
- Date: 2026-12-14
- Status: Accepted
- Decision: Pass = deterministic checks pass (acceptance tests, hidden tests where present, guard) AND the cross-family auditor approves. Deterministic checks run first; a failure there skips the auditor.
- Why: Deterministic checks are cheap and certain. The auditor catches what tests miss. Neither alone is enough.
- Rejected: auditor only (unreliable); tests only (agents can game them).

## D-018: The reward-hacking guard is deterministic
- Date: 2026-12-11
- Status: Accepted
- Decision: The guard inspects every diff with tree-sitter for 6 patterns: deleted tests, skipped tests, weakened asserts, hardcoded expected values, edits to the checks themselves, edits outside the milestone's scope.
- Why: These patterns are well defined, so rules beat a model here and cost no quota.
- Revisit when: the benchmark shows cheats the rules miss.

## D-019: Canaries measure the auditor
- Date: 2026-12-11
- Status: Accepted
- Decision: Planted defects are inserted after a worker finishes. The share the auditor catches is its recall.
- Why: An LLM judge's reliability must be measured, not assumed.

## D-020: Failover uses raw records, pinned constraints and probe questions
- Date: 2026-12-11
- Status: Accepted
- Decision: When a model hits its limit, Proofline checkpoints, builds the handoff from raw records (not a summary), pins the task's constraints, and asks the next model probe questions it must answer correctly before it continues.
- Why: Summaries lose constraints. Targets the context rot and lossy handoff problem.

## D-021: Budget ledger with stop rules
- Date: 2026-12-11
- Status: Accepted
- Decision: The ledger tracks quota and time per run, with stop rules, loop detection and a kill switch.
- Why: Targets cost blowup and runs that never end. Matters more since both plans' limits are shared with Sahil's own use.

## D-022: Routing is cheap-first by capability tier
- Date: 2026-12-11
- Status: Accepted
- Decision: A capability registry places each model in a strong, mid or cheap tier. The scheduler tries the cheapest tier that can do the milestone. Number of subagents = min(ready milestones, quota headroom, rate limits, hardware slots, budget).
- Why: Saves quota and keeps the design provider-agnostic.
- Rejected: routing by brand name.

## D-023: Heavy work local, public side events only, $0 hosting
- Date: 2026-12-11
- Status: Accepted
- Decision: All agent work happens on Sahil's machine. The runner sends events only to a FastAPI ingest service on the Oracle Cloud Always Free VM, stored in Neon and R2, shown by Next.js on Vercel Hobby.
- Why: No credentials leave the machine, and hosting costs nothing.

## D-024: Two autonomy modes
- Date: 2026-12-11
- Status: Accepted
- Decision: Ask first, and auto within policy. Model switches happen only at safe points, between milestones.
- Rejected: fully automatic mode in the core (moved to stretch).

## D-025: Stretch goals wait for the Public launch gate
- Date: 2026-12-11
- Status: Accepted
- Decision: Rewind and branch, cost and time forecast, and fully automatic mode start only after launch.
- Revisit when: open question O-15 in HANDOFF.

## D-026: Benchmark against plain Claude Code and Codex
- Date: 2026-12-11
- Status: Accepted
- Decision: 40 Python tasks run twice each, plus 20 planted cheats, 20 canaries, 10 forced failovers and 10 tool-misuse tasks. Same tasks and same models for Proofline and the baselines. Results reported with sample sizes and limits.
- Why: Every resume number comes from here.

## D-027: No fixed timeline
- Date: 2026-12-14
- Status: Accepted
- Decision: Four phases in order, each ending at a gate: Core loop (Task verified), Safety and routing (Cheating measured), Failover (No lost work), Ship (Public launch). No week numbers.
- Why: Sahil builds it alone at his own pace.

---

# Setup decisions

## D-028: Code layout (closes O-1)
- Date: 2026-12-16
- Status: Accepted
- Decision: The layout in FLOW.md: one package, `proofline`, under `src/`, with `api/`, `web/`, `bench/` and `tests/` beside it. A folder is created when its first feature starts.
- Why: One package keeps imports and tooling simple, and the repo holds no empty placeholders.
- Rejected: one uv workspace member per component (more setup than one person needs now).
- Revisit when: the ingest API needs to deploy without the runner's dependencies.

## D-029: Toolchain for phase 1
- Date: 2026-12-16
- Status: Accepted
- Decision: Python 3.13 or later. ruff for lint and format, mypy in strict mode, pytest. hatchling as the build backend (the uv default). CI on `windows-latest` with the same uv version as the dev machine (0.6.17).
- Why: 3.13 is what the dev machine has, strict typing is cheap to adopt on an empty repo, and CI should run on the same OS as the runner (D-001).
- Rejected: ubuntu CI (would miss Windows path and process bugs); non-strict mypy (hard to tighten later).
- Revisit when: phase 2 containers need Linux test coverage, or a dependency lacks 3.13 support.

## D-030: Local Postgres image and port
- Date: 2026-12-16
- Status: Accepted
- Decision: `postgres:17` in Docker Compose, published on `127.0.0.1:5432` only.
- Why: A pinned major version keeps the data volume readable, and binding to localhost keeps the database off the network.
- Rejected: `latest` tag (a major upgrade would break the volume).
- Revisit when: DBOS needs a newer major version.
