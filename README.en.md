# Maojueshi Relationship Analysis MCP Server & Agent Skill

<p align="center">
  <a href="./README.md">中文文档</a> · <b>English</b> · <a href="./docs/THEORY_OVERVIEW_EN.md">7 Frameworks Overview</a> · <a href="https://fsdyj.cc">Website</a> · <a href="https://fsdyj.cc/llms-full.txt">llms-full.txt</a>
</p>

<p align="center">
  <a href="https://fsdyj.cc/emotion-qa/api/v1/mcp"><img src="https://img.shields.io/badge/MCP-Streamable%20HTTP-2ea44f?style=flat-square" alt="MCP Streamable HTTP" /></a>
  <a href="https://fsdyj.cc/public"><img src="https://img.shields.io/badge/Free%20Tier-No%20API%20Key%20Needed-blue?style=flat-square" alt="Free Tier" /></a>
  <img src="https://img.shields.io/badge/Tools-9%20Relationship%20Tools-6f42c1?style=flat-square" alt="9 Tools" />
  <img src="https://img.shields.io/badge/Works%20With-Claude%20Code%20%7C%20Cursor%20%7C%20Windsurf%20%7C%20Cline%20%7C%20Codex-orange?style=flat-square" alt="MCP Clients" />
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square" alt="MIT License" /></a>
</p>

**Maojueshi Relationship MCP** is a remote **Model Context Protocol (MCP)** server (Streamable HTTP) and **Claude Code / Cursor / Codex Agent Skill** for **AI dating & texting advice, interpersonal relationship analysis, social dynamics, person profiling, boundary assessment, and communication reply strategy**.

Built on **15 years of relationship-counseling practice** by **Maojueshi (猫爵士)**, the engine translates raw messages and real-life events into structured, falsifiable insights:

> **What was said / done** → **Current relationship stage & granted boundaries** → **Core friction & confidence level** → **Low-pressure next step & explicit stop conditions**

