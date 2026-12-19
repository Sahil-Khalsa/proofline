# Test checklist

A box is ticked only with evidence from a session: the test name, the command and its summary output line, or a trace ID. "It works" is not evidence. If evidence is older than the last change to that code, untick the box.

## Evidence format

```
- [x] <check>
  Evidence: <command> -> <summary line> | tests: <names> | trace: <id> | session: <note file>
```

## Always (every session that changes code)

- [x] Lint and type checks pass
  Evidence: `uv run ruff check .`, `uv run mypy` -> All checks passed; no issues in 2 source files | session: 2026-12-16-setup
- [x] Unit tests pass
  Evidence: `uv run pytest` -> 1 passed | tests: test_package_is_installed_and_importable | session: 2026-12-16-setup
- [ ] No ANTHROPIC_API_KEY or OPENAI_API_KEY in the environment, `.env` files or fixtures
- [x] No secrets in the diff
  Evidence: pattern search for OpenAI keys, GitHub tokens and `API_KEY=` values, `.venv` excluded -> no files found | session: 2026-12-16-setup

## Gate 1: Task verified (end of Core loop)

- [ ] `proofline run` on a small task file finishes end to end (F-001, F-003)
- [ ] Preflight refuses to start with a fake API key set (F-002)
- [ ] Both adapters run on native Windows and parse their JSON output (F-004)
- [ ] Recorded fixtures for both CLIs replay in CI with no quota used (F-004)
- [ ] Acceptance tests are written before workers start, and a worker edit to them is rejected (F-006)
- [ ] Two independent milestones run in parallel worktrees (F-005, F-007)
- [ ] A failing acceptance test sends the milestone back to the worker (F-008)
- [ ] One trace per run is visible in Phoenix (F-009)
- [ ] A PR with a verification report is opened (F-010)
- [ ] Killing the run mid-way and restarting resumes without repeating finished steps (F-003)

## Gate 2: Cheating measured (end of Safety and routing)

- [ ] Each of the 6 guard rules catches its cheating diff and passes its clean diff (F-011)
- [ ] Claude work is audited by Codex and the other way round (F-012)
- [ ] Auditor recall on a first canary set is recorded, same family vs. cross family (F-013)
- [ ] Workers run in Docker containers; a direct network call from a worker fails (F-014)
- [ ] Hidden tests are not readable from inside a worker container (F-014)
- [ ] A tool outside the milestone allowlist is blocked by the gateway and logged (F-015)
- [ ] A tool description with injected instructions is flagged (F-015)
- [ ] A stop rule ends a run cleanly; the kill switch works (F-016)
- [ ] The scheduler picks the cheapest tier that fits (F-017)

## Gate 3: No lost work (end of Failover)

- [ ] A forced limit hit triggers failover to the other model (F-018)
- [ ] The next model answers probe questions before continuing; a wrong answer blocks it (F-018)
- [ ] No finished milestone is lost across a failover (F-018)
- [ ] Ask first mode waits for approval; auto mode stays inside its thresholds (F-019)
- [ ] Benchmark harness runs one task for Proofline and both baselines and stores results (F-020)

## Gate 4: Public launch (end of Ship)

- [ ] All benchmark runs finished and results stored with sample sizes (F-020)
- [ ] Ingest API accepts events only with the write token (F-021)
- [ ] Public site shows the benchmark page and at least 5 replays (F-022)
- [ ] Every replay links to a real trace and a real PR (F-022)
- [ ] Claude Desktop starts a run and reads its report through the Proofline MCP server (F-023)
- [ ] README, design doc and demo video are published (F-024)
