# Code Builder
Autonomous multi-agent system that builds full-stack features from a single description.

## Architecture
Four agents coordinate through a shared blackboard with no central orchestrator.

- UI/UX Agent: Produces design specification from feature request
- Frontend Agent: Writes HTML, CSS, and JavaScript from design spec
- Backend Agent: Writes FastAPI backend from feature request and frontend code
- Tester Agent: Reviews all three, identifies bugs, and routes to the correct agent for fixes

## Follow a feature through the graph

The [example request](main.py) asks for a login page. The [agents](agents.py) share a [typed state](state.py). The [graph](graph.py) routes review feedback to the responsible agent. Review the generated code before using it. The tester performs model-based review and can miss runtime errors.

## Run locally

From the checkout root, create a local `.env` with `OPENAI_API_KEY`. The sample calls a hosted model and may incur costs.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

The first run may download a Chroma embedding model. The application stores past feedback in `agent_memory.json` and `chroma_memory/` locally. See [memory storage](memory.py) and the [API map](API_MAP.md).

## Architecture at a glance

```mermaid
flowchart TD
    A["Submit a feature request"] --> B["Coordinate agents through shared state"] --> C["Route review feedback"]
```
