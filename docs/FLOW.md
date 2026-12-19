# Flow

How a run travels through Proofline. Update the step whenever a module boundary, a function name or an event changes. The layout below is accepted (D-028). A folder is created when its first feature starts; so far only `src/proofline/__init__.py` and `tests/` exist. Add function names as they are written.

## Layout

```
proofline/
  src/proofline/
    cli.py              entry point: proofline run <task.yaml>
    runner.py           DBOS workflow that drives one run end to end
    task/               YAML task schema (Pydantic)
    planner/            task -> milestones + acceptance tests
    registry/           capability registry: models, tiers, limits
    scheduler/          picks agent, model, tier and subagent count
    adapters/           base interface + claude_code + codex (headless CLI)
    isolation/          worktree (phase 1), docker + egress proxy (phase 2)
    gateway/            MCP gateway for worker tool calls (phase 2)
    checks/             acceptance tests, hidden tests, test runner
    guard/              reward-hacking rules (tree-sitter)
    auditor/            cross-family verdicts
    canaries/           planted defects for auditor recall
    ledger/             quota, time, stop rules, loop detection, kill switch
    failover/           limit detection, checkpoint, handoff, probe questions
    events/             event models, OpenTelemetry export, ingest client
    mcp_server/         Proofline MCP server for Claude Desktop (phase 4)
  api/                  FastAPI ingest service (Oracle free VM)
  web/                  Next.js dashboard (Vercel)
  bench/                tasks, planted cheats, canaries, results
  tests/                unit and integration tests; tests/fixtures/ holds recorded CLI output
```

## The run, step by step

```
task.yaml
  -> 1 load and check task
  -> 2 preflight (billing and logins)
  -> 3 plan milestones + acceptance tests
  -> 4 schedule (agent, model, tier, subagent count)
  -> 5 isolate worker (worktree, later container)
  -> 6 run worker through adapter  <-> 7 MCP gateway for tool calls
  -> 8 deterministic checks
  -> 9 guard
  -> 10 cross-family auditor
  -> 11 ledger update and stop rules
     (limit hit at any point -> 12 failover -> back to 6)
  -> 13 merge milestone; next ready milestone -> 4
  -> 14 final PR + verification report
  every step -> 15 events and traces
```

| # | Step | Module | Reads | Writes | Fails when |
|---|---|---|---|---|---|
| 1 | Load task | `task/` | task.yaml | Task model | YAML invalid or repo missing |
| 2 | Preflight | `runner.py` | environment, CLI login status | preflight event | ANTHROPIC_API_KEY or OPENAI_API_KEY set; a CLI not signed in with its plan |
| 3 | Plan | `planner/` | Task, repo | milestones, acceptance tests (locked), plan event | Plan JSON fails its Pydantic model |
| 4 | Schedule | `scheduler/`, `registry/` | ready milestones, ledger headroom, tiers | assignment per milestone | No tier fits the budget (run pauses, asks) |
| 5 | Isolate | `isolation/` | assignment | worktree or container per worker | Git or Docker error |
| 6 | Run worker | `adapters/` | milestone prompt, constraints | diff, JSON event stream, exit code | Timeout, limit hit (go to 12), crash |
| 7 | Gateway | `gateway/` | tool call, milestone allowlist | allowed or blocked call, gateway event | Tool not on allowlist; poisoned tool description |
| 8 | Checks | `checks/` | diff, acceptance tests, hidden tests | test results | Any required test fails (back to 6 with the failure) |
| 9 | Guard | `guard/` | diff | guard verdict per rule | Any of the 6 patterns found (milestone rejected) |
| 10 | Audit | `auditor/` | spec, diff, test output, acceptance tests | JSON verdict with reasons | Auditor rejects (back to 6 with reasons) |
| 11 | Ledger | `ledger/` | usage from every call | quota and time totals | Stop rule, loop detected or kill switch (run stops) |
| 12 | Failover | `failover/` | raw records, pinned constraints | checkpoint, handoff, probe answers | Next model fails probe questions (try another or ask) |
| 13 | Merge | `runner.py` | passed milestone | branch update, next milestones ready | Merge conflict between parallel workers |
| 14 | Report | `runner.py` | all verdicts | PR, verification report | PR creation fails |
| 15 | Events | `events/` | every step | OpenTelemetry spans, ingest events | Ingest unreachable (buffer locally, never block the run) |

## Rules that hold across the flow

- INVARIANT: a milestone is merged only after steps 8, 9 and 10 all pass (D-017).
- INVARIANT: a worker never audits its own family's work (D-014).
- INVARIANT: acceptance tests written in step 3 are read-only for workers (D-016).
- Model switches happen only between milestones, at safe points (D-024).
- Every model call goes through an adapter; nothing else calls a model (D-010).
- Claude Desktop reaches the runner only through `mcp_server/`, which writes a task YAML and calls the same entry point as the CLI (D-007, D-011).
