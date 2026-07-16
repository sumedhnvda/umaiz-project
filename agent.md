# agent.md — AI-First CRM: HCP "Log Interaction" Screen

> This file is the build plan/spec for an AI coding agent (e.g. Claude Code) to implement this
> assignment end-to-end. Follow it top to bottom. Check off each milestone as it's completed.
> Deadline: **36 hours** from assignment start — the schedule at the bottom is built around that.

---

## 1. Objective

Build a working prototype of the **"Log Interaction" screen** for an AI-first CRM's Healthcare
Professional (HCP) module, for use by pharma field representatives. The screen must support
**two equivalent ways to log an interaction**:

1. A **structured form** (HCP, date/time, attendees, topics, materials/samples, sentiment,
   outcomes, follow-ups).
2. A **conversational chat interface** where the rep can just describe the visit in free text
   (or from a transcribed voice note) and an LLM-backed **LangGraph agent** extracts structured
   data, fills the form, and can create/edit the logged interaction via tool calls.

Design mindset: think like a life-sciences/pharma CRM product designer (Veeva/Salesforce Health
Cloud style), not a generic todo app.

---

## 2. Tech Stack (mandatory, do not substitute)

| Layer            | Choice                                                              |
|------------------|----------------------------------------------------------------------|
| Frontend         | React (Vite), Redux Toolkit for state                               |
| Backend          | Python, FastAPI                                                     |
| AI agent framework | **LangGraph** (mandatory — submissions without it are rejected)   |
| LLM provider     | **Groq** — primary model `gemma2-9b-it`, secondary/context model `llama-3.3-70b-versatile` |
| Database         | PostgreSQL (preferred) or MySQL, via SQLAlchemy + Alembic            |
| Font             | Google Inter                                                        |
| Python env/deps  | **uv** (not pip/poetry/conda directly)                              |
| Node/frontend tooling | **Vite** (`npm create vite@latest`)                            |

Get a Groq API key from https://console.groq.com (create a new token) before starting — store it
in backend `.env`, never commit it.

---

## 3. Repository layout

Single GitHub repo, two top-level app folders, so both frontend and backend ship together:

```
hcp-log-interaction/
├── agent.md
├── README.md
├── .gitignore
├── backend/
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── .env.example
│   ├── .python-version
│   ├── app/
│   │   ├── main.py                  # FastAPI app entrypoint
│   │   ├── config.py                # settings via pydantic-settings
│   │   ├── database.py              # SQLAlchemy engine/session
│   │   ├── models/                  # SQLAlchemy ORM models
│   │   │   ├── hcp.py
│   │   │   ├── interaction.py
│   │   │   ├── material.py
│   │   │   └── sample.py
│   │   ├── schemas/                 # Pydantic request/response schemas
│   │   │   ├── hcp.py
│   │   │   ├── interaction.py
│   │   │   └── chat.py
│   │   ├── routers/                 # FastAPI routers
│   │   │   ├── hcps.py
│   │   │   ├── interactions.py
│   │   │   ├── materials.py
│   │   │   └── chat.py              # /chat endpoint -> invokes LangGraph agent
│   │   ├── agent/                   # LangGraph agent package
│   │   │   ├── graph.py             # StateGraph definition (nodes + edges)
│   │   │   ├── state.py             # AgentState TypedDict
│   │   │   ├── llm.py               # Groq ChatGroq client(s)
│   │   │   ├── prompts.py           # system prompts
│   │   │   └── tools/
│   │   │       ├── log_interaction.py
│   │   │       ├── edit_interaction.py
│   │   │       ├── search_hcp.py
│   │   │       ├── summarize_notes.py
│   │   │       ├── suggest_followups.py
│   │   │       └── search_materials.py
│   │   └── seed.py                  # seed sample HCPs/materials for demo
│   └── alembic/                     # migrations
│       └── versions/
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   ├── .env.example
│   └── src/
│       ├── main.jsx
│       ├── App.jsx
│       ├── index.css                # Inter font, CSS variables
│       ├── store/
│       │   ├── store.js
│       │   └── slices/
│       │       ├── interactionSlice.js
│       │       ├── hcpSlice.js
│       │       └── chatSlice.js
│       ├── api/
│       │   └── client.js            # axios instance + endpoints
│       └── components/
│           ├── LogInteractionScreen.jsx   # two-pane layout: form + chat
│           ├── InteractionForm/
│           │   ├── InteractionForm.jsx
│           │   ├── HcpSearchField.jsx
│           │   ├── MaterialsSamplesField.jsx
│           │   ├── SentimentPicker.jsx
│           │   └── FollowUpSuggestions.jsx
│           └── ChatAssistant/
│               ├── ChatAssistant.jsx
│               ├── ChatMessage.jsx
│               └── ChatInput.jsx
└── demo/
    └── (screenshots / recording notes, not the video itself)
```

