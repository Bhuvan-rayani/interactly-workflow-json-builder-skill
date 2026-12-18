# Workflows API reference (generated, spec v1.1.0)

Base: https://api-prod.interactly.ai. Spec: https://api-prod.interactly.ai/api-docs/workflows/api.json. Auth schemes: {"bearer": "http:bearer"}

Use `POST /workflows/v1/workflows/import/bundle` to import what this skill generates; `GET .../export` style endpoints produce bundles. Bundle shape and every schema name below are in `assets/schema_catalog.json` (nodes, edges, tools, LLM configs).


## Workflows

| method | path | what it does | params | body | returns |
|---|---|---|---|---|---|
| POST | `/workflows/v1/workflows/import/bundle` | Import Workflow Bundle Endpoint |  | WorkflowBundleImportRequest | WorkflowsResponse |
| GET | `/workflows/v1/workflows/{workflow_id}/export` | Export Workflow Bundle | workflow_id*, version_numbers*, active_version_number*, include_secrets |  | WorkflowBundleExportResponse-Output |
| GET | `/workflows/v1/workflows/{workflow_id}/lints` | Get Workflow Lints | workflow_id*, version_number |  |  |

## Workflow Versions

| method | path | what it does | params | body | returns |
|---|---|---|---|---|---|
| GET | `/workflows/v1/workflows/versions/active` | List Team Active Versions | filters*, size, page, search, start, end |  | WorkflowVersionsWithFavoriteListResponse |
| GET | `/workflows/v1/workflows/{workflow_id}/versions` | List Workflow Versions | workflow_id* |  | WorkflowVersionsListResponse |
| POST | `/workflows/v1/workflows/{workflow_id}/versions` | Create Workflow Version | workflow_id* | CreateVersionRequest | WorkflowVersionResponse |
| GET | `/workflows/v1/workflows/{workflow_id}/versions/{version1_number}/diff/{version2_number}` | Compare Workflow Versions | workflow_id*, version1_number*, version2_number* |  | VersionDiffResult |
| DELETE | `/workflows/v1/workflows/{workflow_id}/versions/{version_number}` | Delete Workflow Version | workflow_id*, version_number* |  |  |
| PATCH | `/workflows/v1/workflows/{workflow_id}/versions/{version_number}` | Update Workflow Version Name | workflow_id*, version_number* | UpdateVersionNameRequest | WorkflowVersionResponse |
| POST | `/workflows/v1/workflows/{workflow_id}/versions/{version_number}/activate` | Set Active Workflow Version | workflow_id*, version_number* |  | WorkflowsResponse |
| PATCH | `/workflows/v1/workflows/{workflow_id}/versions/{version_number}/config` | Update Workflow Version Config | workflow_id*, version_number* | object | WorkflowVersionResponse |

## Tools

| method | path | what it does | params | body | returns |
|---|---|---|---|---|---|
| POST | `/workflows/v1/tools/execute` | Execute Tool Inline |  | ToolExecuteInlineRequest | ToolExecuteResponse |
| POST | `/workflows/v1/tools/import` | Import Tool |  | ToolBundleImportRequest | ToolsResponse |
| POST | `/workflows/v1/tools/{tool_id}/execute` | Execute Tool | tool_id* | ToolExecuteRequest | ToolExecuteResponse |
| GET | `/workflows/v1/tools/{tool_id}/export` | Export Tool | tool_id* |  | ToolBundleExportResponse |

## LLM Configs

| method | path | what it does | params | body | returns |
|---|---|---|---|---|---|
| GET | `/workflows/v1/llm-configs` | Get Llm Configs | size, page, search, start, end |  | LLMConfigListResponse |
| POST | `/workflows/v1/llm-configs` | Create Llm Config |  | LLMConfigCreateRequest | LLMConfigResponse |
| GET | `/workflows/v1/llm-configs/default` | Get Default Llm Config |  |  | LLMConfigResponse |
| POST | `/workflows/v1/llm-configs/export` | Export Llm Configs |  | LLMConfigExportRequest | LLMConfigBundle |
| POST | `/workflows/v1/llm-configs/import` | Import Llm Configs |  | LLMConfigImportRequest | LLMConfigImportResponse |
| POST | `/workflows/v1/llm-configs/test` | Test Llm Config Inline |  | LLMConfigTestInlineRequest | LLMConfigTestResponse |
| DELETE | `/workflows/v1/llm-configs/{llm_config_id}` | Delete Llm Config | llm_config_id* |  |  |
| GET | `/workflows/v1/llm-configs/{llm_config_id}` | Get Llm Config | llm_config_id* |  | LLMConfigResponse |
| PATCH | `/workflows/v1/llm-configs/{llm_config_id}` | Update Llm Config | llm_config_id* | LLMConfigUpdateRequest | LLMConfigResponse |
| POST | `/workflows/v1/llm-configs/{llm_config_id}/test` | Test Llm Config | llm_config_id* | LLMConfigTestRequest | LLMConfigTestResponse |
| GET | `/workflows/v1/llm-configs/{llm_config_id}/usage` | Get Llm Config Usage | llm_config_id* |  |  |

## Global Variables

| method | path | what it does | params | body | returns |
|---|---|---|---|---|---|
| GET | `/workflows/v1/global-variables` | List Global Variables Endpoint | category, search, page, size |  | GlobalVariablesListResponse |
| POST | `/workflows/v1/global-variables` | Create Global Variable Endpoint |  | CreateGlobalVariableRequest | GlobalVariableResponse |
| POST | `/workflows/v1/global-variables/bulk` | Bulk Create Global Variables Endpoint |  | BulkCreateGlobalVariablesRequest |  |
| GET | `/workflows/v1/global-variables/resolve` | Resolve Global Variables Endpoint |  |  | ResolvedGlobalVariablesResponse |
| DELETE | `/workflows/v1/global-variables/{variable_id}` | Delete Global Variable Endpoint | variable_id* |  |  |
| GET | `/workflows/v1/global-variables/{variable_id}` | Get Global Variable Endpoint | variable_id* |  | GlobalVariableResponse |
| PATCH | `/workflows/v1/global-variables/{variable_id}` | Update Global Variable Endpoint | variable_id* | UpdateGlobalVariableRequest | GlobalVariableResponse |

## Workflow Execution

| method | path | what it does | params | body | returns |
|---|---|---|---|---|---|
| POST | `/workflows/v1/workflows/{workflow_id}/execute` | Execute Workflow | workflow_id*, version | WorkflowExecuteRequest | WorkflowExecuteResponse |