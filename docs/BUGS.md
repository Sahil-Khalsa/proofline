# Bugs

One entry per bug, newest first. Write enough that someone who never saw the bug can reproduce it and understand the fix. A bug is closed only when its regression test exists and passes.

## Status

| ID | Title | Found in | Status |
|---|---|---|---|
| (none yet) | | | |

Status values: Open, Fixing, Fixed (test passing), Won't fix (with reason).

## Entry template

```markdown
## B-0xx: <one-line title>
- Found: YYYY-MM-DD, session note link
- Status:
- Feature: F-0xx
- Severity: blocks a run | wrong result | cosmetic
- Repro steps:
  1. ...
- Expected:
- Actual: (paste the error or output, with no secrets)
- Root cause: why it happened, not only where
- Fix: what changed, files
- Regression test: test name and path
- Rollback: link to ROLLBACK entry if the fix touched schema, state format, events or gateway policy
- Decisions: D-0xx if the fix needed one
```