---

## 4. Backend setup — using `uv`

```bash
# from repo root
mkdir -p backend && cd backend

# create project + pin python version
uv init --python 3.11 .
uv venv                       # creates .venv

# core dependencies
uv add fastapi "uvicorn[standard]" sqlalchemy alembic psycopg2-binary \
       pydantic pydantic-settings python-dotenv

# AI stack
uv add langgraph langchain langchain-groq groq

# dev dependencies
uv add --dev pytest httpx ruff

# run the app
uv run uvicorn app.main:app --reload --port 8000

# run migrations
uv run alembic upgrade head

# lint/test
uv run ruff check .
uv run pytest
```

`.python-version` and `uv.lock` get committed; `.venv/` is gitignored. `uv run <cmd>` is used for
every command instead of activating the venv manually, so the README instructions stay
copy-pasteable and reproducible for the reviewer.

`.env` (gitignored, `.env.example` committed):
```
GROQ_API_KEY=your_key_here
GROQ_MODEL_PRIMARY=gemma2-9b-it
GROQ_MODEL_CONTEXT=llama-3.3-70b-versatile
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/hcp_crm
```

---

## 5. Frontend setup — using Vite + React

```bash
# from repo root
npm create vite@latest frontend -- --template react
cd frontend
npm install

# state management
npm install @reduxjs/toolkit react-redux

# http + utilities
npm install axios

# fonts: use Google Fonts CDN import (simplest) in index.html/index.css:
# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
# then set  --font-sans: 'Inter', sans-serif;  and apply via body { font-family: var(--font-sans); }

npm run dev        # local dev server, defaults to http://localhost:5173
```

`.env` for frontend (Vite requires the `VITE_` prefix):
```
VITE_API_BASE_URL=http://localhost:8000
```

---

## 6. Database schema (Postgres/MySQL via SQLAlchemy)

Minimum tables to support the screen shown in the assignment mock:

- **hcps**: `id, name, specialty, institution, created_at`
- **interactions**: `id, hcp_id (FK), interaction_type, occurred_at, attendees (JSON/text[]),
  topics_discussed, sentiment (enum: positive/neutral/negative), outcomes, follow_up_actions,
  created_via (enum: form/chat), raw_chat_transcript (nullable), created_at, updated_at`
- **materials**: `id, name, type, url`
- **interaction_materials**: join table `(interaction_id, material_id)`
- **samples**: `id, name, sku`
- **interaction_samples**: join table `(interaction_id, sample_id, quantity)`

Use Alembic for one initial migration; add a `seed.py` that inserts a handful of demo HCPs and
materials so the video walkthrough has real data to search over.

---

## 7. FastAPI backend — REST endpoints

| Method | Path                          | Purpose                                      |
|--------|--------------------------------|-----------------------------------------------|
| GET    | `/hcps?query=`                 | search/autocomplete HCPs                      |
| GET    | `/materials?query=`            | search materials                               |
| GET    | `/samples?query=`              | search samples                                 |
| POST   | `/interactions`                | create interaction (structured form submit)    |
| GET    | `/interactions/{id}`           | fetch one                                      |
| PATCH  | `/interactions/{id}`           | edit interaction (form-based edit)             |
| GET    | `/interactions`                | list/filter (for a future history view)        |
| POST   | `/chat`                        | send a chat message; body: `{session_id, message}`; invokes the LangGraph agent and returns the assistant reply **plus** any structured draft/patch to apply to the form |

The `/chat` endpoint is the bridge between the conversational UI and the LangGraph agent — every
chat turn goes in, and the agent decides (via tool calls) whether to just reply, or to actually
call `log_interaction`/`edit_interaction` against the DB.

---

## 8. LangGraph agent design

### 8.1 Role of the agent
The LangGraph agent is the AI layer that sits behind **both** the chat panel and (indirectly) the
form. Its job:
- Understand a rep's free-text or voice-transcribed description of an HCP visit.
- Extract structured entities (HCP name, topics, materials shared, samples given, sentiment,
  outcomes, follow-ups) using the LLM.
- Decide which tool(s) to call to persist or update that data.
- Ask a clarifying question when required data is missing/ambiguous (e.g. can't resolve which
  HCP by name) instead of guessing.
- Proactively suggest next-best-actions (follow-up tasks) based on the conversation and HCP
  history — this is what powers the "AI Suggested Follow-ups" panel in the mock.

