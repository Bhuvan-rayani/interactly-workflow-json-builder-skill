#!/usr/bin/env python3
"""iwf - Interactly workflow toolkit: build, validate, diagram, summarize, explain.

    python scripts/iwf.py build     spec.json -o workflow.json [--mermaid diagram.md]
    python scripts/iwf.py validate  workflow.json [--globals a,b,c] [--channel voice|chat] [--json]
    python scripts/iwf.py diagram   workflow.json [-o diagram.md]
    python scripts/iwf.py summarize workflow.json
    python scripts/iwf.py explain   "pasted error text"            (or: explain --file error.txt)

Only the standard library. Reads assets/schema_catalog.json (rebuild with refresh_schema.py) and assets/templates.json
(authentic skeletons exported from Interactly). Never writes secrets: headers must use {{global_variable}} placeholders.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
CATALOG = json.loads((ASSETS / "schema_catalog.json").read_text(encoding="utf-8"))
TEMPLATES = json.loads((ASSETS / "templates.json").read_text(encoding="utf-8"))
ERROR_KB = json.loads((ASSETS / "error_kb.json").read_text(encoding="utf-8")) if (ASSETS / "error_kb.json").exists() else []

LLM_NODES = {"say_llm", "worker_llm"}
RESERVED_GLOBALS = {"now", "date", "time", "year", "month", "day", "hour", "minute", "workflow_invoke_count"}
NS = uuid.UUID("6f1c5d0e-8d7b-4b57-9f58-5a1f0c2d9a11")
RE_RT = re.compile(r"\[\[([^\[\]]+?)\]\]")
RE_GL = re.compile(r"\{\{([^{}]+?)\}\}")
SECRET_NAME = re.compile(r"(key|token|secret|password|passwd|auth|credential|bearer)", re.I)

# spec keys the builder understands for a node (everything else is passed through as a raw field of the node)
SPEC_RESERVED = {"id", "type", "name", "description", "start", "prompt", "backchannel_prompt", "messages", "selection", "word_for_word", "llm", "tools", "tool",
                 "tool_arguments", "structured_output", "error_message", "global", "guardrail", "retry", "note"}


# ---------------------------------------------------------------------------------------------------------------- helpers
def uid(prefix: str, seed: str) -> str:
    return f"{prefix}_{uuid.uuid5(NS, seed)}"


def jcopy(x):
    return copy.deepcopy(x)


def walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}[{i}]")


def schema_default(f: dict):
    if "default" in f:
        return jcopy(f["default"])
    t = f.get("type", "")
    if t.startswith("array"):
        return []
    return None


# ---------------------------------------------------------------------------------------------------------------- LLM config
PROVIDER_TO_TYPE = {v["provider"]: k for k, v in CATALOG["llm_configs"].items() if v.get("provider")}


def make_llm_config(spec: dict | None, seed: str) -> dict:
    """spec: {"provider":"openai","model":"gpt-6-luna","reasoning_effort":"low", ...extra raw fields}"""
    spec = dict(spec or {})
    if spec.get("named_config_id"):
        c = jcopy(TEMPLATES["llm_config_openai"])
        c.update(logical_id=uid("llm", seed), named_llm_config_id=spec["named_config_id"], named_llm_config_name=spec.get("named_config_name"))
        return c
    provider = spec.pop("provider", "openai")
    ltype = PROVIDER_TO_TYPE.get(provider)
    if not ltype:
        raise SystemExit(f"unknown llm provider {provider!r}; use one of {sorted(PROVIDER_TO_TYPE)}")
    fields = CATALOG["llm_configs"][ltype]["fields"]
    cfg = {k: schema_default(v) for k, v in fields.items()}
    cfg.update(logical_id=uid("llm", seed), provider=provider, type=ltype)
    if ltype == "openai_llm":                       # authentic skeleton for the most common case
        cfg = {**jcopy(TEMPLATES["llm_config_openai"]), "logical_id": uid("llm", seed), "provider": provider, "type": ltype}
    for k, v in spec.items():
        cfg[k] = v
    return cfg


# ---------------------------------------------------------------------------------------------------------------- tools
def make_tool_config(t: dict, seed: str) -> dict:
    kind = t.get("kind", "external_api")
    if kind not in CATALOG["tools"]:
        raise SystemExit(f"tool kind {kind!r} unknown; use one of {sorted(CATALOG['tools'])}")
    fields = CATALOG["tools"][kind]["fields"]
    tc = {k: schema_default(v) for k, v in fields.items()}
    if kind == "external_api":
        tc = jcopy(TEMPLATES["tool_node"]["tool_config"])
    tc["logical_id"] = uid("tool", seed)
    tc["type"] = kind
    tc["name"] = t.get("name", "tool")
    tc["description"] = t.get("description", "")
    if kind == "external_api":
        tc["api_endpoint"] = t.get("url", t.get("api_endpoint", ""))
        tc["api_method"] = t.get("method", t.get("api_method", "GET"))
        tc["api_headers"] = t.get("headers", t.get("api_headers", {}))
        tc["api_body"] = t.get("body", t.get("api_body"))
    if "result_var" in t:
        tc["result_runtime_variable_name"] = t["result_var"]
    if "mappings" in t:
        tc["result_variable_mappings"] = [{"target_variable_name": m["var"], "result_path": m.get("path"), "scope": m.get("scope", "thread"),
                                           "default": m.get("default"), "required": m.get("required", False)} for m in t["mappings"]]
    if "args" in t:
        tc["args_schema"] = args_to_schema(t["args"], t.get("required"))
    for k, v in t.items():
        if k in fields and k not in ("name", "description", "type", "logical_id") and k not in tc.get("_set", []):
            tc[k] = v
    for k in ("kind", "url", "method", "headers", "body", "result_var", "mappings", "args", "required"):
        tc.pop(k, None) if k not in fields else None
    return tc


def args_to_schema(args, required=None) -> dict | None:
    """{"first_name": "caller first name"} -> JSON schema object; a full schema dict (has "type") passes through."""
    if args is None:
        return None
    if isinstance(args, dict) and args.get("type") == "object" and "properties" in args:
        return args
    props = {}
    for k, v in args.items():
        props[k] = jcopy(v) if isinstance(v, dict) else {"type": "string", "description": str(v)}
    return {"type": "object", "properties": props, "required": list(props) if required is None else list(required)}


# ---------------------------------------------------------------------------------------------------------------- nodes
def base_node(ntype: str, name: str, seed: str) -> dict:
    """Common node fields, taken from the authentic say_static skeleton (identical across node types)."""
    st = TEMPLATES["say_static"]
    keep = ["logical_id", "name", "description", "workflow_id", "version_number", "disabled", "miscellaneous", "primary_category", "secondary_category",
            "is_start", "is_guardrail_node", "global_node_config", "self_loop_config", "on_failure"]
    n = {k: jcopy(st[k]) for k in keep}
    n.update(logical_id=uid("node", seed), name=name, type=ntype, is_start=False)
    return n


def make_node(spec: dict, wf_llm: dict, wf_name: str) -> dict:
    ntype = spec["type"]
    if ntype not in CATALOG["node_types"]:
        raise SystemExit(f"node {spec.get('id')!r}: unknown type {ntype!r}. Valid: {CATALOG['node_types']}")
    seed = f"{wf_name}/{spec['id']}"
    name = spec.get("name", spec["id"])
    if ntype in LLM_NODES:
        n = jcopy(TEMPLATES[ntype])
        n.update(logical_id=uid("node", seed), name=name, type=ntype)
        n["main_response_config"] = {"prompt": spec.get("prompt", "")}
        if spec.get("backchannel_prompt"):
            n["backchannel_response_config"] = {"prompt": spec["backchannel_prompt"]}
        n["llms_config"] = make_llm_config(spec.get("llm") or {k: v for k, v in wf_llm.items()}, seed + "/llm")
        if spec.get("tools"):
            n["tools_config"] = {"tools": [make_tool_config(t, f"{seed}/tool/{t.get('name', i)}") for i, t in enumerate(spec["tools"])]}
        if "structured_output" in spec:
            n["structured_output_schema"] = spec["structured_output"]
        if "error_message" in spec:
            n["default_error_message"] = spec["error_message"]
    elif ntype == "say_static":
        n = jcopy(TEMPLATES["say_static"])
        n.update(logical_id=uid("node", seed), name=name)
        n["static_messages_config"] = {"static_messages": list(spec.get("messages", [])), "static_messages_selection_mode": spec.get("selection", "random"),
                                       "word_for_word": spec.get("word_for_word", True)}
    elif ntype == "tool_node":
        n = jcopy(TEMPLATES["tool_node"])
        n.update(logical_id=uid("node", seed), name=name)
        t = spec.get("tool", {})
        n["tool_config"] = make_tool_config(t, seed + "/tool")
        rv = t.get("result_var", "tool_result")
        n["result_runtime_variable_name"] = rv
        n["tool_config"]["result_runtime_variable_name"] = rv
        n["tool_arguments"] = spec.get("tool_arguments", {})
    else:
        n = base_node(ntype, name, seed)
        for k, f in CATALOG["nodes"][ntype]["type_fields"].items():
            n[k] = schema_default(f)
        n["type"] = ntype
        if ntype in ("analysis_llm", "decisions", "workflow_run_evaluator"):
            n["llms_config"] = make_llm_config(spec.get("llm") or wf_llm, seed + "/llm")
            if "prompt" in spec:
                n["main_response_config"] = {"prompt": spec["prompt"]}
    n["description"] = spec.get("description", n.get("description"))
    n["is_start"] = bool(spec.get("start", False))
    if spec.get("global"):
        g = n["global_node_config"]
        g["is_global"] = True
        gc = spec["global"]
        g["condition"].update(condition_freeform=gc.get("when"), args_schema=args_to_schema(gc.get("args")))
        if gc.get("back_when"):
            g["reverse_conditional_edge"].update(condition_freeform=gc["back_when"])
    if spec.get("guardrail"):
        n["is_guardrail_node"] = True
    if spec.get("retry"):
        n["self_loop_config"] = {"enabled": True, "max_retries": spec["retry"].get("max_retries"), "expiry_time": spec["retry"].get("expiry_time"),
                                 "time_between_retries": spec["retry"].get("time_between_retries", 0)}
    for k, v in spec.items():                       # raw passthrough of any schema field (self_loop, wait_for_user_message, duration_seconds, url ...)
        if k not in SPEC_RESERVED:
            n[k] = v
    return n


def make_edge(spec: dict, ids: dict, wf_name: str, i: int) -> dict:
    a, b = spec["from"], spec["to"]
    for x in (a, b):
        if x not in ids:
            raise SystemExit(f"edge {a}->{b}: unknown node id {x!r}")
    seed = f"{wf_name}/edge/{i}/{a}->{b}"
    kind = spec.get("kind") or ("conditional" if ("when" in spec or "expression" in spec) else "direct")
    if kind == "companion":
        e = {"logical_id": uid("edge", seed), "name": spec.get("name"), "description": spec.get("description"), "workflow_id": None, "version_number": 0,
             "disabled": False, "miscellaneous": {}, "source_node_logical_id": ids[a], "destination_node_logical_id": ids[b], "type": "companion"}
        return e
    e = jcopy(TEMPLATES["edge_conditional"] if kind == "conditional" else TEMPLATES["edge_direct"])
    e.update(logical_id=uid("edge", seed), name=spec.get("name"), description=spec.get("description"), source_node_logical_id=ids[a], destination_node_logical_id=ids[b],
             disabled=bool(spec.get("disabled", False)))
    if kind == "conditional":
        c = e["condition"]
        c["condition_freeform"] = spec.get("when")
        c["condition_expression"] = spec.get("expression")
        c["args_schema"] = args_to_schema(spec.get("args"), spec.get("required"))
        if spec.get("say"):
            c["static_messages_config"]["static_messages"] = list(spec["say"])
        if spec.get("say_prompt"):
            c["dynamic_messages_config"]["dynamic_message_prompt"] = spec["say_prompt"]
        if not e.get("description"):
            e["description"] = spec.get("when")
        if spec.get("evaluate_while_waiting"):
            e["evaluate_while_waiting_config"] = spec["evaluate_while_waiting"]
    else:
        if spec.get("thread_id") or spec.get("parallel"):
            e["companion_thread_config"] = {"is_companion_thread": True, "thread_id": spec.get("thread_id"), "stop_with_main_thread": spec.get("stop_with_main_thread", True)}
    return e


def build_bundle(spec: dict) -> dict:
    name = spec["name"]
    wf_llm = spec.get("llm", {"provider": "openai", "model": "gpt-6-luna", "reasoning_effort": "low"})
    wc = jcopy(TEMPLATES["workflow_config"])
    wc.update(logical_id=uid("workflow", name), name=name, description=spec.get("description", ""), nodes=[], edges=[])
    if spec.get("category"):
        wc["category"] = spec["category"]
    wc["llms_config"] = make_llm_config(wf_llm, f"{name}/workflow-llm")
    if spec.get("prompt_prefix"):
        wc["default_prompt_prefix"] = spec["prompt_prefix"]
    if spec.get("prompt_suffix"):
        wc["default_prompt_suffix"] = spec["prompt_suffix"]
    if spec.get("guardrail_strikes"):
        wc["guardrail_strikes_config"] = spec["guardrail_strikes"]
    for k, v in (spec.get("workflow_fields") or {}).items():
        wc[k] = v
    nodes, ids = [], {}
    for ns in spec["nodes"]:
        n = make_node(ns, wf_llm, name)
        if ns["id"] in ids:
            raise SystemExit(f"duplicate node id {ns['id']!r}")
        ids[ns["id"]] = n["logical_id"]
        nodes.append(n)
    edges = [make_edge(es, ids, name, i) for i, es in enumerate(spec.get("edges", []))]
    b = jcopy(TEMPLATES["bundle_wrapper"])
    b["source_workflow_name"] = name
    b["exported_at"] = "2026-01-01T00:00:00"
    b["versions"] = [{"version_number": 0, "version_name": spec.get("version_name", "Initial Version"),
                      "workflow_config": {"workflow_config": wc, "node_configs": nodes, "edge_configs": edges,
                                          "dynamic_variables": spec.get("dynamic_variables", {}), "runtime_variables": spec.get("runtime_variables", {})}}]
    b["active_version_number"] = 0
    return b


# ---------------------------------------------------------------------------------------------------------------- validation
class Report:
    def __init__(self):
        self.items = []

    def add(self, level, code, where, msg, fix=""):
        self.items.append({"level": level, "code": code, "where": where, "message": msg, "fix": fix})

    def count(self, level):
        return sum(1 for i in self.items if i["level"] == level)


def tokens_of(s: str):
    return [m.strip() for m in RE_RT.findall(s)], [m.strip() for m in RE_GL.findall(s)]


def validate_bundle(b: dict, globals_declared: set[str] | None = None, channel: str | None = None) -> Report:
    R = Report()
    if not isinstance(b, dict):
        R.add("error", "BUNDLE_TYPE", "$", "The file is not a JSON object.", "Export a workflow from Builder Studio (Export) or generate one with `iwf.py build`.")
        return R
    if b.get("export_format") != "v2":
        R.add("error", "EXPORT_FORMAT", "export_format", f"export_format is {b.get('export_format')!r}, expected 'v2'.", 'Set "export_format": "v2".')
    versions = b.get("versions")
    if not isinstance(versions, list) or not versions:
        R.add("error", "NO_VERSIONS", "versions", "versions must be a non-empty list.", "Add one version with version_number 0.")
        return R
    nums = [v.get("version_number") for v in versions]
    if len(set(nums)) != len(nums) or any(not isinstance(n, int) for n in nums):
        R.add("error", "VERSION_NUMBERS", "versions", "version_number values must be unique integers.", "Use 0, 1, 2 ...")
    if b.get("active_version_number") not in nums:
        R.add("warn", "ACTIVE_VERSION", "active_version_number", "active_version_number does not match any exported version.", "Set it to one of the version numbers.")
    for vi, v in enumerate(versions):
        _validate_version(R, v, f"versions[{vi}]", globals_declared, channel)
    return R


def _llm_check(R, cfg, where):
    if not isinstance(cfg, dict):
        return
    ltype, prov, model = cfg.get("type"), cfg.get("provider"), cfg.get("model")
    entry = CATALOG["llm_configs"].get(ltype)
    if not entry:
        R.add("error", "LLM_TYPE", where, f"llms_config.type {ltype!r} is not a known LLM config type.", f"Use one of {sorted(CATALOG['llm_configs'])}.")
        return
    if entry.get("provider") and prov != entry["provider"]:
        R.add("error", "LLM_PROVIDER_MISMATCH", where, f"provider {prov!r} does not match type {ltype!r} (expects {entry['provider']!r}).", "Make provider and type agree.")
    models = entry.get("models")
    if models and model and model not in models:
        R.add("warn", "LLM_MODEL_UNKNOWN", where, f"model {model!r} is not in the published list for {ltype}.",
              "Check the exact spelling in the Builder's model dropdown. A company/workspace key can expose extra models; if it works in the UI, ignore this.")
    if models and not model:
        R.add("warn", "LLM_MODEL_MISSING", where, "No model is set.", "Set a model, otherwise the provider default is used.")
    if ltype in ("openai_llm", "azure_openai_llm") and cfg.get("reasoning_effort") not in (None, "minimal", "low", "medium", "high"):
        R.add("warn", "LLM_REASONING", where, f"reasoning_effort {cfg.get('reasoning_effort')!r} is unusual.", "Use minimal, low, medium or high.")
    if cfg.get("temperature") is not None and ltype == "openai_llm" and re.match(r"gpt-(5|6)", str(model or "")):
        R.add("info", "LLM_TEMPERATURE", where, "temperature is set on a reasoning-style GPT model.", "These models may ignore or reject temperature; leave it null unless you tested it.")
    if ltype == "deepseek_llm":
        R.add("warn", "LLM_DEEPSEEK_ROUTING", where, "Interactly's own notes say DeepSeek calls conditional-edge tools unreliably.", "Avoid it for nodes that rely on conditional edges.")


def _validate_version(R, v, vp, globals_declared, channel):
    wcw = v.get("workflow_config") or {}
    wf = wcw.get("workflow_config") or {}
    nodes = wcw.get("node_configs") or []
    edges = wcw.get("edge_configs") or []
    if not wf.get("name"):
        R.add("error", "WF_NAME", f"{vp}.workflow_config.workflow_config.name", "The workflow has no name.", "Set a descriptive name.")
    if not wf.get("description"):
        R.add("info", "WF_DESC", vp, "No workflow description.", "Add one sentence saying what the workflow does.")
    _llm_check(R, wf.get("llms_config"), f"{vp} workflow llms_config")
    byid, byname = {}, {}
    for i, n in enumerate(nodes):
        w = f"node[{i}] {n.get('name')!r}"
        lid = n.get("logical_id")
        if not lid:
            R.add("error", "NODE_ID", w, "Node has no logical_id.", "Give every node a unique logical_id such as node_<uuid>.")
        elif lid in byid:
            R.add("error", "NODE_ID_DUP", w, f"Duplicate node logical_id {lid}.", "Make every logical_id unique.")
        byid[lid] = n
        nm = (n.get("name") or "").strip().lower()
        if not nm:
            R.add("warn", "NODE_NAME", w, "Node has no name.", "Name it; names appear on the canvas and in logs.")
        elif nm in byname:
            R.add("info", "NODE_NAME_DUP", w, f"Duplicate node name {n.get('name')!r}.", "Allowed, but unique names make logs and node-qualified variables ([[Node.var]]) unambiguous.")
        byname[nm] = n
        t = n.get("type")
        if t not in CATALOG["node_types"]:
            R.add("error", "NODE_TYPE", w, f"Unknown node type {t!r}.", f"Valid types: {', '.join(CATALOG['node_types'])}.")
            continue
        allowed = set(CATALOG["nodes"].get(t, {}).get("all_fields", [])) | set(TEMPLATES.get(t, {}))
        extra = [k for k in n if allowed and k not in allowed]
        if extra:
            R.add("warn", "NODE_UNKNOWN_FIELDS", w, f"Fields not in the {t} schema: {', '.join(extra)}.", "Remove them or check the spelling; unknown fields may be rejected or ignored.")
        if n.get("on_failure") not in (None, "route", "abort_workflow"):
            R.add("error", "ON_FAILURE", w, f"on_failure {n.get('on_failure')!r} invalid.", "Use route or abort_workflow.")
        if t in LLM_NODES:
            prompt = (n.get("main_response_config") or {}).get("prompt") or ""
            if not prompt.strip():
                R.add("error", "PROMPT_EMPTY", w, "LLM node has an empty prompt.", "Write the agent's role, rules and what to do with tool results.")
            if len(prompt) > 24000:
                R.add("warn", "PROMPT_LONG", w, f"Prompt is about {len(prompt)//4} tokens.", "Long prompts cost latency and money on every turn; move reference text to a knowledge base.")
            n_cond = sum(1 for e in edges if e.get("source_node_logical_id") == lid and e.get("type") == "conditional")
            if re.search(r"\b(say nothing|do not speak|don't speak|stay silent|without speaking|only trigger the edge|no words)\b", prompt, re.I) and n_cond == 1:
                R.add("warn", "PROMPT_SILENT", w, "The prompt tells the agent to say nothing and only trigger an edge.",
                      'This produced "LLM response did not yield any AIMessage segments" (empty reply = hard error). Let it say a few words, or route through a tool node first.')
            if channel == "voice" and re.search(r"(\*\*|^#|\n#|```|\|.*\|)", prompt) and "never use markdown" not in prompt.lower() and "no markdown" not in prompt.lower():
                R.add("info", "PROMPT_VOICE", w, "Voice channel: the prompt does not forbid markdown or lists.", 'Add "reply in one to three short spoken sentences, no lists, no markdown".')
            _llm_check(R, n.get("llms_config"), w + " llms_config")
            if n.get("max_consecutive_tool_calls", 1) < 1:
                R.add("error", "MAX_TOOL_CALLS", w, "max_consecutive_tool_calls must be at least 1.", "Use 1 (or a small number).")
            for tj, tc in enumerate((n.get("tools_config") or {}).get("tools") or []):
                _validate_tool(R, tc, f"{w} attached tool[{tj}]", llm_called=True)
        elif t == "say_static":
            msgs = (n.get("static_messages_config") or {}).get("static_messages") or []
            if not msgs or not any(str(m).strip() for m in msgs):
                R.add("error", "STATIC_EMPTY", w, "say_static has no message.", "Add at least one non-empty message.")
        elif t == "tool_node":
            tc = n.get("tool_config")
            if not tc:
                R.add("error", "TOOL_NODE_NO_TOOL", w, "tool_node has no tool_config.", "Add an inline external_api (or other) tool_config.")
            else:
                _validate_tool(R, tc, w + " tool_config", llm_called=False)
                if n.get("tool_arguments") and tc.get("type") == "external_api":
                    R.add("warn", "TOOL_ARGUMENTS", w, "tool_arguments is set on an external_api tool node.",
                          "A probe with placeholders here failed with 'tool node error'. Put [[var]] directly in api_endpoint / api_body instead.")
        elif t == "wait":
            d = n.get("duration_seconds")
            if n.get("until") is None and (not isinstance(d, int) or not 1 <= d <= 2592000):
                R.add("error", "WAIT_DURATION", w, "duration_seconds must be 1..2592000 (30 days) when until is empty.", "Set a duration or an ISO-8601 until time with offset.")
        elif t == "terminate_workflow" and n.get("outcome") not in ("completed", "failed", "cancelled"):
            R.add("error", "TERMINATE_OUTCOME", w, f"outcome {n.get('outcome')!r} invalid.", "Use completed, failed or cancelled.")
        elif t == "field_extractor" and not n.get("input_runtime_variable_name"):
            R.add("error", "FE_INPUT", w, "field_extractor needs input_runtime_variable_name.", "Name the runtime variable that holds the JSON to filter.")
        elif t == "deduplicate" and not (n.get("input_runtime_variable_name") and (n.get("dedup_key") or n.get("dedup_key_runtime_variable_name"))):
            R.add("error", "DEDUP_INPUT", w, "deduplicate needs an input variable and a dedup key.", "Set input_runtime_variable_name and dedup_key.")
        elif t == "http_request":
            if not n.get("url"):
                R.add("error", "HTTP_URL", w, "http_request has no url.", "Set url (can use {{globals}} and [[runtime]] values).")
            if str(n.get("method", "GET")).upper() not in CATALOG["enums"]["HttpMethodEnum"]:
                R.add("error", "HTTP_METHOD", w, f"method {n.get('method')!r} invalid.", f"Use {CATALOG['enums']['HttpMethodEnum']}.")
        elif t == "decisions" and not n.get("questions"):
            R.add("error", "DECISIONS_Q", w, "decisions node has no questions.", "Add at least one yes_no, choice or score question.")

    # starts
    starts = [n for n in nodes if n.get("is_start")]
    if len(starts) != 1:
        R.add("error", "START_COUNT", vp, f"{len(starts)} start nodes; exactly one node must have is_start true.", "Mark the first node (usually a say_static greeting) as the start.")
    elif starts[0].get("type") == "say_llm" and starts[0].get("wait_for_user_message", True):
        R.add("warn", "START_LLM_WAITS", f"start node {starts[0].get('name')!r}", "A say_llm start node waits for the caller's first message before speaking.",
              "Start with a say_static greeting, or set wait_for_user_message false so it speaks on pickup.")

    # edges
    out_edges, in_edges = {}, {}
    seen_edge_ids = set()
    for i, e in enumerate(edges):
        w = f"edge[{i}] {e.get('name')!r}"
        lid = e.get("logical_id")
        if lid in seen_edge_ids:
            R.add("error", "EDGE_ID_DUP", w, f"Duplicate edge logical_id {lid}.", "Make edge ids unique.")
        seen_edge_ids.add(lid)
        a, c = e.get("source_node_logical_id"), e.get("destination_node_logical_id")
        if a not in byid or c not in byid:
            R.add("error", "EDGE_DANGLING", w, "Edge points to a node that does not exist.", "Use the logical_id of existing nodes for source_node_logical_id and destination_node_logical_id.")
            continue
        if a == c:
            R.add("warn", "EDGE_SELF", w, "Edge loops a node to itself.", "Use the node's self_loop settings instead unless you really need it.")
        out_edges.setdefault(a, []).append(e)
        in_edges.setdefault(c, []).append(e)
        et = e.get("type")
        if et not in ("direct", "conditional", "companion"):
            R.add("error", "EDGE_TYPE", w, f"Unknown edge type {et!r}.", "Use direct, conditional or companion.")
        if et == "conditional":
            cond = e.get("condition") or {}
            free, expr, schema = cond.get("condition_freeform"), cond.get("condition_expression"), cond.get("args_schema")
            if not (free or expr):
                R.add("error", "COND_EMPTY", w, "Conditional edge has neither condition_freeform nor condition_expression.", "Describe in plain words when this route is taken.")
            if free and expr:
                R.add("info", "COND_BOTH", w, "Both a freeform condition and an expression are set.", "Use one; the expression grammar is not published, test it in the Builder.")
            if expr:
                R.add("info", "COND_EXPR_UNVERIFIED", w, "condition_expression grammar is not documented by Interactly.", "Prefer condition_freeform + args_schema (proven). Test expressions with a one-node run.")
            if schema is not None:
                if not (isinstance(schema, dict) and schema.get("type") == "object" and isinstance(schema.get("properties"), dict)):
                    R.add("error", "ARGS_SCHEMA", w, "args_schema must be a JSON-schema object with type 'object' and a properties map.", "Shape: {type: object, properties: {name: {type: string, description: ...}}, required: [...]}.")
                else:
                    miss = [r for r in schema.get("required", []) if r not in schema["properties"]]
                    if miss:
                        R.add("error", "ARGS_REQUIRED", w, f"required names not in properties: {miss}.", "List only properties that exist.")
                    for pn, pv in schema["properties"].items():
                        if not re.match(r"^[A-Za-z][A-Za-z0-9_]*$", pn):
                            R.add("error", "ARGS_NAME", w, f"args property {pn!r} is not a plain name.", "Use letters, digits and underscores (it becomes [[name]]).")
                        if not isinstance(pv, dict) or "type" not in pv:
                            R.add("warn", "ARGS_PROP", w, f"property {pn!r} has no type.", 'Use {"type": "string", "description": "..."}.')
            src = byid.get(a, {})
            if src.get("type") not in LLM_NODES and src.get("type") is not None and not cond.get("condition_expression"):
                R.add("warn", "COND_FROM_NON_LLM", w, f"Conditional (LLM-decided) edge leaves a {src.get('type')} node.",
                      "Conditional edges are decided by a model tool call or an expression. Out of tool/static nodes use a direct edge.")
        if et == "direct" and isinstance(e.get("companion_thread_config"), dict) and e["companion_thread_config"].get("is_companion_thread"):
            tid = e["companion_thread_config"].get("thread_id")
            if tid and not re.match(r"^[A-Za-z0-9_-]+$", tid):
                R.add("error", "THREAD_ID", w, f"thread_id {tid!r} invalid.", "Use only letters, digits, _ and -.")

    # branching rules
    for a, es in out_edges.items():
        node = byid[a]
        main_direct = [e for e in es if e.get("type") == "direct" and not (e.get("companion_thread_config") or {}).get("is_companion_thread")]
        conds = [e for e in es if e.get("type") == "conditional"]
        if len(main_direct) > 1:
            R.add("error", "MULTI_DIRECT", f"node {node.get('name')!r}", f"{len(main_direct)} direct edges leave this node; only one main-thread direct edge is allowed.",
                  "Use conditional edges to choose, or mark the extra ones as companion (parallel) edges.")
        if main_direct and conds:
            R.add("warn", "DIRECT_AND_COND", f"node {node.get('name')!r}", "A node has both a direct edge and conditional edges.", "Behaviour is hard to predict; use only conditional edges on LLM nodes.")
        names = [e.get("name") for e in conds if e.get("name")]
        if len(names) != len(set(names)):
            R.add("warn", "EDGE_NAME_DUP", f"node {node.get('name')!r}", "Two conditional edges from one node share a name.", "Give each outgoing edge a unique name; the model chooses among them by name and description.")
        for e in conds:
            if not e.get("name") and not e.get("description"):
                R.add("warn", "EDGE_NO_LABEL", f"node {node.get('name')!r}", "A conditional edge has no name or description.", "The model picks edges by name/description; label every one.")
    # reachability + dead ends
    if len(starts) == 1:
        seen, stack = set(), [starts[0]["logical_id"]]
        while stack:
            x = stack.pop()
            if x in seen:
                continue
            seen.add(x)
            for e in out_edges.get(x, []):
                stack.append(e["destination_node_logical_id"])
        for lid, n in byid.items():
            if lid not in seen and not (n.get("global_node_config") or {}).get("is_global"):
                R.add("warn", "UNREACHABLE", f"node {n.get('name')!r}", "No path from the start node reaches this node.", "Add an edge into it, mark it global, or delete it.")
    terminal = {"end_conversation", "terminate_workflow", "store_analysis"}
    for lid, n in byid.items():
        if lid not in out_edges and n.get("type") not in terminal:
            sev = "info" if n.get("type") in LLM_NODES | {"say_static"} else "warn"
            R.add(sev, "DEAD_END", f"node {n.get('name')!r}", "No outgoing edge: the run ends here.",
                  "Fine for a final goodbye or a say_llm that loops on the caller. For anything else add an edge or a terminate_workflow node.")
    # direct-only cycles
    graph = {a: [e["destination_node_logical_id"] for e in es if e.get("type") == "direct"] for a, es in out_edges.items()}
    state = {}

    def dfs(x, path):
        state[x] = 1
        for y in graph.get(x, []):
            if state.get(y) == 1:
                R.add("error", "DIRECT_CYCLE", f"node {byid[y].get('name')!r}", "A cycle made only of direct edges would loop forever (aborted_looping_risk).", "Break it with a conditional edge that needs a caller turn.")
            elif state.get(y) is None:
                dfs(y, path + [y])
        state[x] = 2
    for x in list(graph):
        if state.get(x) is None:
            dfs(x, [x])

    # variables
    defined = set(RESERVED_GLOBALS) | set((wcw.get("dynamic_variables") or {})) | set((wcw.get("runtime_variables") or {}))
    defined_rt = set((wcw.get("runtime_variables") or {}))
    for n in nodes:
        t = n.get("type")
        for k in ("result_runtime_variable_name", "output_runtime_variable_name", "output_variable"):
            v = n.get(k)
            if v:
                defined_rt |= {v, f"{v}_success", f"{v}_error"}
        for q in n.get("questions") or []:
            if isinstance(q, dict) and q.get("name"):
                defined_rt.add(q["name"])
        tcs = [n.get("tool_config")] if n.get("tool_config") else []
        tcs += (n.get("tools_config") or {}).get("tools") or []
        for tc in tcs:
            if not isinstance(tc, dict):
                continue
            rv = tc.get("result_runtime_variable_name")
            if rv:
                defined_rt |= {rv, f"{rv}_success", f"{rv}_error"}
            for m in tc.get("result_variable_mappings") or []:
                if isinstance(m, dict) and m.get("target_variable_name"):
                    defined_rt.add(m["target_variable_name"])
            if tc.get("expand_result_into_runtime_variables"):
                defined_rt.add("*")
        if n.get("structured_output_schema") and isinstance(n["structured_output_schema"], dict):
            props = ((n["structured_output_schema"].get("input_schema") or n["structured_output_schema"]).get("properties") or {})
            defined_rt |= set(props)
    for e in edges:
        sch = ((e.get("condition") or {}).get("args_schema") or {})
        if isinstance(sch, dict):
            defined_rt |= set((sch.get("properties") or {}))
    defined_all = defined | defined_rt
    gl = set(globals_declared) if globals_declared is not None else None
    seen_issue = set()

    def check_text(where, text):
        rts, gls = tokens_of(text)
        for x in rts:
            base = re.split(r"[.\[]", x)[0]
            if base in defined_all or "*" in defined_rt or base.startswith("thread_") or base.lower() in byname or x.lower() in byname:
                continue
            if gl is not None and base in gl:
                key = ("rt-global", where, base)
                if key not in seen_issue:
                    seen_issue.add(key)
                    R.add("warn", "RT_IS_GLOBAL", where, f"[[{x}]] names a global variable.", "Globals use {{name}}; [[name]] is for runtime variables set by edge args and tool results.")
                continue
            key = ("rt", where, base)
            if key not in seen_issue:
                seen_issue.add(key)
                R.add("error", "RT_UNDEFINED", where, f"[[{x}]] is never set.", "Define it as a conditional-edge args_schema property, a tool result_runtime_variable_name/mapping, or a run input.")
        for x in gls:
            base = re.split(r"[.\[]", x)[0]
            if base in RESERVED_GLOBALS or base in (wcw.get("dynamic_variables") or {}):
                continue
            if base in defined_rt and (gl is None or base not in gl):
                key = ("gl-rt", where, base)
                if key not in seen_issue:
                    seen_issue.add(key)
                    R.add("error", "GLOBAL_IS_RUNTIME", where, f"{{{{{x}}}}} reads a runtime variable with the global syntax.",
                          f"Write [[{x}]]. {{{{ }}}} only sees global variables and run inputs (an unresolved {{x}} gives empty URL segments like /orders//items).")
                continue
            if gl is not None and base not in gl:
                key = ("gl", where, base)
                if key not in seen_issue:
                    seen_issue.add(key)
                    R.add("error", "GLOBAL_UNDECLARED", where, f"{{{{{x}}}}} is not a declared global variable.", "Create the global variable in Interactly (Global Variables) and list it with --globals, or fix the name.")
            elif gl is None:
                key = ("gl-unk", base)
                if key not in seen_issue:
                    seen_issue.add(key)
                    R.add("info", "GLOBAL_UNCHECKED", where, f"{{{{{base}}}}} used; pass --globals to verify it exists in the workspace.", "Make sure the variable exists in Interactly > Global Variables.")

    for n in nodes:
        for p, s in walk_strings(n, f"node {n.get('name')!r}"):
            check_text(f"node {n.get('name')!r}", s)
    for e in edges:
        for p, s in walk_strings(e.get("condition") or {}, ""):
            check_text(f"edge {e.get('name')!r}", s)

    # secrets and LLM-called tools using secret globals; agent sees results
    for n in nodes:
        w = f"node {n.get('name')!r}"
        for p, s in walk_strings(n):
            if re.search(r"(bearer|authorization|api[-_]?key|x-api-key|token|secret|password)", p, re.I) or re.match(r"^\s*Bearer\s", s):
                m = re.match(r"^\s*(?:Bearer\s+)?([A-Za-z0-9_\-\.=]{24,})\s*$", s)
                if m and "{{" not in s and "[[" not in s and not re.search(r"(description|prompt|name)$", p):
                    R.add("error", "SECRET_LITERAL", w, f"{p} looks like a real key or token written into the file.", "Never put keys in JSON. Use a global variable marked Secret and write {{variable_name}}.")
        for tj, tc in enumerate((n.get("tools_config") or {}).get("tools") or []):
            for p, s in walk_strings(tc):
                for g in RE_GL.findall(s):
                    if SECRET_NAME.search(g):
                        R.add("warn", "SECRET_IN_LLM_TOOL", w, f"Tool the LLM calls itself uses {{{{{g.strip()}}}}}, which looks secret.",
                              "Secret variables are masked as ******** for tools an LLM node calls itself (HTTP 401). Make it a tool_node and let the agent trigger it through an edge.")
                        break
    # agent sees tool results
    for lid, n in byid.items():
        if n.get("type") not in LLM_NODES:
            continue
        prompt = (n.get("main_response_config") or {}).get("prompt") or ""
        neigh = [byid[e["source_node_logical_id"]] for e in in_edges.get(lid, []) if byid.get(e["source_node_logical_id"], {}).get("type") == "tool_node"]
        for tn in neigh:
            rv = tn.get("result_runtime_variable_name") or (tn.get("tool_config") or {}).get("result_runtime_variable_name") or "tool_result"
            if f"[[{rv}" not in prompt:
                R.add("warn", "AGENT_BLIND", f"node {n.get('name')!r}", f"The agent is connected to tool node {tn.get('name')!r} but its prompt never shows [[{rv}]].",
                      f'Add a line like "TOOL RESULTS: [[{rv}]]" so the agent can read the result.')
    # shared result names
    seen_vars = {}
    for n in nodes:
        if n.get("type") == "tool_node":
            rv = n.get("result_runtime_variable_name") or "tool_result"
            seen_vars.setdefault(rv, []).append(n.get("name"))
    for rv, who in seen_vars.items():
        if rv == "tool_result" and len(who) > 1:
            R.add("warn", "RESULT_VAR_SHARED", "tool nodes", f"{len(who)} tool nodes all write the default variable tool_result.", "Give each tool node its own result variable name so results do not overwrite each other.")
    if globals_declared is None:
        R.add("info", "GLOBALS_NOT_PROVIDED", vp, "No --globals list given, so global variable names were not verified.", "Run again with --globals name1,name2 (the names in Interactly > Global Variables).")
    return R


def _validate_tool(R, tc, where, llm_called):
    t = tc.get("type")
    if t not in CATALOG["tool_types"]:
        R.add("error", "TOOL_TYPE", where, f"Unknown tool type {t!r}.", f"Use {CATALOG['tool_types']}.")
        return
    nm = tc.get("name") or ""
    if not nm.strip():
        R.add("error", "TOOL_NAME", where, "Tool has no name.", "Inline tools need a name (snake_case).")
    elif not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", nm):
        R.add("warn", "TOOL_NAME_FORMAT", where, f"Tool name {nm!r} has spaces or symbols.", "Use snake_case (letters, digits, underscore); the model sees it as a function name.")
    if not (tc.get("description") or "").strip():
        R.add("error", "TOOL_DESCRIPTION", where, "Tool has no description.", 'Inline tools without a description fail instantly: "Function must have a docstring if description not provided."')
    if t == "external_api":
        if not (tc.get("api_endpoint") or "").strip():
            R.add("error", "API_ENDPOINT", where, "external_api tool has no api_endpoint.", "Set the URL; use {{base_url}} for the host.")
        if tc.get("api_method") not in CATALOG["enums"]["APIMethodType"]:
            R.add("error", "API_METHOD", where, f"api_method {tc.get('api_method')!r} is not supported for tools.", f"Tools allow {CATALOG['enums']['APIMethodType']} (use an http_request node for PATCH).")
        h = tc.get("api_headers") or {}
        if not isinstance(h, dict) or any(not isinstance(v, str) for v in h.values()):
            R.add("error", "API_HEADERS", where, "api_headers must map header names to strings.", 'Example: {"Authorization": "Bearer {{api_key}}"}')
        if tc.get("api_method") == "GET" and tc.get("api_body"):
            R.add("warn", "GET_BODY", where, "A GET request has a body.", "Put values in the URL query instead.")
        if tc.get("api_method") in ("POST", "PUT") and isinstance(h, dict) and not any(k.lower() == "content-type" for k in h) and tc.get("api_body"):
            R.add("info", "CONTENT_TYPE", where, "POST/PUT with a body but no Content-Type header.", 'Add "Content-Type": "application/json".')
    if t == "inline_python" and not (tc.get("code") or "").strip():
        R.add("error", "PY_CODE", where, "inline_python tool has no code.", "Provide a def function with typed arguments and a docstring.")
    if t == "knowledge_base" and not tc.get("target_knowledge_base_ids"):
        R.add("error", "KB_IDS", where, "knowledge_base tool has no target_knowledge_base_ids.", "Add the knowledge base id(s) from Interactly > Knowledge.")
    for m in tc.get("result_variable_mappings") or []:
        tv = (m or {}).get("target_variable_name", "")
        if not re.match(r"^[A-Za-z][A-Za-z0-9_]*$", tv):
            R.add("error", "MAPPING_NAME", where, f"target_variable_name {tv!r} invalid.", "Plain name: letters, digits, underscores; not starting with a digit or underscore.")


# ---------------------------------------------------------------------------------------------------------------- diagram
SHAPES = {"say_static": ('(["', '"])'), "say_llm": ('["', '"]'), "worker_llm": ('["', '"]'), "tool_node": ('{{"', '"}}'), "http_request": ('{{"', '"}}'),
          "end_conversation": ('(("', '"))'), "terminate_workflow": ('(("', '"))'), "wait": ('[/"', '"/]'), "decisions": ('{"', '"}')}


def to_mermaid(b: dict, version: int = 0) -> str:
    v = next((x for x in b["versions"] if x.get("version_number") == version), b["versions"][0])
    cfg = v["workflow_config"]
    nodes, edges = cfg["node_configs"], cfg["edge_configs"]
    short = {n["logical_id"]: f"N{i}" for i, n in enumerate(nodes)}
    lines = ["flowchart TD"]
    esc = lambda s: str(s or "").replace('"', "'").replace("\n", " ")[:46]  # noqa: E731
    for n in nodes:
        o, c = SHAPES.get(n["type"], ('["', '"]'))
        tag = {"say_llm": "AGENT", "worker_llm": "WORKER", "say_static": "SAY", "tool_node": "TOOL"}.get(n["type"], n["type"].upper())
        lines.append(f'    {short[n["logical_id"]]}{o}{esc(n.get("name"))}<br/><i>{tag}</i>{c}')
    for e in edges:
        a, c = short.get(e["source_node_logical_id"]), short.get(e["destination_node_logical_id"])
        if not a or not c:
            continue
        if e["type"] == "conditional":
            lines.append(f'    {a} -->|"{esc(e.get("name") or e.get("description"))}"| {c}')
        elif e["type"] == "companion" or (e.get("companion_thread_config") or {}).get("is_companion_thread"):
            lines.append(f"    {a} -.parallel.-> {c}")
        else:
            lines.append(f"    {a} --> {c}")
    starts = [short[n["logical_id"]] for n in nodes if n.get("is_start")]
    for s in starts:
        lines.append(f"    START(( )) --> {s}")
    lines += ["    classDef agent fill:#e6f4ea,stroke:#1e8e3e;", "    classDef tool fill:#e8f0fe,stroke:#1a73e8;", "    classDef say fill:#fef7e0,stroke:#f9ab00;"]
    for n in nodes:
        cls = {"say_llm": "agent", "worker_llm": "agent", "tool_node": "tool", "http_request": "tool", "say_static": "say"}.get(n["type"])
        if cls:
            lines.append(f"    class {short[n['logical_id']]} {cls};")
    return "```mermaid\n" + "\n".join(lines) + "\n```\n"


# ---------------------------------------------------------------------------------------------------------------- summary / explain
def summarize(b: dict) -> str:
    out = []
    for v in b["versions"]:
        cfg = v["workflow_config"]
        wf = cfg["workflow_config"]
        out.append(f"# {wf.get('name')} (version {v.get('version_number')}: {v.get('version_name')})")
        out.append(wf.get("description") or "")
        llm = wf.get("llms_config") or {}
        out.append(f"Workflow LLM: {llm.get('provider')} / {llm.get('model')}")
        nodes, edges = cfg["node_configs"], cfg["edge_configs"]
        names = {n["logical_id"]: n.get("name") for n in nodes}
        out.append(f"\n{len(nodes)} nodes, {len(edges)} edges\n## Nodes")
        for n in nodes:
            extra = ""
            if n["type"] in LLM_NODES:
                l = n.get("llms_config") or {}
                extra = f" [{l.get('provider')}/{l.get('model')}] prompt={len((n.get('main_response_config') or {}).get('prompt') or '')} chars"
            if n["type"] == "tool_node":
                tc = n.get("tool_config") or {}
                extra = f" [{tc.get('api_method')} {tc.get('api_endpoint')}] -> [[{n.get('result_runtime_variable_name')}]]"
            out.append(f"- {'(START) ' if n.get('is_start') else ''}{n.get('name')} <{n['type']}>{extra}")
        out.append("## Edges")
        for e in edges:
            lab = e.get("name") or (e.get("condition") or {}).get("condition_freeform") or ""
            args = list((((e.get("condition") or {}).get("args_schema") or {}).get("properties") or {}))
            out.append(f"- {names.get(e['source_node_logical_id'])} --{e['type']}--> {names.get(e['destination_node_logical_id'])}" + (f" : {lab}" if lab else "") + (f" args={args}" if args else ""))
    return "\n".join(out)


def explain(text: str) -> str:
    hits = []
    for k in ERROR_KB:
        if any(re.search(p, text, re.I) for p in k["patterns"]):
            hits.append(k)
    if not hits:
        return "No known pattern matched. Ask the user for: (1) the exact error text, (2) Execution History > run > Logs > Tools event JSON, (3) the exported JSON of the workflow, then run `iwf.py validate` on it."
    return "\n\n".join(f"[{k['id']}] {k['symptom']}\n  Cause: {k['cause']}\n  Fix:   {k['fix']}\n  Look:  {k.get('where', '')}" for k in hits)


# ---------------------------------------------------------------------------------------------------------------- CLI
def print_report(R: Report, as_json=False) -> None:
    if as_json:
        print(json.dumps({"errors": R.count("error"), "warnings": R.count("warn"), "info": R.count("info"), "issues": R.items}, indent=1))
        return
    order = {"error": 0, "warn": 1, "info": 2}
    for i in sorted(R.items, key=lambda x: order[x["level"]]):
        mark = {"error": "ERROR", "warn": "WARN ", "info": "info "}[i["level"]]
        print(f"{mark} [{i['code']}] {i['where']}: {i['message']}")
        if i["fix"]:
            print(f"       fix: {i['fix']}")
    print(f"\n{R.count('error')} error(s), {R.count('warn')} warning(s), {R.count('info')} note(s)")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("spec")
    b.add_argument("-o", "--out", required=True)
    b.add_argument("--mermaid")
    b.add_argument("--globals")
    v = sub.add_parser("validate")
    v.add_argument("bundle")
    v.add_argument("--globals")
    v.add_argument("--channel", choices=["voice", "chat"])
    v.add_argument("--json", action="store_true")
    d = sub.add_parser("diagram")
    d.add_argument("bundle")
    d.add_argument("-o", "--out")
    s = sub.add_parser("summarize")
    s.add_argument("bundle")
    x = sub.add_parser("explain")
    x.add_argument("text", nargs="?")
    x.add_argument("--file")
    a = ap.parse_args(argv)

    if a.cmd == "build":
        spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
        bundle = build_bundle(spec)
        Path(a.out).write_text(json.dumps(bundle, indent=1), encoding="utf-8")
        g = set(spec.get("global_variables", [])) | (set(a.globals.split(",")) if a.globals else set())
        R = validate_bundle(bundle, g if (g or "global_variables" in spec) else None, spec.get("channel"))
        print(f"wrote {a.out}: {len(bundle['versions'][0]['workflow_config']['node_configs'])} nodes, {len(bundle['versions'][0]['workflow_config']['edge_configs'])} edges")
        if a.mermaid:
            Path(a.mermaid).write_text(to_mermaid(bundle), encoding="utf-8")
            print(f"wrote {a.mermaid}")
        print_report(R)
        return 1 if R.count("error") else 0
    if a.cmd == "validate":
        bundle = json.loads(Path(a.bundle).read_text(encoding="utf-8"))
        R = validate_bundle(bundle, set(a.globals.split(",")) if a.globals else None, a.channel)
        print_report(R, a.json)
        return 1 if R.count("error") else 0
    if a.cmd == "diagram":
        md = to_mermaid(json.loads(Path(a.bundle).read_text(encoding="utf-8")))
        if a.out:
            Path(a.out).write_text(md, encoding="utf-8")
        print(md)
        return 0
    if a.cmd == "summarize":
        print(summarize(json.loads(Path(a.bundle).read_text(encoding="utf-8"))))
        return 0
    if a.cmd == "explain":
        text = Path(a.file).read_text(encoding="utf-8") if a.file else (a.text or sys.stdin.read())
        print(explain(text))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
