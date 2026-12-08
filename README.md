# LLM Projects: Building AI Agents

This repo holds my work from a six-week course on **agentic AI**, where AI models use tools, make decisions and work together to finish a task.

Each week covers a different framework for building agents and ends with a small working project. The folders are numbered in the order you'd go through them.

> Based on Ed Donner's [Complete Agentic AI Engineering Course](https://edwarddonner.com/2025/04/21/the-complete-agentic-ai-engineering-course/). The original course code is MIT licensed (see [LICENSE](LICENSE)).

---

## What's inside

| Folder | Framework | What you build |
|---|---|---|
| [1_foundations](1_foundations) | Plain Python and the OpenAI API | The basics of calling LLMs, comparing models, and the "agent loop". **Project:** a chatbot that answers questions about me, using my LinkedIn profile and a short summary |
| [2_openai](2_openai) | OpenAI Agents SDK | Agents that write sales emails, use tools and hand work to each other. **Project:** a *Deep Research* app that plans web searches, runs them, writes a report and emails it |
| [3_crew](3_crew) | CrewAI | Teams of agents with set roles. Five small projects: a **debate** between agents, a **financial researcher**, a **stock picker**, a **coder** that writes and runs Python, and an **engineering team** that designs, builds and tests a module |
| [4_langgraph](4_langgraph) | LangGraph | Agent workflows drawn as graphs, with memory. **Project:** *Sidekick*, a personal assistant that can browse the web, run code and check its own work against your goal |
| [5_autogen](5_autogen) | Microsoft AutoGen | Agents that chat, work in teams and run across processes. **Project:** a "creator" agent that writes and launches 20 new agents, each coming up with a business idea (`agent1.py`–`agent20.py`, `idea*.md`) |
| [6_mcp](6_mcp) | Model Context Protocol (MCP) | Connecting agents to outside tools through MCP servers. **Project:** a simulated *trading floor* where four AI traders with different strategies buy and sell stocks, with a live dashboard |

Most folders have numbered notebooks (`1_lab1.ipynb`, `2_lab2.ipynb`, …). Start with lab 1 and go in order.

---

## Getting started

### 1. What you need

- **Python 3.12**
- **[uv](https://docs.astral.sh/uv/)**, a fast Python package manager. Install it with:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- An **OpenAI API key** at minimum. Some projects need other keys (see step 3).

### 2. Install

```bash
git clone https://github.com/Alakshendra1311/llm-projects.git
cd llm-projects
uv sync
```

`uv sync` creates a `.venv` folder and installs everything listed in `pyproject.toml`.

### 3. Add your API keys

Create a file called `.env` in the repo's top folder. **Never commit this file**: `.gitignore` already keeps it out of Git.

```bash
# Needed for almost everything
OPENAI_API_KEY=sk-...

# Optional: only the projects that use them need these
ANTHROPIC_API_KEY=
GOOGLE_API_KEY=
DEEPSEEK_API_KEY=
GROQ_API_KEY=
SERPER_API_KEY=        # web search (CrewAI projects)
PUSHOVER_USER=         # push notifications to your phone
PUSHOVER_TOKEN=
SENDGRID_API_KEY=      # sending emails (Deep Research)
BRAVE_API_KEY=         # web search MCP server (week 6)
POLYGON_API_KEY=       # stock prices (week 6 trading floor)
LANGSMITH_API_KEY=     # tracing LangGraph runs (week 4)
```

### 4. Run something

**Notebooks:** open any `.ipynb` file in VS Code or Cursor and pick the `.venv` Python as the kernel.

**Apps:** run each one from inside its folder.

| To run | Command |
|---|---|
| Career chatbot (week 1) | `cd 1_foundations && uv run app.py` |
| Deep Research (week 2) | `cd 2_openai/deep_research && uv run deep_research.py` |
| A CrewAI project (week 3) | `cd 3_crew/debate && crewai run` (works the same for any crew folder) |
| Sidekick (week 4) | `cd 4_langgraph && uv run playwright install chromium && uv run app.py` |
| Agent creator (week 5) | `cd 5_autogen && uv run world.py` |
| Trading floor (week 6) | `cd 6_mcp && uv run app.py` for the dashboard, and `uv run trading_floor.py` in a second terminal to start the traders |

> **CrewAI** is installed as a separate command-line tool. Install it once:
> `uv tool install crewai==0.130.0 --python 3.12`

---

## A note on costs

These projects call paid APIs. Most runs cost a few cents, but the multi-agent projects (the engineering team, the 20-agent creator and the trading floor) make many calls. Watch your usage on your provider's dashboard, and set a spending limit if you can.

## Folder layout at a glance

```
llm-projects/
├── 1_foundations/   # LLM basics and the career chatbot
├── 2_openai/        # OpenAI Agents SDK and Deep Research
├── 3_crew/          # CrewAI multi-agent projects
├── 4_langgraph/     # LangGraph and the Sidekick assistant
├── 5_autogen/       # AutoGen and the agent creator
├── 6_mcp/           # MCP and the trading floor
├── pyproject.toml   # Python dependencies
└── .env             # your API keys (you create this; it is not in the repo)
```
