#!/usr/bin/env python3
"""Write references/api-workflows.md (only the endpoints that matter for building/validating workflow JSON) from the public OpenAPI spec.

    python scripts/gen_api_ref.py [--spec api.json]
"""
import argparse
import json
import urllib.request
from pathlib import Path

URL = "https://api-prod.interactly.ai/api-docs/workflows/api.json"
OUT = Path(__file__).resolve().parents[1] / "references" / "api-workflows.md"


def ref(p):
    if not p:
        return ""
    if "$ref" in p:
        return p["$ref"].split("/")[-1]
    if p.get("type") == "array":
        return f"array<{ref(p.get('items', {}))}>"
    for k in ("anyOf", "oneOf"):
        if k in p:
            return " | ".join(ref(x) for x in p[k])
    return p.get("type", "")


KEEP = ("/import", "/export", "/lints", "/execute", "/versions", "/global-variables", "/llm-configs", "/validate")


def relevant(path):
    return any(k in path for k in KEEP)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec")
    a = ap.parse_args()
    s = json.loads(Path(a.spec).read_text(encoding="utf-8")) if a.spec else json.loads(urllib.request.urlopen(URL, timeout=120).read())
    servers = ", ".join(x["url"] for x in s.get("servers", [])) or "https://api-prod.interactly.ai"
    sec = s.get("components", {}).get("securitySchemes", {})
    out = [f"# Workflows API reference (generated, spec v{s['info'].get('version')})\n",
           f"Base: {servers}. Spec: {URL}. Auth schemes: {json.dumps({k: v.get('type') + ':' + str(v.get('name', v.get('scheme', ''))) for k, v in sec.items()})}\n",
           "Use `POST /workflows/v1/workflows/import/bundle` to import what this skill generates; `GET .../export` style endpoints produce bundles. Bundle shape and every schema name below are in `assets/schema_catalog.json` (nodes, edges, tools, LLM configs).\n"]
    groups = {}
    for path, ops in s["paths"].items():
        for m, o in ops.items():
            if m in ("get", "post", "put", "patch", "delete") and relevant(path):
                groups.setdefault((o.get("tags") or ["Other"])[0], []).append((path, m.upper(), o))
    for tag, items in groups.items():
        out.append(f"\n## {tag}\n")
        out.append("| method | path | what it does | params | body | returns |\n|---|---|---|---|---|---|")
        for path, m, o in sorted(items):
            params = ", ".join(f"{x['name']}{'*' if x.get('required') else ''}" for x in o.get("parameters", []))
            body = ""
            rb = (o.get("requestBody") or {}).get("content", {})
            if rb:
                body = ref(next(iter(rb.values())).get("schema"))
            ok = next((v for k, v in o.get("responses", {}).items() if k.startswith("2")), {})
            ret = ref(next(iter((ok.get("content") or {}).values()), {}).get("schema")) if ok.get("content") else ""
            summ = " ".join((o.get("summary") or o.get("description") or "").split())[:140].replace("|", "/")
            out.append(f"| {m} | `{path}` | {summ} | {params} | {body} | {ret} |")
    OUT.write_text("\n".join(out), encoding="utf-8")
    print("wrote", OUT, sum(len(v) for v in groups.values()), "endpoints")


if __name__ == "__main__":
    main()
