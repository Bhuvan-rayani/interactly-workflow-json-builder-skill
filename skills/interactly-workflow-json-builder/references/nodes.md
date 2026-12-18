# Node reference (generated from the OpenAPI spec; rerun scripts/refresh_schema.py then regenerate)

Common fields on every node: `logical_id` (node_<uuid>), `type`, `name`, `description`, `workflow_id`, `version_number`, `disabled`, `miscellaneous`, `primary_category`, `secondary_category`, `is_start`, `is_guardrail_node`, `global_node_config` (is_global, condition, reverse_conditional_edge), `self_loop_config` (enabled, max_retries, expiry_time, time_between_retries 0-300), `on_failure` (`route`|`abort_workflow`).

When to use: **say_llm** talks to the caller and waits (self_loop true). **worker_llm** reasons in the background / structured output (self_loop false). **say_static** fixed or random lines, no tools. **tool_node** runs one tool (external_api, inline_python, inbuilt_function, knowledge_base, codebase_function) and stores the result in a runtime variable. **http_request** raw HTTP incl. PATCH. **wait / wait_for_signal / pause_workflow / terminate_workflow / no_op** flow control. **field_extractor / deduplicate** shape JSON. **decisions / analysis_llm / store_analysis / conversation_fetch / workflow_run_*** post-call analysis. **aws_ecs_*, athena_*, google_docs, send_sms, start/end_conversation, super_node** integrations.


## say_llm



