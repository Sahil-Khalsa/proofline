# Handoff

Last updated: 2026-12-16, after the setup session. Rewrite this file at the end of every session.

## Where we are

- Phase: 1 of 4, Core loop. Scaffold in place, no feature started.
- Gate for this phase: Task verified (one task runs end to end and passes checks).
- uv package with ruff, mypy (strict) and pytest; all four checks pass locally. Commands are in CLAUDE.md.
- Local git repository on `main`, pushed to `origin` (github.com/Sahil-Khalsa/proofline, public) on 2026-12-18. The project brief, `CLAUDE.md` and `.claude/` are kept out of the repo (listed in `.gitignore`); they exist only on this machine.

## Last thing done

Session 1 setup: scaffold, `docker-compose.yml` for Postgres, CI workflow, decisions D-028 to D-030.

## Next 3 steps

1. Finish setup: after Sahil has checked the brief, create the public GitHub repo (D-008), push, and confirm CI passes. Postgres is skipped until F-003 needs it: then start Docker Desktop, run `docker compose up -d` and confirm it is healthy.
2. First checks: run `claude -p` and `codex exec` on native Windows with JSON output, record their outputs into `tests/fixtures/`, confirm both are signed in with the plans and no API key is set (F-002, F-004).
3. Build the task YAML schema and the first adapter (F-001, F-004).

## Blockers

- `OPENAI_API_KEY` was removed from the Windows User environment on 2026-12-16 (not set at User or Machine scope). Programs that were already open keep the old value, so restart Claude Code and its terminal and check the variable is unset before any Codex run.
- `codex` is not on the PATH (`~/.codex/auth.json` exists). Install or locate it, and confirm the login is the ChatGPT plan.
- `gh` is not on the PATH. Needed for PRs (F-010); the repo can be created on the website instead.
- Docker Desktop was not running, so Postgres is untested.

Watch: Codex CLI on native Windows (fallback in ROLLBACK.md, R-1A).

## Open decisions (decide by the phase shown)

| # | Decision | Due | Suggested default |
|---|---|---|---|
| O-2 | Which models count as strong, mid and cheap in each CLI | End of phase 1 | Cheapest model each CLI offers as cheap tier |
| O-3 | How quota is measured | End of phase 1 | Count calls and tokens per 5-hour window; limit errors are the hard signal |
| O-4 | How a limit hit is detected | End of phase 1 | Match exit codes and error text, tested on recorded output |
| O-5 | Event and trace format | End of phase 1 | OpenTelemetry GenAI conventions plus Proofline event types |
| O-6 | Usage terms check for automated headless use | Before phase 3 benchmark runs | Read both plans' terms; record the result as a decision |
| O-7 | Auditor input and verdict format | Phase 2 | Spec, diff, test output, acceptance tests; JSON verdict with reasons |
| O-8 | Guard rule list | Phase 2 | The 6 rules in F-011 |
| O-9 | MCP servers for workers and the benchmark | Phase 2 | GitHub, filesystem, one fake risky server |
| O-10 | MCP transport for the gateway | Phase 2 | stdio first |
| O-11 | Benchmark task source | Phase 2 | SWE-bench Verified subset plus about 10 hand-written features |
| O-12 | Where "ask first" approvals happen | Phase 3 | CLI prompt; Claude Desktop through the MCP server in phase 4 |
| O-13 | Public site: live or replays | Phase 4 | Replays only; live view local |
| O-14 | Ingest API auth | Phase 4 | One write token stored locally |
| O-15 | Rewind and branch in core | After launch | Stays stretch |