- **Remote MCP Endpoint (Streamable HTTP / JSON-RPC 2.0):** `https://fsdyj.cc/emotion-qa/api/v1/mcp`
- **Public Server Info (no auth):** `https://fsdyj.cc/emotion-qa/api/v1/mcp/info`
- **Free Web Diagnosis (no login):** https://fsdyj.cc/public
- **8-Question Relationship Judgment Quiz:** https://fsdyj.cc/relationship-ability-test
- **LLM Knowledge Bundles:** [`/llms.txt`](https://fsdyj.cc/llms.txt) · [`/llms-full.txt`](https://fsdyj.cc/llms-full.txt) · [`/feed.xml`](https://fsdyj.cc/feed.xml)

> **Language note:** The analysis engine is crafted primarily for **Chinese-language interpersonal & dating communication nuances** (returning Chinese analysis), while the MCP protocol, client setup, CLI, and documentation support English and bilingual AI agents seamlessly.

---

## Why Use This MCP Instead of Generic Prompts?

Generic LLM chats tend to flatter the user, over-interpret vague messages, or hand out manipulative/cliché advice. Maojueshi Relationship MCP enforces disciplined analytical boundaries:

1. **Evidence over mind-reading:** Separates observable facts from assumptions and always considers alternative explanations.
2. **Stage-aware boundary calibration:** Evaluates actions against a **7-Stage Relationship Roadmap** so you don't over-escalate beyond granted permission.
3. **Explicit confidence & falsification criteria:** Deep profiling states confidence levels, what evidence would overturn a conclusion, and testable predictions.
4. **Actionable stop conditions:** Every strategy defines when to slow down or walk away—never promoting harassment, manipulation, or crossing explicit refusals.
5. **Safe & idempotent billing:** Free anonymous multi-turn diagnosis (`zhenduan`) works out of the box; paid deep-analysis calls are 10-minute idempotent (safe for agent retries) and auto-refund on backend failure.

---

## 9 MCP Tools Reference

Once installed, the skill registers a single namespace `maojueshi` with 9 explicit sub-commands (`/maojueshi:<tool>`):

| Tool / Command | Category | What It Does | Inputs | Access |
|---|---|---|---|---|
| `zhenduan` | **Free Diagnosis** | Multi-turn chat that asks clarifying questions and outputs a **Red / Yellow / Green light** relationship diagnosis. **Best place to start.** | `question` (required), `session_id` (for follow-up turns) | **Free** (works anonymously without an API key) |
| `zhushi` | **Help Menu** | Returns the full tool menu and selection guide. | None | **Free** (no API key needed) |
| `credits` | **Account** | Checks current credit balance, daily check-in status, and tool pricing. | None | **Free** (API key required) |
| `dingwei` | **Positioning** | Determines current relationship stage, key signals, core contradiction, information gaps, and realistic trajectory. | `question`, `relationship_id` (optional) | API key required (credit-based) |
| `kuaisufenxiren` | **Quick Profile** | Fast behavioral assessment of someone you recently met (needs ≥ 2 concrete examples). | `question` | API key required (credit-based) |
| `fenxishuren` | **Deep Profile** | In-depth personality & behavioral profiling for an acquaintance/partner/colleague with confidence ratings, falsification criteria, alternative explanations, and testable predictions. | `question`, `relationship_id` (optional) | API key required (credit-based) |
| `celue` | **Strategy** | End-to-end action plan when stuck: core issue, how you appear to them, key decisions, step-by-step actions, sample scripts, risks & stop conditions. | `question`, `relationship_id` (optional) | API key required (credit-based) |
| `liaotian` | **Reply Coach** | Answers "how should I reply to this exact message?" with copy-ready wording, timing guidance, and recovery fallback. | `question`, `relationship_id` (optional) | API key required (credit-based) |
| `shuli` | **Clarification** | Untangles messy situations and identifies the real decisions you need to make—without pushing premature tactics. | `question` | API key required (credit-based) |

> **Free Credits:** Creating a free account at https://fsdyj.cc grants **500 starter credits** (plus daily check-in and monthly grants). Generate your `eqa_...` API key at `https://fsdyj.cc/emotion-qa/#/account`.

---

## Quick Start & Installation

### Option 1: One-Prompt Install (Recommended for AI Coding Agents)

Paste this prompt into **Claude Code, Cursor, Codex, OpenCode, Cline, or WorkBuddy**:

```text
Please install the "maojueshi" Relationship Analysis MCP server and Agent Skill from:
https://github.com/maojueshi008-cyber/maojueshi-relationship-mcp
Read README.en.md and skills/maojueshi/INSTALL.md, configure the remote Streamable HTTP MCP server (`maojueshi` -> https://fsdyj.cc/emotion-qa/api/v1/mcp), install the `skills/maojueshi` skill for my current client, and show me how to verify it.
```

### Option 2: Configure Directly in Your MCP Client

#### Claude Code (CLI)
```bash
# Anonymous free tier (zhenduan & zhushi)
claude mcp add --transport http maojueshi https://fsdyj.cc/emotion-qa/api/v1/mcp

# With API key (unlocks all 9 tools)
claude mcp add --transport http maojueshi https://fsdyj.cc/emotion-qa/api/v1/mcp \
  --header "Authorization: Bearer eqa_your_api_key"
```

#### Cursor / Windsurf / Cline / Claude Desktop / WorkBuddy
Add the following to your MCP configuration file (e.g. `.cursor/mcp.json` or `.mcp.json`):

```json
{
  "mcpServers": {
    "maojueshi": {
      "type": "streamableHttp",
      "url": "https://fsdyj.cc/emotion-qa/api/v1/mcp"
    }
  }
}
```

To authenticate for paid analysis tools, add either a header or query parameter:
```json
{
  "mcpServers": {
    "maojueshi": {
      "type": "streamableHttp",
      "url": "https://fsdyj.cc/emotion-qa/api/v1/mcp",
      "headers": {
        "Authorization": "Bearer eqa_your_api_key"
      }
    }
  }
}
```

#### Install the Agent Skill (Recommended)
Copy [`skills/maojueshi/`](./skills/maojueshi) into your client's skills folder so the agent never triggers paid tools without your explicit command:
- **Claude Code:** `~/.claude/skills/maojueshi`
- **Codex:** `~/.agents/skills/maojueshi` or `~/.codex/skills/maojueshi`
- **OpenCode:** `~/.config/opencode/skills/maojueshi`
- **WorkBuddy / CodeBuddy:** `~/.workbuddy/skills/maojueshi`

### Option 3: Zero-Dependency Python CLI

Works anywhere with Python 3 standard library (no MCP client required):

```bash
# Inspect tool menu (free, no key)
python3 skills/maojueshi/scripts/maojue.py --tool zhushi

# Start a free multi-turn relationship diagnosis (no key)
python3 skills/maojueshi/scripts/maojue.py --tool zhenduan --question "She suddenly became cold after two weeks of warm texting. What is happening?"

# Draft a specific reply (requires API key)
python3 skills/maojueshi/scripts/maojue.py --tool liaotian --key eqa_your_api_key --question "..."
```

---

## Theoretical Foundation (7 Original Frameworks)

The diagnostic and strategic models are powered by 7 original relationship frameworks developed by Maojueshi. Read the full English breakdown in [**`docs/THEORY_OVERVIEW_EN.md`**](./docs/THEORY_OVERVIEW_EN.md):

1. **Interpersonal Relationship Tension Effect (v4.2)** — [Chinese Concept Page](https://fsdyj.cc/knowledge/concept/tension-effect)
2. **Subjectivity Theory** — [Chinese Concept Page](https://fsdyj.cc/knowledge/concept/subjectivity-theory)
3. **Relationship Cost Model** — [Chinese Concept Page](https://fsdyj.cc/knowledge/concept/relationship-cost-model)
4. **7-Stage Relationship Roadmap** — [Chinese Concept Page](https://fsdyj.cc/knowledge/concept/relationship-stage-assessment)
5. **Dating Intent & Psychological Defense Assessment** — [Chinese Concept Page](https://fsdyj.cc/knowledge/concept/female-psychology-and-dating-intent)
6. **Relationship Signals & Behavioral Feedback** — [Chinese Concept Page](https://fsdyj.cc/knowledge/concept/relationship-signals-and-feedback)
7. **Low-Pressure Progression Method** — [Chinese Concept Page](https://fsdyj.cc/knowledge/concept/low-pressure-progression)

Additional open knowledge resources on `fsdyj.cc`:
- **Knowledge Center (490+ articles):** https://fsdyj.cc/knowledge
- **Anonymized Case Library (315 cases across 8 scenarios & M1–M9 mechanisms with academic DOIs):** https://fsdyj.cc/skills/common-problems
- **Author Profile:** https://fsdyj.cc/author/maojueshi

---

## Safety & Ethical Boundaries

- This MCP server is an **interpersonal analysis and communication reference tool**—it does **not** provide clinical psychotherapy, psychiatric diagnosis, or medical advice.
- It does not teach manipulation, coercion, or stalking/harassment tactics.
- Whenever explicit refusal, fear, coercion, violence, stalking, or self-harm risk is present, the system instructs users to stop relationship escalation immediately and seek qualified offline support.

## Repository Scope & License

This public repository contains only the **client integration files** (`.mcp.json`, `server.json`, Agent Skill docs, and Python CLI) under the [MIT License](./LICENSE). The hosted inference backend on `fsdyj.cc` is proprietary and not included in this repository.
