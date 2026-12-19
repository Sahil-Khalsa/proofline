# Rollback plans

Write the plan before the change, not after. Required before any change to: the database schema, the run state format, the event format, the gateway policy, the adapter output parsing, or the public site. Each plan says how to get back, how to check that it worked, and what data could be lost.

## Template

```markdown
## R-xx: <change>
- Date planned: YYYY-MM-DD
- Change: what is about to change, with F-/B-/D- IDs
- Trigger: the signal that means roll back
- Steps back:
  1. ...
- Verify the rollback: command or check that proves we are back
- Data at risk: what could be lost and how to avoid it
- Used: never | YYYY-MM-DD, session note link
```

## Standing rules

- Tag the end of each phase: `phase-1-done`, `phase-2-done`, `phase-3-done`, `launch`. Any phase can go back to the previous tag.
- Every schema change ships as a migration with a tested down step.
- The run state and event formats carry a version number; the runner refuses state it cannot read instead of guessing.
- The kill switch stops every worker and leaves worktrees or containers in place for inspection.

## Planned now

## R-1A: Codex CLI on native Windows
- Change: Codex adapter runs on native Windows (D-001, F-004).
- Trigger: Codex crashes, hangs or produces unparseable output on Windows in the first checks.
- Steps back:
  1. Run Codex inside a Docker Linux container, the same way phase 2 runs workers (D-005).
  2. Keep the adapter interface unchanged; only the launch command changes.
- Verify: recorded Codex fixtures replay and a live `codex exec` run finishes inside the container.
- Data at risk: none.
- Used: never

## R-1B: Local Postgres and DBOS
- Change: run state lives in Postgres in Docker (D-006, F-003).
- Trigger: a state format change breaks resuming old runs.
- Steps back:
  1. Stop the runner.
  2. Restore the last `pg_dump` taken before the change, or apply the migration's down step.
  3. Check out the previous tag.
- Verify: a run started before the change resumes.
- Data at risk: runs started after the change. Take `pg_dump` first.
- Used: never

## R-2A: Docker isolation replaces worktrees
- Change: workers move from worktrees to containers (D-005, F-014).
- Trigger: containers fail to start reliably on Docker Desktop, or are too slow to finish a task.
- Steps back:
  1. Switch the isolation setting back to worktree.
  2. Pause all benchmark runs until isolation works again; worktree results do not count for the benchmark.
- Verify: Gate 1 checks pass again.
- Data at risk: none, but benchmark numbers from worktree runs are not valid.
- Used: never

## R-2B: MCP gateway policy changes
- Change: any edit to allowlists or poisoning checks (F-015).
- Trigger: false blocks stop normal tasks, or an unsafe call gets through.
- Steps back:
  1. Revert the policy file to the previous commit.
  2. Re-run the gateway tests.
- Verify: gateway tests pass; one normal task finishes.
- Data at risk: none.
- Used: never

## R-4A: Public site and ingest API
- Change: deploys to Vercel and the Oracle VM (F-021, F-022).
- Trigger: the site breaks or shows wrong data.
- Steps back:
  1. Vercel: promote the previous deployment.
  2. Oracle VM: redeploy the previous tagged image; Terraform state unchanged.
- Verify: the site loads and the benchmark page matches stored results.
- Data at risk: events sent during the bad deploy; the runner's local buffer re-sends them.
- Used: never