| field | type | default | notes |
|---|---|---|---|
| `main_response_config` | PromptConfig / null |  | Main response configuration. Contains either a LLM system prompt or exact static messages |
| `attachable_llm_config_id` | string / null |  | ID of the named LLM Configuration to use. If provided, overrides inline configuration. |
| `llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / LLMGroupWithBackchannelConfig-Input / null | {"logical_id": "llm_dd9e8e05-e863-4854-a61d-67e1e9d514ff", "provider": "default_provider", "streaming": false, "max_retries": 3, "max_parse_retries": 3, "model_kwargs": {}, "do_not_split_sentences": false, "type": "global_default_llm"} | LLM or a group of LLMs to be used in this node |
| `tools_config` | ToolsConfig-Input / null |  | List of tools available for this node |
| `ignore_global_tools` | boolean | false | If true, none of the workflow's global tools are offered to this node. The node's own tools are unaffected. |
| `excluded_global_tools` | array<string> | [] | Global tools that are not offered to this node, each named by its key: the tool's tool_id, else its function_id, else its logical_id. A key that matches no glob |
| `self_loop` | boolean | true | Whether this node will execute again if not transitioned to another node |
| `wait_for_user_message` | boolean | true | Whether the node should wait for a user message before processing |
| `max_consecutive_tool_calls` | integer | 1 | Maximum number of consecutive tool calls allowed in a single node execution |
| `default_error_message` | string / null | "I am sorry, there seems to be an issue. Could you please repeat?" | Default error message to be returned if the LLM invocation fails |
| `use_mcp_tools` | boolean | false | Whether this node should use tools discovered from workflow-level MCP server connections |
| `ignore_default_prompt_prefix` | boolean | false | If true, the workflow's default_prompt_prefix will not be prepended to this node's prompt. |
| `ignore_default_prompt_suffix` | boolean | false | If true, the workflow's default_prompt_suffix will not be appended to this node's prompt. |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content this node's LLM returns in the same response as one or more tool calls is ignored: not emitted via AssistantResponseEvent, not ad |
| `realtime_overrides` | NodeRealtimeOverrides / null |  | Realtime voice settings that apply only while this node is active. Ignored unless the workflow has realtime voice enabled. None means inherit everything from th |
| `type` | const:say_llm | "say_llm" | Type of the node. Must be 'say_llm' |
| `structured_output_schema` | object / null |  | Schema for the structured output requested from the say node after it produces a response. Example: { "name": "SearchQuery", "description": "A search query with |
| `backchannel_response_config` | PromptConfig / null |  | Backchannel response configuration. Contains either a LLM system prompt or exact static messages |

## worker_llm



| field | type | default | notes |
|---|---|---|---|
| `main_response_config` | PromptConfig / null |  | Main response configuration. Contains either a LLM system prompt or exact static messages |
| `attachable_llm_config_id` | string / null |  | ID of the named LLM Configuration to use. If provided, overrides inline configuration. |
| `llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / LLMGroupWithBackchannelConfig-Input / null | {"logical_id": "llm_dd9e8e05-e863-4854-a61d-67e1e9d514ff", "provider": "default_provider", "streaming": false, "max_retries": 3, "max_parse_retries": 3, "model_kwargs": {}, "do_not_split_sentences": false, "type": "global_default_llm"} | LLM or a group of LLMs to be used in this node |
| `tools_config` | ToolsConfig-Input / null |  | List of tools available for this node |
| `ignore_global_tools` | boolean | false | If true, none of the workflow's global tools are offered to this node. The node's own tools are unaffected. |
| `excluded_global_tools` | array<string> | [] | Global tools that are not offered to this node, each named by its key: the tool's tool_id, else its function_id, else its logical_id. A key that matches no glob |
| `self_loop` | boolean | false | Whether this node will execute again if not transitioned to another node |
| `wait_for_user_message` | boolean | true | Whether the node should wait for a user message before processing |
| `max_consecutive_tool_calls` | integer | 1 | Maximum number of consecutive tool calls allowed in a single node execution |
| `default_error_message` | string / null | "I am sorry, there seems to be an issue. Could you please repeat?" | Default error message to be returned if the LLM invocation fails |
| `use_mcp_tools` | boolean | false | Whether this node should use tools discovered from workflow-level MCP server connections |
| `ignore_default_prompt_prefix` | boolean | false | If true, the workflow's default_prompt_prefix will not be prepended to this node's prompt. |
| `ignore_default_prompt_suffix` | boolean | false | If true, the workflow's default_prompt_suffix will not be appended to this node's prompt. |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content this node's LLM returns in the same response as one or more tool calls is ignored: not emitted via AssistantResponseEvent, not ad |
| `realtime_overrides` | NodeRealtimeOverrides / null |  | Realtime voice settings that apply only while this node is active. Ignored unless the workflow has realtime voice enabled. None means inherit everything from th |
| `type` | const:worker_llm | "worker_llm" | Type of the node. Must be 'worker_llm' |
| `structured_output_schema` | object / null |  | Schema for the structured output of the worker node. Example: { "name": "SearchQuery", "description": "A search query with justification", "input_schema": { "ti |
| `backchannel_response_config` | PromptConfig / null |  | Backchannel response configuration. Contains either a LLM system prompt or exact static messages |

## super_node



| field | type | default | notes |
|---|---|---|---|
| `type` | const:super_node | "super_node" | Type of the node. Must be 'super_node' |
| `super_workflow_id` | PydanticObjectId / null |  | The ID of the workflow encapsulated by this super node |
| `super_workflow_version_number` | integer / null |  | Specific version of the encapsulated workflow. If None, the active version is used at execution time. |
| `field_values` | object |  | Values provided by the calling workflow for each of the super node's declared input fields. Keyed by SuperNodeInputField.name. |
| `override_llm_config` | boolean | false | When true, LLM-based nodes inside this super node use the LLM configuration specified here (attachable_llm_config_id or llms_config) instead of their own author |
| `override_only_workflow_default_nodes` | boolean | false | Scopes the LLM override. When false (the default), every interior LLM node is overridden. When true, only interior LLM nodes that are themselves set to 'Workflo |
| `attachable_llm_config_id` | string / null |  | ID of the named LLM Configuration to apply to the targeted interior LLM nodes. If provided, overrides the inline llms_config. Only relevant when override_llm_co |
| `llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / LLMGroupWithBackchannelConfig-Input / null |  | Inline LLM configuration applied to the targeted interior LLM nodes. Use 'Workflow Default LLM' to fall back to the base workflow's workflow-level config. Only  |
| `reverse_edge_scope` | SuperNodeReverseEdgeScope / null |  | Controls which inlined sub-workflow nodes receive this super node's global_node_config.reverse_conditional_edge during expansion. When None (the default), behav |
| `super_node_interface` | SuperNodeInterface / null |  | Interface definition for this super node. Copied from the super node entity at embedding time. Used by the expander at runtime to resolve field_values mappings. |
| `encapsulated_workflow_config` | WorkflowConfigFullyHydrated-Input / null |  | Snapshot of the fully-hydrated sub-workflow config at the time this super node was embedded. Used by the expander at runtime instead of a DB fetch. Not user-edi |

## say_static



| field | type | default | notes |
|---|---|---|---|
| `type` | const:say_static | "say_static" | Type of the node. Must be 'say_static' |
| `static_messages_config` | StaticMessagesConfig / null |  | Configuration for static messages. Contains a list of pre-configured messages |

## tool_node



| field | type | default | notes |
|---|---|---|---|
| `type` | const:tool_node | "tool_node" | Type of the node. Must be 'tool_node' |
| `tool_config` | InlinePythonToolConfig / InbuiltFunctionToolConfig / ExternalAPIToolConfig-Input / KnowledgeBaseToolConfig / CodebaseFunctionToolConfig / null |  | Configuration for the tool to be executed |
| `tool_arguments` | object / null |  | Arguments to pass to the tool. Can contain dynamic/runtime variables as strings or inside nested structures. |
| `result_runtime_variable_name` | string / null | "tool_result" | Name of the runtime variable to store the result of the tool execution. Leaving this at 'tool_result' means inherit: if the attached tool names its own result v |
| `preserve_argument_types` | boolean | false | When true, a tool_arguments value that is exactly one placeholder (e.g. '[[patient]]' with nothing around it) resolves to the variable's native value — dict, li |
| `realtime_overrides` | NodeRealtimeOverrides / null |  | Realtime voice settings for this node. Ignored unless the call runs on a realtime voice. |

## workflow_run_fetch



| field | type | default | notes |
|---|---|---|---|
| `type` | const:workflow_run_fetch | "workflow_run_fetch" | Type of the node. Must be 'workflow_run_fetch' |
| `workflow_run_id` | string / null | "{{workflow_run_id}}" | ID of the workflow run to fetch |
| `result_runtime_variable_name` | string / null | "workflow_run_object" | Name of the runtime variable to store the result in |

## workflow_run_evaluator

Configuration for nodes that evaluate workflow runs. Evaluator nodes are used to assess, summarize and score outputs from workflow runs.

| field | type | default | notes |
|---|---|---|---|
| `main_response_config` | PromptConfig / null |  | Main response configuration. Contains either a LLM system prompt or exact static messages |
| `attachable_llm_config_id` | string / null |  | ID of the named LLM Configuration to use. If provided, overrides inline configuration. |
| `llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / LLMGroupWithBackchannelConfig-Input / null | {"logical_id": "llm_dd9e8e05-e863-4854-a61d-67e1e9d514ff", "provider": "default_provider", "streaming": false, "max_retries": 3, "max_parse_retries": 3, "model_kwargs": {}, "do_not_split_sentences": false, "type": "global_default_llm"} | LLM or a group of LLMs to be used in this node |
| `tools_config` | ToolsConfig-Input / null |  | List of tools available for this node |
| `ignore_global_tools` | boolean | false | If true, none of the workflow's global tools are offered to this node. The node's own tools are unaffected. |
| `excluded_global_tools` | array<string> | [] | Global tools that are not offered to this node, each named by its key: the tool's tool_id, else its function_id, else its logical_id. A key that matches no glob |
| `self_loop` | boolean | false | Evaluator nodes should not have self-loops, so this option is disabled |
| `wait_for_user_message` | boolean | false | Evaluator nodes should not wait for user messages to proceed, so this option is disabled |
| `max_consecutive_tool_calls` | integer | 1 | Maximum number of consecutive tool calls allowed in a single node execution |
| `default_error_message` | string / null |  | Evaluator nodes should not have default error messages, so this option is disabled |
| `use_mcp_tools` | boolean | false | Whether this node should use tools discovered from workflow-level MCP server connections |
| `ignore_default_prompt_prefix` | boolean | false | If true, the workflow's default_prompt_prefix will not be prepended to this node's prompt. |
| `ignore_default_prompt_suffix` | boolean | false | If true, the workflow's default_prompt_suffix will not be appended to this node's prompt. |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content this node's LLM returns in the same response as one or more tool calls is ignored: not emitted via AssistantResponseEvent, not ad |
| `realtime_overrides` | NodeRealtimeOverrides / null |  | Realtime voice settings that apply only while this node is active. Ignored unless the workflow has realtime voice enabled. None means inherit everything from th |
| `type` | const:workflow_run_evaluator | "workflow_run_evaluator" | Type of the node. Must be 'workflow_run_evaluator' |
| `structured_output_schema` | object / null |  | Schema for the structured evaluation output. If empty or None, no structured output is expected. |
| `backchannel_response_config` | PromptConfig / null |  | Backchannel response configuration. Contains either a LLM system prompt or exact static messages |
| `input_runtime_variable_name` | string / null | "workflow_run_object" | Runtime variable name from which to read the input to be evaluated. It is expected to contain the 'WorkflowRun' object to be evaluated. |
| `output_runtime_variable_name` | string / null |  | Runtime variable name to store the structured evaluation output |
| `is_turn_by_turn_evaluator` | boolean | false | Indicates if this evaluator is intended to evaluate each turn in a multi-turn workflow run |

## start_conversation



| field | type | default | notes |
|---|---|---|---|
| `type` | const:start_conversation | "start_conversation" | Type of the node. Must be 'start_conversation' |
| `is_voice_conversation` | boolean | false | No longer supported: a start conversation node cannot place a phone call. Leave this off, and place the call from a workflow-based assistant instead. |
| `is_outbound_call` | boolean | true | Whether this conversation is an outbound call |
| `bearer_token` | string / null |  | The bearer token used for authenticating with the outbound phone call service |
| `assistant_number` | string / null |  | The phone number assigned to the assistant to make the call from (in E.164 format) |
| `assistant_id` | string / null |  | The ID of the assistant to use for the conversation |
| `user_number` | string / null |  | The phone number of the user to call (in E.164 format) |
| `conversation_id` | string / null |  | The ID of the conversation to poll. If provided, an outbound call will not be initiated, and the system will instead poll for an existing conversation with this |
| `polling_interval_seconds` | integer / null | 2 | If polling for an existing conversation, the interval (in seconds) at which to poll for updates |

## end_conversation



| field | type | default | notes |
|---|---|---|---|
| `type` | const:end_conversation | "end_conversation" | Type of the node. Must be 'end_conversation' |
| `process_transcript_prompt` | PromptConfig / null |  | Prompt configuration for processing the conversation transcript |
| `process_transcript_llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / LLMGroupWithBackchannelConfig-Input / null |  | LLM or a group of LLMs to be used for processing the conversation transcript |

## send_sms



| field | type | default | notes |
|---|---|---|---|
| `type` | const:send_sms | "send_sms" | Type of the node. Must be 'send_sms' |
| `destination_phone_number` | string / null |  | Destination phone number in E.164 format. Example of E.164 format: +1234567890 |
| `message` | string / null |  | SMS message to be sent. Can include dynamic and runtime variable placeholders for dynamic content. |

## google_docs



| field | type | default | notes |
|---|---|---|---|
| `type` | const:google_docs | "google_docs" | Type of the node. Must be 'google_docs' |
| `credentials` | GoogleWorkspaceOAuth2Credentials / GoogleWorkspaceServiceAccountCredentials / GoogleWorkspaceAPIKeyCredentials / null |  | Credentials for Google Workspace. If not provided, the default credentials will be used. |
| `operate_document` | GoogleDocsCreateDocumentConfig / GoogleDocsGetDocumentConfig / GoogleDocsUpdateDocumentConfig / null |  | Configuration for operating on a Google Docs document (create, get, or update). |

## http_request



| field | type | default | notes |
|---|---|---|---|
| `type` | const:http_request | "http_request" | Type of the node. Must be 'http_request' |
| `url` | string / null |  | The URL to send the HTTP request to |
| `method` | HttpMethodEnum / null | "GET" | HTTP method to use (GET, POST, PUT, PATCH, DELETE, etc.) |
| `headers` | object / null |  | Optional HTTP headers as a dictionary |
| `query_parameters` | string / null |  | Query parameters as a dictionary |
| `body_parameters` | string / null |  | Body parameters as a dictionary (for POST, PUT, PATCH) |
| `body_content_type` | BodyContentTypeEnum / null | "application/json" | Content-Type for the request body (e.g., application/json, form-data) |
| `timeout` | integer / null | 30 | Timeout for the HTTP request in seconds |
| `response_format` | ResponseFormatEnum / null | "json" | Expected response format (json, text, binary) |
| `result_runtime_variable_name` | string / null | "http_request_result" | Name of the runtime variable to store the result |
| `realtime_overrides` | NodeRealtimeOverrides / null |  | Realtime voice settings for this node. Ignored unless the call runs on a realtime voice. |

## athena_patients_search



| field | type | default | notes |
|---|---|---|---|
| `source_id` | string / null |  | Source ID of the node |
| `department_id` | integer / null |  | Department ID of the node |
| `api_key` | string / null |  | API key for the node |
| `timezone` | string / null | "America/New_York" | Timezone in IANA format ex: 'America/New_York' |
| `reminders` | boolean / null | false | Whether to send reminders for the node |
| `slotfill_outreach` | boolean / null | false | Whether to enable slot fill outreach for the node |
| `working_hours` | WorkingHours / null |  | Working hours for the node |
| `use_cases` | array<UseCase> |  | Use cases for the node |
| `type` | const:athena_patients_search | "athena_patients_search" | Type of the node. Must be 'athena_patients_search' |
| `phone_number` | string / null |  | Phone number of the patient to create |
| `full_name` | string / null |  | Full name of the patient to retrieve |
| `birthdate` | string / null |  | Birthdate of the patient to retrieve |

## athena_patients_update



| field | type | default | notes |
|---|---|---|---|
| `source_id` | string / null |  | Source ID of the node |
| `department_id` | integer / null |  | Department ID of the node |
| `api_key` | string / null |  | API key for the node |
| `timezone` | string / null | "America/New_York" | Timezone in IANA format ex: 'America/New_York' |
| `reminders` | boolean / null | false | Whether to send reminders for the node |
| `slotfill_outreach` | boolean / null | false | Whether to enable slot fill outreach for the node |
| `working_hours` | WorkingHours / null |  | Working hours for the node |
| `use_cases` | array<UseCase> |  | Use cases for the node |
| `type` | const:athena_patients_update | "athena_patients_update" | Type of the node. Must be 'athena_patients_update' |
| `patient_id` | string / null |  | ID of the patient to update |
| `first_name` | string / null |  | First name of the patient to update |
| `last_name` | string / null |  | Last name of the patient to update |
| `phone_number` | string / null |  | Phone number of the patient to update |
| `birthdate` | string / null |  | Birthdate of the patient to update (YYYY-MM-DD) |
| `gender` | Gender / null | "Male" | Gender of the patient to update |
| `email` | string / null |  | Email of the patient to update |
| `notes` | string / null |  | Notes about the patient to update |
| `notes_action` | enum | "append" | Action to perform on notes field enum: append, replace |
| `mobile_number` | string / null |  | Mobile number of the patient to update |

## athena_patients_create



| field | type | default | notes |
|---|---|---|---|
| `source_id` | string / null |  | Source ID of the node |
| `department_id` | integer / null |  | Department ID of the node |
| `api_key` | string / null |  | API key for the node |
| `timezone` | string / null | "America/New_York" | Timezone in IANA format ex: 'America/New_York' |
| `reminders` | boolean / null | false | Whether to send reminders for the node |
| `slotfill_outreach` | boolean / null | false | Whether to enable slot fill outreach for the node |
| `working_hours` | WorkingHours / null |  | Working hours for the node |
| `use_cases` | array<UseCase> |  | Use cases for the node |
| `type` | const:athena_patients_create | "athena_patients_create" | Type of the node. Must be 'athena_patients_create' |
| `first_name` | string / null |  | First name of the patient to create |
| `last_name` | string / null |  | Last name of the patient to create |
| `phone_number` | string / null |  | Phone number of the patient to create |
| `birthdate` | string / null |  | Birthdate of the patient to retrieve |
| `gender` | Gender / null | "Male" | Gender of the patient to create |
| `email` | string / null |  | Email of the patient to create |
| `notes` | string / null |  | Notes about the patient to create |
| `mobile_number` | string / null |  | Mobile number of the patient to create |

## athena_appointments_create



| field | type | default | notes |
|---|---|---|---|
| `source_id` | string / null |  | Source ID of the node |
| `department_id` | integer / null |  | Department ID of the node |
| `api_key` | string / null |  | API key for the node |
| `timezone` | string / null | "America/New_York" | Timezone in IANA format ex: 'America/New_York' |
| `reminders` | boolean / null | false | Whether to send reminders for the node |
| `slotfill_outreach` | boolean / null | false | Whether to enable slot fill outreach for the node |
| `working_hours` | WorkingHours / null |  | Working hours for the node |
| `use_cases` | array<UseCase> |  | Use cases for the node |
| `type` | const:athena_appointments_create | "athena_appointments_create" | Type of the node. Must be 'athena_appointments_create' |
| `title` | string / null |  | Title of the appointment |
| `patient_id` | string / null |  | ID of the patient to create the appointment for |
| `practitioner_id` | string / null |  | ID of the practitioner for the appointment |
| `start_time` | string / null |  | Start time of the appointment |
| `duration_in_minutes` | integer / null | 15 | Duration of the appointment in minutes |

## deduplicate



| field | type | default | notes |
|---|---|---|---|
| `type` | const:deduplicate | "deduplicate" | Type of the node. Must be 'deduplicate' |
| `input_runtime_variable_name` | string / null |  | Name of the runtime variable that holds the list of objects to deduplicate |
| `dedup_key` | string / null |  | Dot-notation key path used to identify duplicates (e.g. 'id', 'user.email'). The first object with a given key value is kept; subsequent ones are removed. Objec |
| `dedup_key_runtime_variable_name` | string / null |  | Name of the runtime variable holding the dot-notation key path. When set, this takes priority over the static dedup_key. |
| `output_runtime_variable_name` | string / null | "deduplicate_result" | Name of the runtime variable where the deduplicated list will be stored |

## field_extractor



| field | type | default | notes |
|---|---|---|---|
| `type` | const:field_extractor | "field_extractor" | Type of the node. Must be 'field_extractor' |
| `input_runtime_variable_name` | string / null |  | Name of the runtime variable that holds the input JSON to be filtered |
| `keys_to_retain` | array<string> |  | Static list of key paths to retain in the output. Supports dot notation for nested keys (e.g. 'address.city'), bracket notation for arrays (e.g. 'orders[].id' f |
| `keys_to_retain_runtime_variable_name` | string / null |  | Name of the runtime variable holding the list of key paths to retain. When set, this takes priority over the static keys_to_retain list. |
| `output_runtime_variable_name` | string / null | "field_extractor_result" | Name of the runtime variable where the extracted result will be stored |

## no_op

A node that runs and succeeds without doing anything else. Use it as a placeholder for an unbuilt step, as a fan-in junction so several branches can converge on a single outgoing edge, or as a deterministic zero-cost stand-in in tests. This is not the same as setting ``disabled=True``. A disabled node is skipped entirely and emits no events at all, so downstream conditional edges have nothing to branch on. A no-op node runs: it emits the usual start/end node events and writes a success flag to t

| field | type | default | notes |
|---|---|---|---|
| `type` | const:no_op | "no_op" | Type of the node. Must be 'no_op' |
| `note` | string / null |  | Free-text note explaining why this placeholder is here (e.g. 'TODO: replace with the eligibility check'). Never read at runtime. |
| `output_runtime_variable_name` | string / null | "no_op_result" | Base name for the runtime variables written by this node. '<name>' is set to None and '<name>_success' is set to the run outcome, so conditional edges can branc |
| `delay_seconds` | number / null | 0 | Testing only. Number of seconds to wait before finishing, used to simulate a slow node. Leave at 0 for a real placeholder. |
| `simulate_failure` | boolean | false | Testing only. When true the node still completes normally but reports success=False, so failure branches can be exercised without a real failing integration. Th |

## pause_workflow

Holds the run until a person resumes it, through the dashboard or the run-control API and optionally with data, or until its timeout passes.

| field | type | default | notes |
|---|---|---|---|
| `type` | const:pause_workflow | "pause_workflow" | Type of the node. Must be 'pause_workflow' |
| `reason` | string / null |  | Why the run waits for a person, shown with the paused run and sent with its webhook event. May use {{dynamic}} and [[runtime]] variables, filled in when the nod |
| `timeout_seconds` | integer / null |  | How long to wait for a person, in seconds, up to 30 days. When it passes, the node finishes as timed out, which counts as a failure. Leave empty to wait until s |
| `notify` | boolean | true | Send the workflow_run_paused webhook event when the run pauses here, even while another branch still waits on a timer, a signal or a job. |
| `output_runtime_variable_name` | string / null | "pause_result" | Base name for the variables this node writes: '<name>' (the data the person resumed it with), '<name>_resumed_by', '<name>_note', '<name>_data', '<name>_timed_o |

## wait

Waits for a duration, or until a time, then carries on. A long wait pauses the run durably, so it survives a restart of the service.

| field | type | default | notes |
|---|---|---|---|
| `type` | const:wait | "wait" | Type of the node. Must be 'wait' |
| `duration_seconds` | integer | 60 | How long to wait, in seconds: from 1 second to 30 days. Not used when 'Until' is set. |
| `until` | string / null |  | Wait until this time instead of for a duration: an ISO-8601 timestamp with its timezone offset, such as '2026-12-01T09:00:00-05:00'. May use {{dynamic}} and [[r |
| `output_runtime_variable_name` | string / null | "wait_result" | Base name for the variables this node writes: '<name>' and '<name>_fired_at' (when the wait ended, ISO-8601 in UTC), '<name>_late_by_seconds' (how long after th |

## wait_for_signal

Waits until another system posts a signal to the run under this node's key, or until its timeout passes.

| field | type | default | notes |
|---|---|---|---|
| `type` | const:wait_for_signal | "wait_for_signal" | Type of the node. Must be 'wait_for_signal' |
| `signal_key` | string / null |  | The key the signal is posted under, POST /v1/workflow-runs/<run id>/signals/<key>: 1 to 128 letters, digits, _ . : or -. May use {{dynamic}} and [[runtime]] var |
| `payload_schema` | object / null |  | A JSON Schema the signal's body must satisfy. A post whose body fails it is refused, and the run goes on waiting. At most 16 KiB; 'pattern' and 'patternProperti |
| `timeout_seconds` | integer | 2592000 | How long to wait for the signal, in seconds: from 1 second to 30 days, which is the default. A signal that has not come by then is a failure the workflow can ro |
| `output_runtime_variable_name` | string / null | "signal_result" | Base name for the variables this node writes: '<name>' (the signal's body), '<name>_timed_out', '<name>_success', and '<name>_error' when no signal came or the  |

## terminate_workflow

Ends the whole run at once, with an outcome (completed, failed or cancelled) and a reason. Every thread ends with it, and the run is stored with the status its outcome names.

| field | type | default | notes |
|---|---|---|---|
| `type` | const:terminate_workflow | "terminate_workflow" | Type of the node. Must be 'terminate_workflow' |
| `outcome` | enum | "completed" | How the run ends: the status it is stored with (completed, failed or cancelled) enum: completed, failed, cancelled |
| `reason` | string / null |  | Why the run ends, recorded with it. May use {{dynamic}} and [[runtime]] variables, filled in when the node runs, such as 'Patient declined: [[decline_reason]]'. |

## aws_ecs_run_task

Runs an ECS task and waits for it to stop, then routes on how it ended. The run pauses while the task runs, so the node works in scheduled runs, re-runs, background runs, and editor runs, and API runs with durable sessions switched on; voice calls, evaluations, simulations and the copilot's runs route on an error without launching.

| field | type | default | notes |
|---|---|---|---|
| `connection_id` | string / null |  | The team's AWS connection to act through (an integration of type 'aws'). It says which AWS account, role, clusters and task definitions the node may use. |
| `region` | string / null |  | The AWS region, such as 'us-east-1'. Defaults to the connection's region. May use variables. |
| `cluster` | string / null |  | The ECS cluster's name or ARN, on the connection's cluster allowlist. May use variables. |
| `result_runtime_variable_name` | string / null |  | Base name for the variables this node writes: '<name>' (a summary of the task), '<name>_success', '<name>_error', '<name>_status', '<name>_task_arn' and '<name> |
| `task_definition` | string / null |  | The task definition: a family, family:revision (recommended, for repeatable runs) or its ARN. Its family must be on the connection's allowlist. May use variable |
| `launch_type` | enum / null |  | FARGATE unless set, or unless a capacity provider strategy is given instead. |
| `capacity_provider_strategy` | array<EcsCapacityProviderConfig> |  | Capacity providers to place the task with, instead of a launch type. |
| `network` | EcsNetworkConfig / null |  | Subnets, security groups and public IP. Defaults to the connection's default network. |
| `container_overrides` | array<EcsContainerOverrideConfig> |  | Per container: a command and environment variables to use instead of the task definition's. The connection may restrict which environment variables can be set,  |
| `task_overrides` | EcsTaskOverrideConfig / null |  | Task CPU, memory and ephemeral storage, when they should differ from the task definition. |
| `tags` | object |  | Extra tags for the task. Values may use variables. The 'interactly:' and 'aws:' prefixes are reserved; the run's, team's and job's ids are added when the connec |
| `platform_version` | string / null |  | The Fargate platform version, such as '1.4.0'. AWS's latest when unset. |
| `enable_execute_command` | boolean | false | Allow ECS Exec into the task's containers. |
| `launch_retry` | EcsLaunchRetryConfig |  | How long to keep trying when ECS is busy or out of capacity: at most 10 attempts and 300 s. |
| `primary_container` | string / null |  | The container whose exit code decides success. When unset, every container that reported an exit code must have exited with one of the success codes, so set it  |
| `success_exit_codes` | array<integer> |  | The exit codes that count as success. |
| `max_runtime_seconds` | integer | 43200 | How long the task may run, in seconds, not counting time the run spends paused by a person: at most 24 hours. A task still running then is stopped, and the node |
| `max_walltime_days` | integer | 7 | The task's wall-clock budget, in days, pauses included, counted from its first launch: at most 30. A task still running then is stopped, and the node reports it |
| `retry_on_infra_failure` | integer | 1 | How many times to launch the task again when it never ran properly (an image that couldn't be pulled, capacity taken back, and the like). |
| `retry_on_task_failure` | integer | 0 | How many times to launch the task again when it exited with a failing code. |
| `stop_on_run_end` | boolean | true | Stop the task if the run ends or is cancelled while it runs. Pausing the run never stops it. |
| `type` | const:aws_ecs_run_task | "aws_ecs_run_task" | Type of the node. Must be 'aws_ecs_run_task' |

## aws_ecs_start_task

Starts an ECS task and finishes as soon as ECS accepts it, without waiting for it to stop. Like Run ECS task, it works in scheduled runs, re-runs, background runs, and editor runs, and API runs with durable sessions switched on; voice calls, evaluations, simulations and the copilot's runs route on an error without launching.

| field | type | default | notes |
|---|---|---|---|
| `connection_id` | string / null |  | The team's AWS connection to act through (an integration of type 'aws'). It says which AWS account, role, clusters and task definitions the node may use. |
| `region` | string / null |  | The AWS region, such as 'us-east-1'. Defaults to the connection's region. May use variables. |
| `cluster` | string / null |  | The ECS cluster's name or ARN, on the connection's cluster allowlist. May use variables. |
| `result_runtime_variable_name` | string / null |  | Base name for the variables this node writes: '<name>' (the task: its ARN, id, job id, cluster and ECS status), '<name>_success', '<name>_error' and '<name>_tas |
| `task_definition` | string / null |  | The task definition: a family, family:revision (recommended, for repeatable runs) or its ARN. Its family must be on the connection's allowlist. May use variable |
| `launch_type` | enum / null |  | FARGATE unless set, or unless a capacity provider strategy is given instead. |
| `capacity_provider_strategy` | array<EcsCapacityProviderConfig> |  | Capacity providers to place the task with, instead of a launch type. |
| `network` | EcsNetworkConfig / null |  | Subnets, security groups and public IP. Defaults to the connection's default network. |
| `container_overrides` | array<EcsContainerOverrideConfig> |  | Per container: a command and environment variables to use instead of the task definition's. The connection may restrict which environment variables can be set,  |
| `task_overrides` | EcsTaskOverrideConfig / null |  | Task CPU, memory and ephemeral storage, when they should differ from the task definition. |
| `tags` | object |  | Extra tags for the task. Values may use variables. The 'interactly:' and 'aws:' prefixes are reserved; the run's, team's and job's ids are added when the connec |
| `platform_version` | string / null |  | The Fargate platform version, such as '1.4.0'. AWS's latest when unset. |
| `enable_execute_command` | boolean | false | Allow ECS Exec into the task's containers. |
| `launch_retry` | EcsLaunchRetryConfig |  | How long to keep trying when ECS is busy or out of capacity: at most 10 attempts and 300 s. |
| `type` | const:aws_ecs_start_task | "aws_ecs_start_task" | Type of the node. Must be 'aws_ecs_start_task' |
| `max_runtime_seconds` | integer | 43200 | How long the task may run, in seconds, not counting time the run spends paused by a person: at most 24 hours. A task still running then is stopped, whether or n |
| `max_walltime_days` | integer | 7 | The task's wall-clock budget, in days, pauses included, counted from its launch: at most 30. A task still running then is stopped, whether or not the run is sti |
| `stop_on_run_end` | boolean | true | Stop the task when the run ends or is cancelled. Leave it on when a later node of this run stops the task or waits for it; turn it off to leave the task running |

## aws_ecs_get_task_status

Reads the state of ECS tasks named by ARN, as last observed, without waiting; a task that has stopped is judged by the node's primary container and success exit codes. Works in scheduled runs, re-runs, background runs, and editor runs, and API runs with durable sessions switched on; voice calls, evaluations, simulations and the copilot's runs route on an error.

| field | type | default | notes |
|---|---|---|---|
| `connection_id` | string / null |  | The team's AWS connection to act through (an integration of type 'aws'). It says which AWS account, role, clusters and task definitions the node may use. |
| `region` | string / null |  | Taken from each task's ARN. |
| `cluster` | string / null |  | Taken from each task's ARN. |
| `result_runtime_variable_name` | string / null |  | Base name for the variables this node writes: '<name>' (one entry per task), '<name>_success' (every task was read), '<name>_error', '<name>_all_stopped' and '< |
| `task_arns` | array<string> |  | The tasks, by ARN in the format that names the cluster: arn:aws:ecs:<region>:<account>:task/<cluster>/<task id>. Each entry is an ARN, or a variable holding one |
| `primary_container` | string / null |  | The container whose exit code decides success. When unset, every container that reported an exit code must have exited with one of the success codes, so set it  |
| `success_exit_codes` | array<integer> |  | The exit codes that count as success. |
| `type` | const:aws_ecs_get_task_status | "aws_ecs_get_task_status" | Type of the node. Must be 'aws_ecs_get_task_status' |

## aws_ecs_stop_task

Asks ECS to stop tasks named by ARN, without waiting for them to stop. Works in scheduled runs, re-runs, background runs, and editor runs, and API runs with durable sessions switched on; voice calls, evaluations, simulations and the copilot's runs route on an error.

| field | type | default | notes |
|---|---|---|---|
| `connection_id` | string / null |  | The team's AWS connection to act through (an integration of type 'aws'). It says which AWS account, role, clusters and task definitions the node may use. |
| `region` | string / null |  | Taken from each task's ARN. |
| `cluster` | string / null |  | Taken from each task's ARN. |
| `result_runtime_variable_name` | string / null |  | Base name for the variables this node writes: '<name>' (one entry per task), '<name>_success' (every task was asked to stop or had already stopped) and '<name>_ |
| `task_arns` | array<string> |  | The tasks, by ARN in the format that names the cluster: arn:aws:ecs:<region>:<account>:task/<cluster>/<task id>. Each entry is an ARN, or a variable holding one |
| `type` | const:aws_ecs_stop_task | "aws_ecs_stop_task" | Type of the node. Must be 'aws_ecs_stop_task' |
| `reason` | string / null |  | Why the tasks are stopped, which ECS records as each one's stopped reason. May use variables. Defaults to 'Stopped by workflow node <name>'. |

## aws_ecs_wait_for_tasks

Waits until ECS tasks named by ARN have stopped (all of them, or the first), then routes on how they went. The run pauses while it waits, so the node works in scheduled runs, re-runs, background runs, and editor runs, and API runs with durable sessions switched on; voice calls, evaluations, simulations and the copilot's runs route on an error.

| field | type | default | notes |
|---|---|---|---|
| `connection_id` | string / null |  | The team's AWS connection to act through (an integration of type 'aws'). It says which AWS account, role, clusters and task definitions the node may use. |
| `region` | string / null |  | Taken from each task's ARN. |
| `cluster` | string / null |  | Taken from each task's ARN. |
| `result_runtime_variable_name` | string / null |  | Base name for the variables this node writes: '<name>' (one entry per task), '<name>_success' (every task succeeded, or with 'any' one did), '<name>_error', '<n |
| `task_arns` | array<string> |  | The tasks, by ARN in the format that names the cluster: arn:aws:ecs:<region>:<account>:task/<cluster>/<task id>. Each entry is an ARN, or a variable holding one |
| `primary_container` | string / null |  | The container whose exit code decides success. When unset, every container that reported an exit code must have exited with one of the success codes, so set it  |
| `success_exit_codes` | array<integer> |  | The exit codes that count as success. |
| `type` | const:aws_ecs_wait_for_tasks | "aws_ecs_wait_for_tasks" | Type of the node. Must be 'aws_ecs_wait_for_tasks' |
| `mode` | enum | "all" | Wait until every task has stopped (all), or until the first one has (any). enum: all, any |
| `on_any_satisfied` | enum | "leave_running" | With 'any': whether to stop the tasks still running once one has stopped. Only tasks this run started are stopped; a task it didn't start is stopped only by a S enum: leave_running, stop_others |
| `wait_timeout_seconds` | integer | 604800 | How long to wait, in seconds: 604800 (7 days) unless set, and at most 2592000 (30 days). An hour is 3600 and a day 86400. Then the node routes on with the tasks |
| `stop_on_wait_timeout` | boolean | false | Stop the tasks still running when the wait times out. Only tasks this run started are stopped; a task it didn't start is stopped only by a Stop ECS task node. |

## aws_ecs_get_task_logs

Reads an ECS task's logs from CloudWatch Logs, where its task definition sends them, into the run. Works in scheduled runs, re-runs, background runs, and editor runs, and API runs with durable sessions switched on; voice calls, evaluations, simulations and the copilot's runs route on an error.

| field | type | default | notes |
|---|---|---|---|
| `connection_id` | string / null |  | The team's AWS connection to act through (an integration of type 'aws'). It says which AWS account, role, clusters and task definitions the node may use. |
| `region` | string / null |  | Taken from each task's ARN. |
| `cluster` | string / null |  | Taken from each task's ARN. |
| `result_runtime_variable_name` | string / null |  | Base name for the variables this node writes: '<name>' (the lines read), '<name>_truncated', '<name>_success' and '<name>_error'. Defaults to the node's name in |
| `type` | const:aws_ecs_get_task_logs | "aws_ecs_get_task_logs" | Type of the node. Must be 'aws_ecs_get_task_logs' |
| `task_arn` | string / null |  | The task, by ARN in the format that names the cluster, or a variable holding one, such as [[start_task_task_arn]]. The lines read are copied into the run, so do |
| `container` | string / null |  | The container whose logs to read. Defaults to the first essential container that logs to CloudWatch. |
| `max_lines` | integer | 100 | How many lines to read: at most 1000. Each line is cut to 1000 characters. |
| `read_from` | enum | "tail" | Read the last lines (tail) or the first (head). enum: tail, head |
| `filter_pattern` | string / null |  | A CloudWatch Logs filter pattern, such as ERROR: only matching lines are read. May use variables. |
| `include_timestamps` | boolean | false | Start each line with when it was logged. |

## conversation_fetch



| field | type | default | notes |
|---|---|---|---|
| `type` | const:conversation_fetch | "conversation_fetch" | Type of the node. Must be 'conversation_fetch' |
| `conversation_id` | string | "{{conversation_id}}" | Call to load in a test run (Test on a call fills it in). Post-call analysis always loads the call being analysed, whatever this says. |
| `include_tool_activity` | boolean | true | Put the call's tool calls and results into [[transcript]] where they happened. |

## analysis_llm



| field | type | default | notes |
|---|---|---|---|
| `type` | const:analysis_llm | "analysis_llm" | Type of the node. Must be 'analysis_llm' |
| `main_response_config` | PromptConfig / null |  | What to analyse and how: the instructions, sent as the system prompt. Put the call itself in Input. |
| `attachable_llm_config_id` | string / null |  | ID of the named LLM Configuration to use. If provided, overrides the inline configuration. |
| `llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / null | {"logical_id": "llm_537a26f1-78aa-44ca-b8fc-0426a18b4b49", "provider": "default_provider", "streaming": false, "max_retries": 3, "max_parse_retries": 3, "model_kwargs": {}, "do_not_split_sentences": false, "type": "global_default_llm"} | One model, or a group of models tried in order. |
| `input_message` | string / null |  | What to analyse, sent as the user message: the call, never instructions. Conversation Fetch provides [[transcript]] (with tool calls when Include Tool Activity  |
| `output_variable` | string | "analysis_result" | Runtime variable the result is written to. Store Analysis maps it to an analysis field. |
| `structured_output_schema` | object / null |  | Leave empty for a text result. For a JSON result give a JSON schema object, e.g. {"type": "object", "properties": {"intent": {"type": "string"}}, "required": [" |
| `include_earlier_steps` | boolean | false | Also send the earlier steps' outputs as chat history. Off (the default), the step sends only its prompt and Input, like each section of the prompt-based analysi |
| `ignore_default_prompt_prefix` | boolean | false | If true, the workflow's default_prompt_prefix will not be prepended to this node's prompt. |
| `ignore_default_prompt_suffix` | boolean | false | If true, the workflow's default_prompt_suffix will not be appended to this node's prompt. |

## store_analysis



| field | type | default | notes |
|---|---|---|---|
| `type` | const:store_analysis | "store_analysis" | Type of the node. Must be 'store_analysis' |
| `summary` | string / null |  | Variable to store, e.g. [[summary_text]]. Leave empty to skip. |
| `success_evaluation` | string / null |  | Variable to store, e.g. [[summary_text]]. Leave empty to skip. |
| `structured_data` | string / null |  | Variable to store, e.g. [[summary_text]]. Leave empty to skip. Must hold a JSON object. |
| `dnd` | string / null |  | Variable to store, e.g. [[summary_text]]. Leave empty to skip. Expects {status, reason, until}, as the DND preset produces. |
| `callback` | string / null |  | Variable to store, e.g. [[summary_text]]. Leave empty to skip. Expects {status, reason, when: [{startAt, endAt}]}, as the Callback preset produces. |
| `outcome` | string / null |  | Variable to store, e.g. [[summary_text]]. Leave empty to skip. |
| `masked_messages` | string / null |  | Variable to store, e.g. [[summary_text]]. Leave empty to skip. Masks PHI in the stored transcript: expects {messages: [{turn_id, text}]}, as the PHI Mask preset |
| `extras` | object / null |  | Any other fields to store: field name -> variable, e.g. {"sentiment": "[[sentiment]]"}. |

## decisions



| field | type | default | notes |
|---|---|---|---|
| `type` | const:decisions | "decisions" | Type of the node. Must be 'decisions' |
| `main_response_config` | PromptConfig / null |  | The rules the questions are answered by, sent as the system prompt. Keep it the same on every run so it is cached; put what changes in Input. |
| `input_message` | string / null |  | What to decide on, sent as the user message: for example the caller's latest words and the state of the request, through [[variables]]. |
| `questions` | array<DecisionQuestion> |  | The questions. Each answer is written to the variable its name gives. Answered on a Decisions API, a yes_no answer also writes <name>_probability, a choice answ |
| `attachable_llm_config_id` | string / null |  | ID of the named LLM Configuration to use. If provided, overrides the inline configuration. |
| `llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / null |  | Any model, or a group of models. A chat model answers the questions as JSON. A decisions model answers on its vendor's Decisions API instead, with probabilities |
| `ignore_default_prompt_prefix` | boolean | false | If true, the workflow's default_prompt_prefix will not be prepended to this node's prompt. |
| `ignore_default_prompt_suffix` | boolean | false | If true, the workflow's default_prompt_suffix will not be appended to this node's prompt. |