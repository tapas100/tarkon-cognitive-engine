# tarkon-cognitive-engine

The **Cognitive Engine** is the meta-reasoning brain of the Tarkon platform. It coordinates all cognition-related sub-engines, maintains a unified cognitive state per student session, and decides which cognitive strategies to apply.

---

## Responsibilities

- Orchestrate `tarkon-reasoning-engine`, `tarkon-weakness-detection-engine`, and `tarkon-root-cause-analysis-engine`
- Maintain per-session cognitive context (working memory, attention, load)
- Select the optimal reasoning strategy based on task type and student profile
- Detect cognitive overload and adapt response complexity
- Feed cognitive state into `tarkon-observability`
- Provide a unified `/cognition` API for downstream consumers

---

## Tech Stack

| Layer        | Technology                              |
|--------------|-----------------------------------------|
| Language     | Python 3.12                             |
| Framework    | FastAPI                                 |
| State Store  | Redis (session cognitive state)         |
| Strategy     | LangGraph (cognitive workflow)          |
| LLM Backend  | LiteLLM                                 |
| Testing      | pytest + pytest-asyncio                 |

---

## Project Structure

```
src/
  __init__.py
  api.py
  config.py
  cognitive/
    __init__.py
    state.py           # CognitiveState model
    strategy_selector.py
    load_monitor.py
    coordinator.py
  memory/
    __init__.py
    working_memory.py
    long_term_store.py
  workflows/
    __init__.py
    tutor_workflow.py
    assessment_workflow.py
  models/
    __init__.py
    session.py
    cognitive_event.py
  utils/
    __init__.py
tests/
  test_strategy_selector.py
  test_state.py
docs/
Dockerfile
```

---

## Quick Start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.api:app --reload --port 9005
```

---

## License

MIT
