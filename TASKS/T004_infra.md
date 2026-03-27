# T004 Infrastructure and Runtime

Run ID: `20260327T122318Z`
Owner: Zayne
Target room: devops-room
Status: pending
PROJECT_ROOT: `/workspace/projects/cyberclaw-lab`
HOST_PROJECT_ROOT: `/root/.openclaw/workspace/projects/cyberclaw-lab`
Repo: `https://github.com/timektt/cyberclaw-lab.git`
Branch: `main`

## Goal
Create the runtime scaffolding needed to run the project on the VPS and in containers.

## Requirement
Build a minimal starter project with backend, frontend, docker, QA, and final summary

## Run Guard
- Only act on messages that include `RUN_ID: 20260327T122318Z`
- Ignore queued or stale follow-ups that do not include this exact run ID
- If TASKS/000_flow_manifest.md shows a newer run ID, follow the newer run and ignore this task

## Expected Files
- `docker-compose.yml`
- `backend/Dockerfile or Dockerfile`
- `frontend/Dockerfile or Dockerfile`
- `REPORTS/infra.md`

## Done Condition
- The repo contains a compose or equivalent startup flow
- Container build files exist for the required services
- An infra report records runtime assumptions and commands