### 8.2 State (`app/agent/state.py`)
```python
class AgentState(TypedDict):
    session_id: str
    messages: Annotated[list[BaseMessage], add_messages]
    hcp_context: dict | None       # resolved HCP once known
    interaction_draft: dict        # accumulating structured fields
    active_interaction_id: int | None  # set once logged, enables edit_interaction
    pending_clarification: str | None
```

### 8.3 Graph shape (`app/agent/graph.py`)
```
START
  → router_node        (decide: needs tool binding vs plain reply)
  → llm_node            (Groq gemma2-9b-it, bound with the 6 tools below;
                          llama-3.3-70b-versatile used when the draft/context
                          exceeds a token threshold, or for the summarization
                          tool specifically, since it benefits from the larger model)
  → tool_node           (ToolNode executes whichever tool(s) the LLM called)
  → llm_node            (loop back to let the model respond using tool results)
  → END (when no further tool calls requested)
```
Use `langgraph.prebuilt.ToolNode` and `langgraph.graph.StateGraph` with a conditional edge
(`tools_condition`) that loops between `llm_node` and `tool_node` until the model responds with
plain text instead of a tool call. Persist state per `session_id` with LangGraph's checkpointer
(in-memory `MemorySaver` is fine for the assignment scope) so a chat thread has memory across
turns.

### 8.4 Tools (minimum 5 — 6 defined here)

1. **`log_interaction`** *(mandatory)*
   - Input: partially/fully structured interaction fields extracted so far.
   - Behavior: if required fields are missing, calls the LLM internally to do entity extraction
     over the raw message history (HCP name → resolved via `search_hcp`, topics, sentiment
     inferred from tone, materials/samples mentioned matched via `search_materials`), fills the
     gaps, then `POST`s to `/interactions` (calls the same service function the FastAPI router
     uses, not the HTTP layer, to avoid a network hop).
   - Output: the created interaction id + the normalized structured object, so the frontend can
     hydrate the form fields from the chat-created record.

2. **`edit_interaction`** *(mandatory)*
   - Input: `interaction_id` (from `active_interaction_id` in state, or resolved from
     conversation, e.g. "actually change the sentiment to positive"), plus the changed field(s).
   - Behavior: diff against current DB row, `PATCH`s only the changed fields, returns the updated
     record.

3. **`search_hcp`** — fuzzy-search the `hcps` table by name/specialty to resolve "Dr. Smith" to a
   specific `hcp_id`, or return multiple candidates for the LLM to ask a clarifying question
   ("Did you mean Dr. Smith at City Hospital or Dr. Smith at Northside Clinic?").

4. **`summarize_notes`** — takes a longer raw note or voice-note transcript and returns a
   structured summary: `{topics_discussed, key_points[], suggested_sentiment}`. This is the tool
   behind the "Summarize from Voice Note (Requires Consent)" button in the mock; uses
   `llama-3.3-70b-versatile` for better long-context summarization quality.

