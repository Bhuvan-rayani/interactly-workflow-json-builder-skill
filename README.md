# interactly-workflow-json-builder

An agent skill that designs, builds, validates and debugs [Interactly](https://interactly.ai) Builder Studio workflows. Describe the agent you want; the skill asks only what it needs, writes the system prompts, draws a flowchart, outputs an importable JSON bundle, and fixes it when you paste back an error.

Works with Claude Code and any coding agent that can read a `SKILL.md` and run Python 3 (standard library only).

> Unofficial community project, not affiliated with Interactly. Built from Interactly's public docs and OpenAPI spec (v1.1.0) and from workflows verified by importing and running them.

## Install

Claude Code:
```sh
git clone https://github.com/Bhuvan-rayani/interactly-workflow-json-builder-skill
cd interactly-workflow-json-builder-skill
./install.sh          # Windows: .\install.ps1
```
Other agents: point the agent at `skills/interactly-workflow-json-builder/SKILL.md`.

## Use

Ask your agent, for example: "Build an Interactly workflow for a dental front desk with a router and booking, billing and insurance agents." Import the result in Builder Studio: Create workflow > Import > Import Bundle. Save and run in the Builder; activate only when satisfied.

## Command line

```sh
python skills/interactly-workflow-json-builder/scripts/iwf.py build spec.json -o workflow.json --mermaid diagram.md
python skills/interactly-workflow-json-builder/scripts/iwf.py validate workflow.json --globals api_base_url,api_key --channel voice
python skills/interactly-workflow-json-builder/scripts/iwf.py explain "Function must have a docstring ..."
python skills/interactly-workflow-json-builder/scripts/iwf.py diagram|summarize workflow.json
```

## What the validator catches

Unknown node/edge/tool types, bad ids and dangling edges, start-node count, direct-edge cycles, empty prompts, tools without name/description, `{{global}}` vs `[[runtime]]` mix-ups, undefined variables, secrets in JSON or in LLM-called tools, agents that cannot see tool results, silent-agent prompts, unknown models, malformed `args_schema`, and more.

## Layout

```
skills/interactly-workflow-json-builder/
  SKILL.md                  entry point for the agent
  scripts/iwf.py            build / validate / diagram / summarize / explain
  scripts/refresh_schema.py rebuild the catalog from the OpenAPI spec
  assets/                   schema catalog, authentic templates, known-error list
  references/               node, edge/tool, LLM reference; proven patterns
  examples/                 sample spec, bundle, diagram
tests/                      pytest suite (run in CI)
```

## Known limits

- The `condition_expression` grammar is not documented by Interactly; use plain-text conditions with `args_schema`.
- Model availability depends on your workspace and keys.
- Import always creates a new workflow.

## Development

`pip install pytest && pytest -q`. After Interactly updates its API run `python skills/interactly-workflow-json-builder/scripts/refresh_schema.py`.

MIT licensed.
