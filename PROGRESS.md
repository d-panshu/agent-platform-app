# PROGRESS — AI Agent Platform

## Current milestone
Day 1 — done (2026-12-22). Next: Day 2 — Python refresher, FastAPI, SQLAlchemy, Alembic, agent CRUD

## Level check (2026-12-22)
- Could not answer any of the 5 questions (async Python, Pydantic, SQL JOIN, schema design, Docker basics).
- Decision: teach fundamentals just in time, inside each milestone, before using them. Expect early milestones to take longer than one day.

## Setup
- LLM provider: leaning towards Ollama (local, free; already installed; Apple M5 with 16 GB RAM, so 7–8B models). Claude API or Gemini API can be added later for comparison. Consumer Pro plans (Claude or Gemini) don't include API access. Build behind our own LLMProvider interface: OllamaProvider, FakeProvider for tests, and a cloud provider later.
- From inside Docker, Ollama on the Mac is reached at host.docker.internal:11434, not localhost.
- Python 3.14.6, pytest 9.2.0, Docker, Git. Repo: github.com/d-panshu/agent-platform-app (PUBLIC — never commit .env)
- Budget: has Claude Pro ($20/month). Pro does NOT include API credits; the API is billed separately in the Claude Console. Before Day 3: decide whether to add a small amount of API credit. Plan: a fake LLM for most tests, real calls only for a few.
- Dev model: to decide (Opus 5.5 is the default; Haiku 5.5 costs about 40× less)

## Done
- Day 1: schema design agreed; Git repo pushed; Postgres (pgvector/pg16) in Docker Compose; pytest 2/2 passing (smoke + DB connection)

## Pending (Day 1)
- [x] Learn: tables, rows, primary keys, foreign keys, one-to-many, join tables, indexes
- [x] Propose the entities for the Agent Platform (my own attempt first)
  - Proposed: users, agents, agent_versions, models, tools, runs, execution_steps, usage_records
  - Review points to resolve: tools attach to a version, not the agent; a run points to a version; join tables; a pointer to the current version; immutable versions; whether usage_records is needed
- [x] Review and agree on the schema (agreed 2026-12-22; system components and API boundaries come on Day 2)
- [x] Task 1: Git, folders, .gitignore, .env.example, virtualenv
- [x] Task 2: Docker Compose with Postgres (pgvector image)
- [x] Task 3: Pytest with a passing smoke test + a DB connection test
- [x] First commit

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

## Day 1 quiz results
- Q1 rollback: correct. Q2 db vs localhost: correct. Q3 index: explained what an index does, but didn't name which one.
  - Open design question for Day 2: runs has no agent_id. Either join through agent_versions (index runs.agent_version_id) or denormalize agent_id onto runs with an index on (agent_id, created_at).

## Small fixes carried over (do first on Day 2)
- [ ] Bind Postgres to 127.0.0.1 only in docker-compose.yml
- [ ] Pin versions in requirements.txt
- [ ] Make test_db_connects fail clearly if .env values are missing

## Blockers
- None

## Next task
Do the 3 small fixes, then Day 2: API boundaries (which endpoints exist), then FastAPI + SQLAlchemy models for the agreed schema.
