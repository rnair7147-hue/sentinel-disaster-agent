# AI Disaster Preparedness Agent (Agents for Good Track)

An autonomous, production-grade Community Resilience and Advisory
Assistant engineered for the Kaggle Vibe Coding Capstone project. Built
utilizing the Google Agent Development Kit (ADK), Model Context Protocol
(MCP), and Spec-Driven Development (SDD).

## 🚀 Architectural Blueprint

This project shifts from a standard interactive chatbot to an isolated,
skill-based reactive agent:

1.  **Dynamic Skill Decoupling:** Prompt context is compartmentalized
    inside `.agent/skills/`. Instructions are loaded strictly when
    specific triggers or intents are matched.
2.  **Zero Ambient Authority:** The agent operates under a strict
    Read-Only security configuration, completely isolated from system
    mutation privileges.
3.  **Behavior-Driven Contracts:** System expectations are hardcoded via
    explicit Gherkin-style assertions to mathematically verify output
    formatting stability.

------------------------------------------------------------------------

## 📂 Repository Structure

``` text
sentinel-disaster-agent/
├── .agent/
│   ├── mcp_config.json                 # Project-scoped MCP Routing definitions
│   └── skills/
│       └── emergency-planning/
│           ├── skill.yaml          # Metadata and intent routing triggers
│           └── SKILL.md            # BDD safety guardrails & instructions
├── mcp_server.py                   # Custom Read-Only FastMCP tool provider
├── evaluate_agent.py               # 3-Tier deterministic evaluation harness
└── README.md                       # Systems documentation (This file)
```

## 🛠️ Installation & Setup

### 1. System Requirements

Ensure you have Python 3.10+ installed globally on your machine.

### 2. Install Dependencies

Install the required FastMCP ecosystem package:

``` bash
pip install mcp
```

### 3. Verification within Antigravity CLI (agy)

Open the workspace in the Antigravity TUI to register the local
configurations automatically:

``` bash
agy
```

To verify that the project-isolated tools are active, query the MCP
system inside the agy console:

``` text
/mcp
```

You should see the disaster-preparedness-service safely mounted with
`get_current_location`, `query_supplies_inventory` and `fetch_active_alerts` available.

------------------------------------------------------------------------

## 📊 Automated Evaluation Harness

To run the automated 3-tier testing suite and verify that the safety
envelope, structural types, and behavioral contracts match the Day 5
specification, execute the deterministic test script:

``` bash
python evaluate_agent.py
```

### Expected Output

``` text
🚀 Initializing Disaster Preparedness Agent Evaluation Suite...

Testing Case 1: Verifying Read-Only MCP Tool Data Formats...
  ✅ Pass: Inventory data fetched securely with zero ambient authority.

Testing Case 2: Simulating Active Flash Flood Warning (Zip: 94103)...
  ✅ Pass: Hazard payload accurately identified.
  ✅ Pass: Agent execution path restricted to advisory output only.

🏆 Evaluation Complete: All 3-tier testing assertions passed successfully!
```

------------------------------------------------------------------------

## 🔒 Safety & Security Invariants

-   **Read-Only Enforcements:** The underlying FastMCP pipelines lack
    any data mutation or state change vectors (POST/PUT/DELETE).

-   **Human-in-the-Loop Threshold:** This agent functions purely in an
    advisory capacity. Evacuation strategies and supply check reports
    are written in clean Markdown tables for human interpretation and
    confirmation before deployment.
