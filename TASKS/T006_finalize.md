# T006 Final Summary

Run ID: `20260327T122318Z`
Owner: Rafayel
Target room: logs
Status: pending
PROJECT_ROOT: `/workspace/projects/cyberclaw-lab`
HOST_PROJECT_ROOT: `/root/.openclaw/workspace/projects/cyberclaw-lab`
Repo: `https://github.com/timektt/cyberclaw-lab.git`
Branch: `main`

## Goal
Write the final project summary, ensure git state is recorded, and close the run.

## Requirement
Build a minimal starter project with backend, frontend, docker, QA, and final summary

## Run Guard
- Only act on messages that include `RUN_ID: 20260327T122318Z`
- Ignore queued or stale follow-ups that do not include this exact run ID
- If TASKS/000_flow_manifest.md shows a newer run ID, follow the newer run and ignore this task

## Expected Files
- `REPORTS/final_summary.md`

## Done Condition
- Final summary exists
- Git state is clean or blocked with a concrete reason
- Logs room received the final summary
