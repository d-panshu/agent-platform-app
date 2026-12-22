# PROGRESS — AI Agent Platform

## Current milestone
Day 1 — System Design and Database Architecture (in progress)

## Level check (2026-12-22)
- Could not answer any of the 5 questions (async Python, Pydantic, SQL JOIN, schema design, Docker basics).
- Decision: teach fundamentals just in time, inside each milestone, before using them. Expect early milestones to take longer than one day.

## Setup
- LLM provider: Claude API (Anthropic)
- Docker, Python, Git: installed (versions not checked yet)
- Budget: ? (still to answer)
- Dev model: to decide (Opus 5.5 is the default; Haiku 5.5 costs about 40× less)

## Done
- (nothing yet)

## Pending (Day 1)
- [x] Learn: tables, rows, primary keys, foreign keys, one-to-many, join tables, indexes
- [x] Propose the entities for the Agent Platform (my own attempt first)
  - Proposed: users, agents, agent_versions, models, tools, runs, execution_steps, usage_records
  - Review points to resolve: tools attach to a version, not the agent; a run points to a version; join tables; a pointer to the current version; immutable versions; whether usage_records is needed
- [x] Review and agree on the schema (agreed 2026-12-22; system components and API boundaries come on Day 2)
- [ ] Task 1: Git, folders, .gitignore, .env.example, virtualenv
- [ ] Task 2: Docker Compose with Postgres (pgvector image)
- [ ] Task 3: Pytest with a passing smoke test + a DB connection test
- [ ] First commit

## Decisions
- Users and ownership are in the schema from Day 1, with a fake current user until real login exists.
- Versioning: agent_versions are immutable. agents.current_version_id points to the live version. Rollback = move the pointer.
- Tools link to agent_versions (join table agent_version_tools), not to agents.
- Runs point to agent_version_id, so every run records exactly what it executed.
- Create an agent and its first version in ONE transaction (insert agent with NULL version, insert version, update pointer).
- Indexes: agents.owner_id, runs(owner_id, created_at), agent_versions.agent_id, run_steps.run_id. Postgres does not index foreign keys automatically.
- Unique (agent_id, version_number) and unique (run_id, step_number).
- Soft delete (agents.deleted_at). Every agent query filters deleted_at IS NULL as well as owner_id.
- runs.owner_id is denormalized on purpose: faster queries and a direct ownership check.
- No usage_records table for the MVP: tokens and cost are stored on llm steps, and totals on runs. Cost is saved when the call happens, because prices change.

## Blockers
- None

## Next task
Day 1 setup: Tasks 1–3 (Git, Docker Compose, Pytest).