5. **`suggest_followups`** — given the current interaction draft + the HCP's past interaction
   history (queried from DB), returns 2–4 concrete next-best-actions (e.g. "Schedule follow-up
   meeting in 2 weeks", "Send Phase III PDF"), matching the "AI Suggested Follow-ups" panel.

6. **`search_materials`** — fuzzy-search `materials`/`samples` tables so the LLM can match
   free-text mentions ("gave her the oncology brochure") to actual catalog items and attach their
   ids to the interaction.

Each tool is a plain Python function decorated with `@tool` from `langchain_core.tools`, with a
docstring + typed args (Pydantic model) so Groq's function-calling can select/populate them
reliably.

### 8.5 Groq client (`app/agent/llm.py`)
```python
from langchain_groq import ChatGroq

llm_primary = ChatGroq(model="gemma2-9b-it", temperature=0.2)
llm_context = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2)

llm_with_tools = llm_primary.bind_tools(ALL_TOOLS)
```
Keep both clients available; route to `llm_context` specifically inside `summarize_notes` and as
a fallback if `gemma2-9b-it` hits a context-length error.

---

## 9. Frontend architecture

- **`LogInteractionScreen.jsx`** — two-pane layout matching the mock: left = structured form,
  right = "AI Assistant" chat panel. Both panels operate on the *same* Redux interaction-draft
  state, so a field filled via chat visibly populates the form (and vice versa).
- **Redux slices**:
  - `interactionSlice` — current draft fields, `activeInteractionId`, save status.
  - `hcpSlice` — search results/autocomplete cache.
  - `chatSlice` — `sessionId`, message list, loading state.
- **`InteractionForm.jsx`** — controlled inputs bound to `interactionSlice`; on manual submit,
  dispatches a thunk that `POST /interactions` (or `PATCH` if already created via chat).
- **`ChatAssistant.jsx`** — message list + input; on send, dispatches a thunk that `POST /chat`
  with `{session_id, message}`, appends the assistant reply, and if the response includes a
  structured patch, merges it into `interactionSlice` so the form updates live.
- **`HcpSearchField.jsx`** — debounced call to `GET /hcps?query=`.
- **`MaterialsSamplesField.jsx`** — debounced search + add for materials/samples.
- **`SentimentPicker.jsx`** — the positive/neutral/negative radio group.
- **`FollowUpSuggestions.jsx`** — renders `suggest_followups` output as clickable chips that add
  themselves to the Follow-up Actions textarea.
- Global styling: import Inter in `index.css`, set as the base `font-family`, define a small set
  of CSS variables for colors/spacing so the screen reads as a polished product rather than
  unstyled inputs (see `frontend-design` conventions: consistent spacing scale, one accent color,
  clear typographic hierarchy for section labels vs input values).

---

## 10. End-to-end flow to demo in the video

1. Rep opens Log HCP Interaction screen.
2. **Chat path**: rep types "Met Dr. Sharma, discussed OncoBoost Phase III data, shared the
   brochure, she seemed positive" → agent resolves HCP via `search_hcp`, extracts fields, calls
   `log_interaction`, replies with confirmation → form panel populates live → suggested
   follow-ups appear.
3. Rep edits one field via chat ("actually make the sentiment neutral") → agent calls
   `edit_interaction` → form updates.
4. **Form path**: start a second interaction purely via the structured form, submit manually.
5. Show the DB record (via a quick `/interactions/{id}` call or DB browser) to prove persistence.

---

## 11. Build schedule (fits the 36-hour deadline)

- **Hours 0–2**: repo scaffold (`uv init`, `vite create`), `.env` files, Groq key created, DB
  provisioned, this `agent.md` committed.
- **Hours 2–6**: DB models + Alembic migration + seed script; FastAPI CRUD routers for
  hcps/materials/interactions (no AI yet) — get structured-form path fully working first.
- **Hours 6–8**: Frontend scaffold — layout, Redux store, `InteractionForm` wired to the CRUD
  endpoints end-to-end (form-only submission works).
- **Hours 8–16**: LangGraph agent — state, graph wiring, all 6 tools, `/chat` endpoint. Test with
  a script/CLI before wiring the UI.
- **Hours 16–20**: `ChatAssistant.jsx` wired to `/chat`; live sync between chat and form state.
- **Hours 20–24**: styling pass (Inter font, spacing, mock-fidelity), suggested-follow-ups chips,
  edge cases (ambiguous HCP name, missing fields).
- **Hours 24–28**: manual QA of both paths, fix bugs, write `README.md` (setup, run, architecture
  diagram, tool list, known limitations).
- **Hours 28–32**: record the 10–15 min walkthrough video (see checklist below).
- **Hours 32–36**: buffer — push to GitHub, fill out the Google Form, submit.

---

## 12. README.md must include

- One-paragraph project description + screenshot.
- Architecture diagram or bullet list (frontend ⇄ FastAPI ⇄ LangGraph agent ⇄ Groq / DB).
- Setup instructions for backend (`uv sync`, `.env`, `uv run alembic upgrade head`,
  `uv run uvicorn app.main:app --reload`) and frontend (`npm install`, `npm run dev`).
- List of the 6 LangGraph tools with a one-line description each.
- Note on which Groq model is used where and why.
- Known limitations / what you'd do with more time.

---

## 13. Video recording checklist (10–15 min)

- [ ] Frontend walkthrough: form fields + chat panel, explain the mock parity.
- [ ] Demo all 6 tools firing (watch server logs / add a debug panel showing tool calls +
      arguments so it's visibly provable, not just "trust me").
- [ ] Explain code structure (backend `app/agent/*`, frontend `store/slices/*`).
- [ ] Summarize, in your own words, what you understood the task to be asking for.

---

## 14. Submission checklist

- [ ] GitHub repo public/accessible, contains `frontend/`, `backend/`, `README.md`, this
      `agent.md`.
- [ ] `.env` / secrets **not** committed; `.env.example` is.
- [ ] Video uploaded (10–15 min) — YouTube unlisted / Drive link, whichever the form accepts.
- [ ] Submit via the Google Form: https://forms.gle/XdvLNBJkbdVDGADM8 — repo link + video link,
      both fields filled in.