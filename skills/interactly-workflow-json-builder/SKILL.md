---
name: interactly-workflow-json-builder
description: Build, validate and debug Interactly (interactly.ai) Builder Studio workflows as importable v2 bundle JSON. Use when the user wants an Interactly voice/chat agent workflow, router plus specialist agents, tool/API nodes, edges, prompts, or pastes an Interactly import/run error.
---

# Interactly workflow builder

Produces a JSON file the user imports in Builder Studio (Create workflow > Import > Import Bundle). Imports always create a NEW workflow. Never publish or activate for the user; they save and run from the Builder.

## Flow

1. **Ask only what is missing**, as multiple-choice with an "other / anything is fine" option. Typical: goal and channel (voice/chat), agents and what each does, which LLM (default `openai` / `gpt-6-luna` low reasoning; or any in `assets/schema_catalog.json` > llm_configs), external APIs (base URL, auth via a Secret global variable), global variable names, verification before routing, fallback when nothing fits (callback).
2. **Offer a diagram** (mermaid) with each agent's job. If declined, go straight to JSON.
3. **Write a spec** (see `examples/clinic-router.spec.json`), then:
   - `python scripts/iwf.py build spec.json -o workflow.json --mermaid diagram.md`
   - `python scripts/iwf.py validate workflow.json --globals a,b --channel voice`
   Fix every ERROR before delivering; explain remaining warnings and where runtime errors are likely.
4. **Error loop**: user pastes the error or the exported JSON. Run `iwf.py explain "<text>"` and `iwf.py validate`, fix, return the new file and say what caused it.

Other commands: `diagram`, `summarize`. Rebuild the catalog with `scripts/refresh_schema.py` (public OpenAPI spec: https://api-prod.interactly.ai/api-docs/workflows/api.json).

## Core rules (all learned from real runs)

- Exactly one `is_start` node. Start with a `say_static` greeting (a `say_llm` start waits for the caller's first message).
- `{{x}}` = global variable / run input. `[[x]]` = runtime variable (edge `args_schema`, tool result mappings, `result_runtime_variable_name`). Mixing them gives empty ids like `/patients//appointments`.
- Secrets are masked (`********`, HTTP 401) when an LLM node calls a tool itself. Put authenticated calls in `tool_node`s; the agent triggers them through a conditional edge.
- Inline tools need `name` and `description`. Leave `tool_arguments` empty; put `[[var]]` in the URL/body.
- Conditional edge = an LLM tool call. Give each a unique name, a full-sentence condition and `args_schema` (`{type: object, properties, required}`); say in the agent prompt when to use it. Prefer `condition_freeform`; `condition_expression` grammar is undocumented (unverified).
- Agents that speak and fire an edge in the same turn stall. Fetch first: router > fetch tool_node (direct edge) > agent, and show results in the prompt (`TOOL RESULTS: [[var]]`).
- Never tell an agent to "say nothing" (error: "LLM response did not yield any AIMessage segments").
- Specialists need an explicit hand-back-to-router edge and a prompt line for it; the router needs a fallback ("a staff member will call you back").
- State today's date, timezone and UTC conversion in a shared prompt block; tell agents how to pick among similar items.
- Direct-edge-only cycles loop (`aborted_looping_risk`). One main-thread direct edge per node; companion edges run parallel threads.
- Run "Completed" can hide failed tools: check Logs > Tools.
- Never put keys or tunnel URLs in JSON. Use Secret global variables.

## Node types (33)

say_llm, worker_llm, super_node, say_static, tool_node, workflow_run_fetch, workflow_run_evaluator, start_conversation, end_conversation, send_sms, google_docs, http_request, athena_patients_search/update/create, athena_appointments_create, deduplicate, field_extractor, no_op, pause_workflow, wait, wait_for_signal, terminate_workflow, aws_ecs_* (6), conversation_fetch, analysis_llm, store_analysis, decisions. Exact fields per type: `assets/schema_catalog.json` > nodes. Spec builder passes unknown spec keys straight into the node as raw fields.

## Files

`scripts/iwf.py` (build/validate/diagram/summarize/explain), `scripts/refresh_schema.py`, `assets/schema_catalog.json`, `assets/templates.json` (authentic exported skeletons), `assets/error_kb.json` (22 known errors), `references/` (nodes, edges-tools-config, llm-models, patterns), `examples/`.

Install: copy this folder into `~/.claude/skills/` (Claude Code) or point any coding agent at SKILL.md. Python 3 standard library only.
