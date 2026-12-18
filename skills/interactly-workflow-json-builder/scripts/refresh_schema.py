#!/usr/bin/env python3
"""Rebuild assets/schema_catalog.json from Interactly's published OpenAPI spec.

    python scripts/refresh_schema.py                      # downloads https://api-prod.interactly.ai/api-docs/workflows/api.json
    python scripts/refresh_schema.py --spec api.json      # use a local copy

The validator and builder read the catalog, so rerun this whenever Interactly adds node types, models or fields.
Only the standard library is used. The spec is public and needs no key.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from datetime import date
from pathlib import Path

URL = "https://api-prod.interactly.ai/api-docs/workflows/api.json"
OUT = Path(__file__).resolve().parents[1] / "assets" / "schema_catalog.json"
BASE_FIELDS = {"logical_id", "name", "description", "workflow_id", "version_number", "disabled", "miscellaneous", "primary_category",
               "secondary_category", "is_start", "is_guardrail_node", "global_node_config", "self_loop_config", "on_failure"}


def type_of(p: dict) -> str:
    if "$ref" in p:
        return p["$ref"].split("/")[-1]
    if "const" in p:
        return f"const:{p['const']}"
    if "enum" in p:
        return "enum"
    for k in ("anyOf", "oneOf"):
        if k in p:
            return " | ".join(type_of(x) for x in p[k])
    if p.get("type") == "array":
        return f"array<{type_of(p.get('items', {}))}>"
    return p.get("type", "any")


def fields_of(schema: dict) -> dict:
    req = set(schema.get("required", []))
    out = {}
    for k, p in schema.get("properties", {}).items():
        f = {"type": type_of(p), "required": k in req}
        if "default" in p:
            f["default"] = p["default"]
        if "enum" in p:
            f["enum"] = p["enum"]
        if p.get("description"):
            f["desc"] = " ".join(p["description"].split())[:300]
        for c in ("minimum", "maximum", "minLength", "maxLength"):
            if c in p:
                f[c] = p[c]
        out[k] = f
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec")
    a = ap.parse_args()
    if a.spec:
        spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    else:
        with urllib.request.urlopen(URL, timeout=120) as r:
            spec = json.loads(r.read().decode("utf-8"))
    S = spec["components"]["schemas"]

    def enum(name):
        return S.get(name, {}).get("enum", [])

    cat = {"source": URL, "api_version": spec.get("info", {}).get("version"), "generated": str(date.today()),
           "node_types": enum("NodeType"), "edge_types": enum("EdgeType"), "tool_types": enum("ToolType"),
           "llm_providers": enum("LLMProvider"), "variable_types": enum("VariableType"),
           "enums": {n: enum(n) for n in ("NodeFailurePolicy", "HttpMethodEnum", "APIMethodType", "SelectionMode", "BodyContentTypeEnum",
                                          "ResponseFormatEnum", "Sensitivity", "WorkflowType", "ToolVariableSource", "ToolResultVariableScope",
                                          "GeminiThinkingLevel", "AccessControlLevel", "DecisionQuestionType", "OperationMode")},
           "nodes": {}, "edges": {}, "tools": {}, "llm_configs": {}, "workflow_config": {}, "shared": {}}
    for n in cat["node_types"]:
        key = {"say_llm": "SayLLMNodeConfig", "worker_llm": "WorkerLLMNodeConfig", "say_static": "SayStaticMessageNodeConfig", "super_node": "SuperNodeConfig",
               "tool_node": "ToolNodeConfig", "workflow_run_fetch": "WorkflowRunFetchNodeConfig", "workflow_run_evaluator": "WorkflowRunEvalLLMNodeConfig",
               "start_conversation": "StartConversationNodeConfig", "end_conversation": "EndConversationNodeConfig", "send_sms": "SendSMSNodeConfig",
               "google_docs": "GoogleDocsNodeConfig", "http_request": "HttpRequestNodeConfig", "athena_patients_search": "AthenaPatientsSearchNodeConfig",
               "athena_patients_update": "AthenaPatientsUpdateNodeConfig", "athena_patients_create": "AthenaPatientsCreateNodeConfig",
               "athena_appointments_create": "AthenaAppointmentsCreateNodeConfig", "deduplicate": "DeduplicateNodeConfig",
               "field_extractor": "FieldExtractorNodeConfig", "no_op": "NoOpNodeConfig", "pause_workflow": "PauseWorkflowNodeConfig", "wait": "WaitNodeConfig",
               "wait_for_signal": "WaitForSignalNodeConfig", "terminate_workflow": "TerminateWorkflowNodeConfig", "aws_ecs_run_task": "RunEcsTaskNodeConfig",
               "aws_ecs_start_task": "StartEcsTaskNodeConfig", "aws_ecs_get_task_status": "GetEcsTaskStatusNodeConfig", "aws_ecs_stop_task": "StopEcsTaskNodeConfig",
               "aws_ecs_wait_for_tasks": "WaitForEcsTasksNodeConfig", "aws_ecs_get_task_logs": "GetEcsTaskLogsNodeConfig",
               "conversation_fetch": "ConversationFetchNodeConfig", "analysis_llm": "AnalysisLLMNodeConfig", "store_analysis": "StoreAnalysisNodeConfig",
               "decisions": "DecisionsNodeConfig"}.get(n)
        sch = S.get(f"{key}-Input") or S.get(key)
        if sch:
            f = fields_of(sch)
            cat["nodes"][n] = {"schema": key, "description": " ".join((sch.get("description") or "").split())[:500],
                               "type_fields": {k: v for k, v in f.items() if k not in BASE_FIELDS}, "all_fields": sorted(f)}
    for e, key in (("direct", "DirectEdgeConfig"), ("conditional", "ConditionalEdgeConfig"), ("companion", "CompanionEdgeConfig")):
        cat["edges"][e] = {"schema": key, "fields": fields_of(S[f"{key}-Input"])}
    for t, key in (("external_api", "ExternalAPIToolConfig-Input"), ("inline_python", "InlinePythonToolConfig"), ("inbuilt_function", "InbuiltFunctionToolConfig"),
                   ("knowledge_base", "KnowledgeBaseToolConfig"), ("codebase_function", "CodebaseFunctionToolConfig")):
        cat["tools"][t] = {"schema": key, "fields": fields_of(S[key])}
    models = {}
    for t, key, mkey in (("openai_llm", "OpenAILLMConfig-Input", "OPENAIModel"), ("azure_openai_llm", "AzureOpenAILLMConfig-Input", "AZUREOPENAIModel"),
                         ("google_llm", "GoogleLLMConfig-Input", "GOOGLEModel"), ("anthropic_llm", "AnthropicLLMConfig-Input", "ANTHROPICModel"),
                         ("bedrock_llm", "BedrockLLMConfig-Input", "BEDROCKModel"), ("xai_llm", "XAILLMConfig-Input", "XAIModel"),
                         ("gemma_llm", "GemmaLLMConfig-Input", "GemmaModel"), ("glm_llm", "GLMLLMConfig-Input", "GLMModel"),
                         ("deepseek_llm", "DeepSeekLLMConfig-Input", "DeepSeekModel"), ("custom_llm", "CustomLLMConfig-Input", None),
                         ("global_default_llm", "WorkflowDefaultLLMConfig-Input", None), ("no_llm", "NoLLMConfig-Input", None)):
        cat["llm_configs"][t] = {"schema": key, "fields": fields_of(S[key]), "models": enum(mkey) if mkey else None}
    prov = {"openai_llm": "openai", "azure_openai_llm": "azure_openai", "google_llm": "google", "anthropic_llm": "anthropic", "bedrock_llm": "bedrock",
            "xai_llm": "xai", "gemma_llm": "gemma", "glm_llm": "glm", "deepseek_llm": "deepseek", "custom_llm": "custom", "global_default_llm": "default_provider", "no_llm": None}
    for t, p in prov.items():
        cat["llm_configs"][t]["provider"] = p
    cat["workflow_config"] = fields_of(S["WorkflowConfig-Input"])
    for n in ("ConditionConfig", "StaticMessagesConfig", "SelfLoopConfig", "GlobalNodeConfig", "ToolResultVariableMapping", "ToolVariableArgument",
              "CompanionThreadConfig", "EvaluateWhileWaitingConfig", "WaitMessagesConfig", "GuardrailStrikesConfig", "DecisionQuestion", "MCPServerConfig",
              "WorkflowInputSpec", "WorkflowOutputSpec", "NodeRealtimeOverrides"):
        if n in S:
            cat["shared"][n] = fields_of(S[n])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(cat, indent=1), encoding="utf-8")
    print(f"wrote {OUT} | api {cat['api_version']} | {len(cat['node_types'])} node types | {sum(len(v['models'] or []) for v in cat['llm_configs'].values())} models")
    return 0


if __name__ == "__main__":
    sys.exit(main())
