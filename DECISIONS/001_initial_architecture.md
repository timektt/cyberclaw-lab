# Initial Architecture Decision

## Date: 2026-03-27

## Decision: Minimal Starter Stack

### Options Considered
1. Node.js/Express + React + Docker Compose
2. Python/FastAPI + Vanilla JS + Docker Compose
3. Go + HTMX + Docker Compose

### Selected: Option 1 - Node.js/Express + React + Docker Compose

#### Rationale
- Node.js/Express: widely used, easy to bootstrap
- React: modern UI, good developer experience
- Docker Compose: simple orchestration for local dev

### Architecture
- Frontend (React) → Backend (Express) → Docker Compose

### Next Steps
1. Implement backend with health endpoint
2. Implement basic frontend
3. Add Docker configuration
4. QA verification
