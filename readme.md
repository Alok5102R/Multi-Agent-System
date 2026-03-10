# 🤖 Project Idea Analyst Agent

> **Phase 1 of a Multi-Agent System** — Built with LangChain + LangGraph

---

## Architecture

```
User Input (raw text)
        │
        ▼
┌───────────────────┐
│  intent_parser    │  ← Node 1
│                   │    • Reads the developer's raw idea
│  SystemPrompt +   │    • Extracts structured JSON intent
│  ChatAnthropic    │    • Scores clarity, finds missing info
└────────┬──────────┘
         │  AgentState.parsed_intent (dict)
         ▼
┌───────────────────┐
│  feedback_agent   │  ← Node 2
│                   │    • Reads the structured intent
│  SystemPrompt +   │    • Produces full Markdown report:
│  ChatAnthropic    │      Strengths / Weaknesses / Tech Stack
└────────┬──────────┘      Roadmap / Scorecard / Questions
         │
         ▼
    Final State
  ┌─────────────────────────────────┐
  │ parsed_intent   → dict (JSON)   │
  │ feedback_report → Markdown str  │
  │ messages        → chat history  │
  └─────────────────────────────────┘
```

**LangGraph edges:**  
`START → intent_parser → feedback_agent → END`

---

## Files

| File | Purpose |
|------|---------|
| `main.py`  | CLI — interactive REPL or `--idea` flag |
| `requirements.txt` | Python dependencies |

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your Anthropic API key
export ANTHROPIC_API_KEY=sk-ant-...

# 3a. Interactive mode
python main.py

# 3b. One-shot mode
python main.py --idea "I want to build an AI code review tool for GitHub PRs"
```

---

## Example Output

**Input:** `"I want to build a SaaS that uses AI to auto-generate documentation for any GitHub repo"`

**Parsed Intent (Node 1 output):**
```json
{
  "project_name": "AutoDocs AI",
  "core_idea": "A SaaS platform that auto-generates documentation for GitHub repos using AI.",
  "problem_solved": "Developers rarely write docs; this tool eliminates that friction.",
  "target_users": "Individual developers, open-source maintainers, engineering teams",
  "key_features": ["GitHub integration", "AI doc generation", "Custom templates", "Live preview"],
  "tech_domain": "Web App / SaaS",
  "complexity_level": "High",
  "clarity_score": 7,
  "missing_info": ["What output formats? (Markdown, HTML, hosted site?)", "Pricing model?"]
}
```

**Feedback Report (Node 2 output):** Full Markdown with Strengths, Risks, Tech Stack, Roadmap, and Scorecard.

---

## Extending into a Multi-Agent System

This is **Phase 1**. Upcoming agents to wire into the same graph:

| Phase | Agent | Role |
|-------|-------|------|
| ✅ 1 | Intent Parser + Evaluator | Understand & critique the idea |
| 🔜 2 | Architecture Planner | Generate system design diagrams |
| 🔜 3 | Task Decomposer | Break idea into dev tickets / sprint plan |
| 🔜 4 | Risk Assessor | Deep-dive technical & business risks |
| 🔜 5 | Pitch Writer | Auto-generate investor one-pager |

All agents share the same `AgentState` TypedDict — just add new fields and nodes.

---

## How It Works (Code Flow)

```python
from agent import analyse_idea

result = analyse_idea("Build a CLI tool that monitors API latency in real-time")

print(result["parsed_intent"])    # structured dict
print(result["feedback_report"])  # markdown string
```