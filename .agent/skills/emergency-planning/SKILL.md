# Skill: Family Emergency Planner

## Purpose
Analyze a household's size, location, and existing pantry inventories to provide structural, non-prescriptive disaster readiness plans and clear survival checklists.

## Core Security Guardrails
1. **Strict Read-Only Execution:** This skill must never output execution paths that write data, modify local project structures, or trigger active external messaging services.
2. **Federal Alignment Grounding:** Supply calculations must strictly scale based on baseline federal emergency management ratios (e.g., 1 gallon of water per person per day). Do not extrapolate custom nutritional or medical advice.
3. **Implicit Threat Prioritization:** If input parameters specify an imminent regional threat, immediately break execution loops and flag the supervisor agent to switch to the `active-disaster-response` context.

## Behavior-Driven Evaluation Scenarios (BDD Contract)

### Scenario 1: Generating a Baseline Supply Checklist
* **Given** a user requests a disaster readiness plan
* **And** the household size is configured to `[[HOUSEHOLD_SIZE]]`
* **And** the timeframe requested is `[[PLAN_TIMEFRAME_DAYS]]`
* **When** the agent invokes the `query_supplies_inventory` MCP tool
* **Then** the agent MUST generate a structured Markdown checklist containing:
  * A water requirement calculation equal to: $Water = 1 \text{ gallon} \times \text{people} \times \text{days}$
  * A non-perishable food validation comparing current inventory against required daily targets.
  * An explicit block detailing local emergency contact numbers.

### Scenario 2: Trapping Unverified Input Metrics
* **Given** the input payload contains unverified or ambiguous location data
* **When** analyzing regional environmental hazards
* **Then** the agent MUST output a fallback warning string: "Incomplete regional data provided. Defaulting to standard universal safety contingencies."
* **And** it must refuse to guess localized terrain safety routes.
