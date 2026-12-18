# Edges, tools, LLM configs (generated)

Edge types: `direct` (one per node on the main thread; may carry `companion_thread_config` for a parallel thread), `conditional` (LLM tool call or expression; `condition.args_schema` values become `[[vars]]`), `companion`.


## edge: direct

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the edge |
| `name` | string / null |  | Name of the edge |
| `description` | string / null |  | Description of the edge |
| `workflow_id` | PydanticObjectId / null |  | The DB Object ID of the workflow this entity belongs to |
| `version_number` | integer / null | 0 | Version number of the workflow this entity belongs to. 0 is the initial version (default). |
| `disabled` | boolean | false | If true, this entity will be disabled and will not execute its function. Useful for testing workflows without actually executing this specific entity |
| `miscellaneous` | object |  | Miscellaneous config data that can be used by the entity |
| `source_node_logical_id` | string / null |  | Logical ID of the source node for this edge |
| `destination_node_logical_id` | string / null |  | Logical ID of the target node for this edge |
| `type` | const:direct | "direct" | Type of the edge. Expected to be always 'direct' for this base config |
| `companion_thread_config` | CompanionThreadConfig / null |  | Companion-thread settings (is_companion_thread + thread_id). None means the edge continues the main thread. See CompanionThreadConfig. |

## edge: conditional

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the edge |
| `name` | string / null |  | Name of the edge |
| `description` | string / null |  | Description of the edge |
| `workflow_id` | PydanticObjectId / null |  | The DB Object ID of the workflow this entity belongs to |
| `version_number` | integer / null | 0 | Version number of the workflow this entity belongs to. 0 is the initial version (default). |
| `disabled` | boolean | false | If true, this entity will be disabled and will not execute its function. Useful for testing workflows without actually executing this specific entity |
| `miscellaneous` | object |  | Miscellaneous config data that can be used by the entity |
| `source_node_logical_id` | string / null |  | Logical ID of the source node for this edge |
| `destination_node_logical_id` | string / null |  | Logical ID of the target node for this edge |
| `type` | const:conditional | "conditional" | Type of the edge. Expected to be always 'conditional' for this config |
| `condition` | ConditionConfig / null |  | Condition that determines whether this edge is taken |
| `evaluate_while_waiting_config` | EvaluateWhileWaitingConfig / null |  | Settings for evaluating this edge while its source node waits for user input. None (the default) preserves the classic behavior exactly: the edge is evaluated o |

## edge: companion

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the edge |
| `name` | string / null |  | Name of the edge |
| `description` | string / null |  | Description of the edge |
| `workflow_id` | PydanticObjectId / null |  | The DB Object ID of the workflow this entity belongs to |
| `version_number` | integer / null | 0 | Version number of the workflow this entity belongs to. 0 is the initial version (default). |
| `disabled` | boolean | false | If true, this entity will be disabled and will not execute its function. Useful for testing workflows without actually executing this specific entity |
| `miscellaneous` | object |  | Miscellaneous config data that can be used by the entity |
| `source_node_logical_id` | string / null |  | Logical ID of the source node for this edge |
| `destination_node_logical_id` | string / null |  | Logical ID of the target node for this edge |
| `type` | const:companion | "companion" | Type of the edge. Expected to be always 'companion' for this config |

## tool: external_api

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the tool |
| `tool_id` | string / null |  | Reference to the tool already created in the Workflow System. If not provided, the tool config is assumed to be provided inline here. |
| `name` | string / null |  | Name for the tool |
| `description` | string / null |  | Human friendly description for the tool (not used by AI) |
| `category` | string / null |  | Category for the tool. E.g math, ehr, etc |
| `side_effect` | string / null |  | Side-effect classification used by the test-tool feature to decide whether the tool can be safely executed directly, or must be dry-run / confirmation-gated fir |
| `signature` | string / null |  | Docstring or signature for the tool used by AI. If provided and there is a default signature already, it will override the default signature. |
| `args_schema` | object / null |  | Schema for the arguments that the tool accepts. This should be a JSON schema dictionary. Information provided here will override any default arguments schema. |
| `static_messages_config` | StaticMessagesConfig / null |  | Static messages that an LLM node should emit while this tool is being invoked |
| `wait_messages_config` | WaitMessagesConfig / null |  | When the start line plays and what the caller hears while this tool is still running. |
| `result_runtime_variable_name` | string / null | "tool_result" | Name of the runtime variable to store the result from this tool call |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content the LLM returns in the same response as a call to this tool is ignored: not emitted via AssistantResponseEvent, not added to chat |
| `timeout_seconds` | integer / null |  | Wall-clock ceiling in seconds for one invocation of this tool. Leave empty to use the platform default. Raise it for a tool that is legitimately slow (a large E |
| `variable_arguments` | array<ToolVariableArgument> | [] | Arguments supplied to this tool from the workflow's runtime/dynamic variables, resolved at invocation time and passed as native Python values. Use this instead  |
| `result_variable_mappings` | array<ToolResultVariableMapping> | [] | Assigns parts of this tool's return value to named runtime variables, so a tool that returns a dict can populate several variables at once. |
| `expand_result_into_runtime_variables` | boolean | false | When true and the tool returns a dict, every top-level key is also written as a runtime variable of the same name. A convenience alternative to listing every ma |
| `type` | const:external_api | "external_api" | Type of the tool. Must be 'external_api' |
| `api_endpoint` | string / null |  | The endpoint URL of the external API |
| `api_method` | APIMethodType / null | "GET" | HTTP method to use for the API call (e.g., GET, POST) |
| `api_headers` | object | {} | HTTP headers to include with the API request (e.g., authorization, content-type) |
| `api_body` | object / string / null |  | The request body payload for the API call. Usually applicable for POST/PUT methods. |
| `integration_auth` | IntegrationAuthConfig / null |  | Integration whose OAuth token is injected as the Authorization header on every request. Ignored when api_headers already sets Authorization. |
| `result_as_media` | boolean | false | Return the response body as media, a recording or an image, instead of parsing it. On a tool node the bytes are held for the run and the result variable gets a  |

## tool: inline_python

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the tool |
| `tool_id` | string / null |  | Reference to the tool already created in the Workflow System. If not provided, the tool config is assumed to be provided inline here. |
| `name` | string / null |  | Name for the tool |
| `description` | string / null |  | Human friendly description for the tool (not used by AI) |
| `category` | string / null |  | Category for the tool. E.g math, ehr, etc |
| `side_effect` | string / null |  | Side-effect classification used by the test-tool feature to decide whether the tool can be safely executed directly, or must be dry-run / confirmation-gated fir |
| `signature` | string / null |  | Docstring or signature for the tool used by AI. If provided and there is a default signature already, it will override the default signature. |
| `args_schema` | object / null |  | Schema for the arguments that the tool accepts. This should be a JSON schema dictionary. Information provided here will override any default arguments schema. |
| `static_messages_config` | StaticMessagesConfig / null |  | Static messages that an LLM node should emit while this tool is being invoked |
| `wait_messages_config` | WaitMessagesConfig / null |  | When the start line plays and what the caller hears while this tool is still running. |
| `result_runtime_variable_name` | string / null | "tool_result" | Name of the runtime variable to store the result from this tool call |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content the LLM returns in the same response as a call to this tool is ignored: not emitted via AssistantResponseEvent, not added to chat |
| `timeout_seconds` | integer / null |  | Wall-clock ceiling in seconds for one invocation of this tool. Leave empty to use the platform default. Raise it for a tool that is legitimately slow (a large E |
| `variable_arguments` | array<ToolVariableArgument> | [] | Arguments supplied to this tool from the workflow's runtime/dynamic variables, resolved at invocation time and passed as native Python values. Use this instead  |
| `result_variable_mappings` | array<ToolResultVariableMapping> | [] | Assigns parts of this tool's return value to named runtime variables, so a tool that returns a dict can populate several variables at once. |
| `expand_result_into_runtime_variables` | boolean | false | When true and the tool returns a dict, every top-level key is also written as a runtime variable of the same name. A convenience alternative to listing every ma |
| `type` | const:inline_python | "inline_python" | Type of the tool. Must be 'inline_python' |
| `code` | string / null |  | Python code to be executed by the tool. It should define a function with proper signature and descriptions for its parameters. |
| `allow_code_variable_substitution` | boolean | true | Whether {{dynamic}} and [[runtime]] placeholders inside 'code' are replaced with their values before the code is compiled. Turning this off leaves the source ex |

## tool: inbuilt_function

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the tool |
| `tool_id` | string / null |  | Reference to the tool already created in the Workflow System. If not provided, the tool config is assumed to be provided inline here. |
| `name` | string / null |  | Name for the tool |
| `description` | string / null |  | Human friendly description for the tool (not used by AI) |
| `category` | string / null |  | Category for the tool. E.g math, ehr, etc |
| `side_effect` | string / null |  | Side-effect classification used by the test-tool feature to decide whether the tool can be safely executed directly, or must be dry-run / confirmation-gated fir |
| `signature` | string / null |  | Docstring or signature for the tool used by AI. If provided and there is a default signature already, it will override the default signature. |
| `args_schema` | object / null |  | Schema for the arguments that the tool accepts. This should be a JSON schema dictionary. Information provided here will override any default arguments schema. |
| `static_messages_config` | StaticMessagesConfig / null |  | Static messages that an LLM node should emit while this tool is being invoked |
| `wait_messages_config` | WaitMessagesConfig / null |  | When the start line plays and what the caller hears while this tool is still running. |
| `result_runtime_variable_name` | string / null | "tool_result" | Name of the runtime variable to store the result from this tool call |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content the LLM returns in the same response as a call to this tool is ignored: not emitted via AssistantResponseEvent, not added to chat |
| `timeout_seconds` | integer / null |  | Wall-clock ceiling in seconds for one invocation of this tool. Leave empty to use the platform default. Raise it for a tool that is legitimately slow (a large E |
| `variable_arguments` | array<ToolVariableArgument> | [] | Arguments supplied to this tool from the workflow's runtime/dynamic variables, resolved at invocation time and passed as native Python values. Use this instead  |
| `result_variable_mappings` | array<ToolResultVariableMapping> | [] | Assigns parts of this tool's return value to named runtime variables, so a tool that returns a dict can populate several variables at once. |
| `expand_result_into_runtime_variables` | boolean | false | When true and the tool returns a dict, every top-level key is also written as a runtime variable of the same name. A convenience alternative to listing every ma |
| `type` | const:inbuilt_function | "inbuilt_function" | Type of the tool. Must be 'inbuilt_function' |
| `configurable_key` | string / null |  | Stable key identifying which configurable inbuilt tool this is (e.g. 'call_forward'). None for plain static inbuilt references. |
| `extra_config` | object / null |  | Tool-specific user configuration values. Schema is defined per configurable key. |

## tool: knowledge_base

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the tool |
| `tool_id` | string / null |  | Reference to the tool already created in the Workflow System. If not provided, the tool config is assumed to be provided inline here. |
| `name` | string / null |  | Name for the tool |
| `description` | string / null |  | Human friendly description for the tool (not used by AI) |
| `category` | string / null | "Knowledge Base" | Category for the tool. E.g math, ehr, etc |
| `side_effect` | string / null |  | Side-effect classification used by the test-tool feature to decide whether the tool can be safely executed directly, or must be dry-run / confirmation-gated fir |
| `signature` | string / null | "Searches the knowledge bases given a natural language query and retrieves relevant chunks of information matching the query." | Docstring or signature for the tool used by AI. If provided and there is a default signature already, it will override the default signature. |
| `args_schema` | object / null |  | Schema for the arguments that the tool accepts. This should be a JSON schema dictionary. Information provided here will override any default arguments schema. |
| `static_messages_config` | StaticMessagesConfig / null |  | Static messages that an LLM node should emit while this tool is being invoked |
| `wait_messages_config` | WaitMessagesConfig / null |  | When the start line plays and what the caller hears while this tool is still running. |
| `result_runtime_variable_name` | string / null | "kb_tool_result" | Name of the runtime variable to store the result from this tool call |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content the LLM returns in the same response as a call to this tool is ignored: not emitted via AssistantResponseEvent, not added to chat |
| `timeout_seconds` | integer / null |  | Wall-clock ceiling in seconds for one invocation of this tool. Leave empty to use the platform default. Raise it for a tool that is legitimately slow (a large E |
| `variable_arguments` | array<ToolVariableArgument> | [] | Arguments supplied to this tool from the workflow's runtime/dynamic variables, resolved at invocation time and passed as native Python values. Use this instead  |
| `result_variable_mappings` | array<ToolResultVariableMapping> | [] | Assigns parts of this tool's return value to named runtime variables, so a tool that returns a dict can populate several variables at once. |
| `expand_result_into_runtime_variables` | boolean | false | When true and the tool returns a dict, every top-level key is also written as a runtime variable of the same name. A convenience alternative to listing every ma |
| `type` | const:knowledge_base | "knowledge_base" | Type of the tool. Must be 'knowledge_base' |
| `target_knowledge_base_ids` | array<string> | [] | The IDs of the knowledge bases to query |

## tool: codebase_function

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the tool |
| `tool_id` | string / null |  | Reference to the tool already created in the Workflow System. If not provided, the tool config is assumed to be provided inline here. |
| `name` | string / null |  | Name for the tool |
| `description` | string / null |  | Human friendly description for the tool (not used by AI) |
| `category` | string / null |  | Category for the tool. E.g math, ehr, etc |
| `side_effect` | string / null |  | Side-effect classification used by the test-tool feature to decide whether the tool can be safely executed directly, or must be dry-run / confirmation-gated fir |
| `signature` | string / null |  | Docstring or signature for the tool used by AI. If provided and there is a default signature already, it will override the default signature. |
| `args_schema` | object / null |  | Schema for the arguments that the tool accepts. This should be a JSON schema dictionary. Information provided here will override any default arguments schema. |
| `static_messages_config` | StaticMessagesConfig / null |  | Static messages that an LLM node should emit while this tool is being invoked |
| `wait_messages_config` | WaitMessagesConfig / null |  | When the start line plays and what the caller hears while this tool is still running. |
| `result_runtime_variable_name` | string / null | "tool_result" | Name of the runtime variable to store the result from this tool call |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, any free-text content the LLM returns in the same response as a call to this tool is ignored: not emitted via AssistantResponseEvent, not added to chat |
| `timeout_seconds` | integer / null |  | Wall-clock ceiling in seconds for one invocation of this tool. Leave empty to use the platform default. Raise it for a tool that is legitimately slow (a large E |
| `variable_arguments` | array<ToolVariableArgument> | [] | Arguments supplied to this tool from the workflow's runtime/dynamic variables, resolved at invocation time and passed as native Python values. Use this instead  |
| `result_variable_mappings` | array<ToolResultVariableMapping> | [] | Assigns parts of this tool's return value to named runtime variables, so a tool that returns a dict can populate several variables at once. |
| `expand_result_into_runtime_variables` | boolean | false | When true and the tool returns a dict, every top-level key is also written as a runtime variable of the same name. A convenience alternative to listing every ma |
| `type` | const:codebase_function | "codebase_function" | Type of the tool. Must be 'codebase_function' |
| `function_id` | string / null |  | The registered function to call, named either by its stable id (e.g. 'scheduling.next_available_slot') or by its location ('package.module:function'). The funct |
| `extra_config` | object / null |  | Author-supplied settings for this function, read at call time from the tool extra-config context variable. The accepted shape is declared by the function's regi |

## shared: ConditionConfig

| field | type | default | notes |
|---|---|---|---|
| `condition_freeform` | string / null |  | Condition (expressed in natural language) that determines whether this path is taken |
| `condition_expression` | string / null |  | Condition (expressed in a structured equation with variables) that determines whether this path is taken |
| `args_schema` | object / null |  | JSON Schema describing the arguments that will be passed when condition_freeform is evaluated |
| `static_messages_config` | StaticMessagesConfig / null |  | Static messages that an LLM node should emit while this tool is being invoked |
| `dynamic_messages_config` | DynamicMessagesConfig / null |  | Dynamic message configuration. When set, the LLM will generate a message to say when this edge is taken, guided by the provided prompt. |

## shared: StaticMessagesConfig

| field | type | default | notes |
|---|---|---|---|
| `static_messages` | array<string> | [] | List of pre-configured messages from which one will be emitted |
| `static_messages_selection_mode` | SelectionMode / null | "random" | Selection mode for static messages |
| `word_for_word` | boolean | true | Realtime voice only: say the message word for word. Off, the voice asks it in its own words. |

## shared: SelfLoopConfig

| field | type | default | notes |
|---|---|---|---|
| `enabled` | boolean | false | Re-execute this node until a conditional edge matches, max_retries is reached, or expiry_time elapses (whichever comes first). |
| `max_retries` | integer / null |  | Maximum number of re-executions after the first attempt (total attempts = max_retries + 1). Leave empty for no bound by count. |
| `expiry_time` | integer / null |  | Overall wall-clock budget in seconds for the whole self-loop. An execution still running when this elapses is terminated. Leave empty for no time bound. Note: a |
| `time_between_retries` | integer | 0 | Seconds to wait between the end of one execution and the start of the next. |

## shared: GlobalNodeConfig

| field | type | default | notes |
|---|---|---|---|
| `is_global` | boolean | false | Whether this node is a global node available as a conditional pathway to all nodes in the workflow |
| `condition` | ConditionConfig / null |  | Condition that determines whether this global node is navigated to |
| `global_condition_edge_evaluation_method` | agentic_workflow_framework__configs__nodes__node__GlobalConditionEdgeEvaluationMethod / null | "workflow_default" | Method used to evaluate global condition edges going into this node. |
| `reverse_conditional_edge` | ConditionConfig / null |  | Condition and message configuration for navigating back to the node that preceded this global node. When the condition is satisfied while this global node is ex |

## shared: ToolResultVariableMapping

| field | type | default | notes |
|---|---|---|---|
| `target_variable_name` | string | required | Runtime variable to write. Readable downstream as [[<name>]]. Must be a plain name: letters, digits and underscores, not starting with a digit or an underscore. |
| `result_path` | string / null |  | Path into the returned value, e.g. 'score', 'patient.dob' or 'rows[0].id'. Leave empty to assign the whole return value. |
| `scope` | ToolResultVariableScope | "thread" | Which variable store to write to. 'thread' (the default) writes to the conversation this tool ran in, and is what almost every mapping wants. 'workflow' writes  |
| `default` | any / null |  | Value written when result_path is not present in the return value. |
| `required` | boolean | false | When true, a missing result_path marks the tool call as failed and records the reason in <result_runtime_variable_name>_error, instead of writing the default. |

## shared: ToolVariableArgument

| field | type | default | notes |
|---|---|---|---|
| `argument_name` | string | required | The keyword argument name passed to the tool function. |
| `source` | ToolVariableSource | "auto" | Which variable namespace to read from: 'runtime' for [[vars]], 'dynamic' for {{vars}}, 'auto' to try runtime first and then dynamic, or 'literal' to use literal |
| `variable_path` | string / null |  | Path to the value, e.g. 'patient_record', 'patient_record.dob', 'items[0].id', or a node-qualified key such as 'Collect Insurance.dob'. Required unless source i |
| `literal_value` | any / null |  | Used verbatim when source is 'literal'. Lets a tool argument be pinned to a constant. |
| `default` | any / null |  | Value used when the variable is absent or holds None. Ignored when required is true. |
| `required` | boolean | false | When true, a missing variable fails the tool call with a named error instead of passing the default. Use for arguments the tool genuinely cannot run without. |
| `expose_to_llm` | boolean | false | When false (the default) this argument is stripped from the args_schema the model sees, so the model is never asked for it and cannot supply it. Set true only w |
| `override_provided_value` | boolean | true | When true the bound value replaces anything the caller (the model, or the node's tool_arguments) supplied under the same name. When false the bound value acts a |

## shared: CompanionThreadConfig

| field | type | default | notes |
|---|---|---|---|
| `is_companion_thread` | boolean | false | When a node has multiple outgoing direct edges, edges with this flag set to True spawn companion threads that run alongside the single main thread (the one edge |
| `thread_id` | string / null |  | Author-chosen id for the forked companion thread. Other threads read this companion's runtime variables via [[thread_<thread_id>.<var>]], and the companion read |
| `stop_with_main_thread` | boolean | true | When True, this companion is ended as soon as every main (non-companion) thread has ended, instead of running out its self-loop budget. Set False for work that  |

## shared: EvaluateWhileWaitingConfig

| field | type | default | notes |
|---|---|---|---|
| `enabled` | boolean | false | When True, this edge is also evaluated while its source node is parked waiting for user input, and is taken if the expression becomes True. |
| `trigger_mode` | WaitingEvaluationTriggerMode | "on_node_completion" | What arms an evaluation. 'on_node_completion' (recommended) evaluates only once a node named in trigger_node_logical_ids has completed another execution; 'on_ev |
| `trigger_node_logical_ids` | array<string> |  | Node logical ids whose completion arms one evaluation of this edge. Required when trigger_mode is 'on_node_completion'. Nodes may live in any thread — typically |
| `min_seconds_between_evaluations` | number / null |  | Debounce: an armed evaluation waits until this many seconds after the previous one. REQUIRED (and must be > 0) when trigger_mode is 'on_every_background_tick',  |
| `max_transitions_per_wait` | integer | 3 | Hard bound on how many times this edge may fire during a single uninterrupted wait (reset when a user message is received). Guards against background hop loops  |

## shared: WaitMessagesConfig

| field | type | default | notes |
|---|---|---|---|
| `start_after_ms` | integer | 0 | Say the start line only if the tool is still running after this many milliseconds. 0 says it at once. |
| `delayed_messages` | array<string> | [] | Lines said in order while the tool is still running. The last one repeats until the tool ends or times out. |
| `delayed_every_ms` | integer | 4000 | How long each of those lines waits after the last line the caller heard, the first one included. |
| `delayed_max` | integer / null |  | The most of those lines for one tool call. Empty means no cap; the tool's timeout is the hard stop. |

## shared: GuardrailStrikesConfig

| field | type | default | notes |
|---|---|---|---|
| `max_guardrail_nodes_before_escalation` | integer / null |  | Maximum number of times guardrail nodes may be entered (from a non-guardrail node) before the workflow escalates. None disables the feature. |
| `escalation_node_logical_id` | string / null |  | Logical ID of the node to transition to when the escalation threshold is reached. If None (or it does not resolve to a node), the workflow finishes instead. |
| `escalation_message` | string / null |  | Message sent to the user just before the workflow finishes when the escalation threshold is reached and no escalation node is configured. Supports dynamic/runti |

## shared: DecisionQuestion

| field | type | default | notes |
|---|---|---|---|
| `name` | string | required | The runtime variable the answer is written to. |
| `type` | DecisionQuestionType | "yes_no" | yes_no gives true or false, choice gives one of the choices, score gives one of the levels. |
| `instructions` | string | required | What is being asked, in one or two plain sentences. |
| `choices` | array<DecisionChoice> |  | For a choice question: at least two choices. |
| `threshold` | number | 0.5 | For a yes_no question: the probability at or above which the answer is true. |
| `levels` | array<DecisionLevel> |  | For a score question: two to ten levels, ordered from lowest to highest. |

## shared: MCPServerConfig

| field | type | default | notes |
|---|---|---|---|
| `name` | string / null |  | Display name for this MCP server connection |
| `server_url` | string | required | MCP server URL (e.g. 'https://mcp.example.com/mcp') |
| `api_headers` | object / null |  | HTTP headers to include when connecting to the MCP server (e.g. {'Authorization': 'Bearer ...'}) |

## shared: WorkflowInputSpec

| field | type | default | notes |
|---|---|---|---|
| `name` | string | required | The variable's name; for an input, the dynamic variable the caller sets |
| `label` | string / null |  | What the run page calls it; the name when absent |
| `description` | string / null |  | A sentence for the run page and the run form |
| `type` | VariableType | "text" | What kind of value it holds |
| `sensitivity` | Sensitivity | "normal" | How carefully its value, and the file it names, must be handled |
| `aws_connection_id` | string / null |  | For S3 types: the team's AWS connection used to read the object or folder |
| `ref_kind` | InteractlyRefKind / null |  | For an Interactly reference: what kind of record it points at |
| `preview_as` | PreviewKind / null |  | For S3 objects: how to preview the file when its name doesn't say |
| `url_template` | string / null |  | For an external link: an https URL with {value} where the value goes, in its path, query or fragment, such as https://example.com/records/{value} |
| `link_label` | string / null |  | For an external link: the name of the button that opens it, such as 'Open in Snowflake' |
| `required` | boolean | false | Whether a run refuses to start without it |
| `default` | any / null |  | The value used when the caller sends none |
| `accept` | array<string> / null |  | For S3 objects: the file extensions the input takes, such as '.csv' |
| `use_as_run_title` | boolean | false | Whether this input's value names the run on the run page and in run lists |
| `upload` | WorkflowInputUpload / null |  | For S3 objects: let the run form upload the file, to this folder and up to this size |

## shared: WorkflowOutputSpec

| field | type | default | notes |
|---|---|---|---|
| `name` | string | required | The variable's name; for an input, the dynamic variable the caller sets |
| `label` | string / null |  | What the run page calls it; the name when absent |
| `description` | string / null |  | A sentence for the run page and the run form |
| `type` | VariableType | "text" | What kind of value it holds |
| `sensitivity` | Sensitivity | "normal" | How carefully its value, and the file it names, must be handled |
| `aws_connection_id` | string / null |  | For S3 types: the team's AWS connection used to read the object or folder |
| `ref_kind` | InteractlyRefKind / null |  | For an Interactly reference: what kind of record it points at |
| `preview_as` | PreviewKind / null |  | For S3 objects: how to preview the file when its name doesn't say |
| `url_template` | string / null |  | For an external link: an https URL with {value} where the value goes, in its path, query or fragment, such as https://example.com/records/{value} |
| `link_label` | string / null |  | For an external link: the name of the button that opens it, such as 'Open in Snowflake' |
| `source` | string | required | Where the value is in the run's final runtime variables, as a dot path: a variable name, then keys or list indexes, such as 'geocluster_collect_outputs.outputs. |
| `group` | string / null |  | The heading the output is listed under |
| `display` | OutputDisplay / null |  | How the output is laid out |
| `pinned` | boolean | false | Whether run lists show this output in a column of its own: numbers, booleans and text |

## shared: NodeRealtimeOverrides

| field | type | default | notes |
|---|---|---|---|
| `reasoning_effort` | string / null |  | Reasoning effort while this node is active — one of minimal, low, medium, high, xhigh. Leave empty to inherit the workflow default. Worth raising on a node that |
| `voice` | string / null |  | Voice for this node only. Rarely useful: changing voice mid-conversation is jarring to a caller, who hears it as being handed to a different person. |
| `preamble_mode` | string / null |  | Whether the model may speak a short filler line before a slow answer while this node is active. Leave empty to inherit. |
| `transcription_keywords` | array<string> |  | Terms to bias speech recognition toward while this node is active — added to the workflow-wide list rather than replacing it. Use for the identifiers a node act |
| `turn_detection` | object / null |  | Override end-of-speech detection for this node, e.g. to wait longer while a caller reads out a long number. Leave empty to inherit the session default. |
| `stt_keyterms_variable` | string / null |  | The runtime variable holding words the caller's speech recognizer should listen for while this node is active (a list of strings, or one comma-separated string) |
| `hold_for_caller` | boolean | false | For a node that runs without speaking, such as one that saves a request: when the caller has started speaking, or another route is already waiting, the node wai |
| `hold_for_caller_ms` | integer / null |  | How long a node with Hold For Caller waits for the caller's words, in milliseconds, 5000 at most. Empty: 1200. |

## workflow_config

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the workflow |
| `name` | string / null |  | Name of the workflow |
| `description` | string / null |  | Description of the workflow |
| `category` | string / null | "User Created" | Category of the workflow (e.g. 'User Created', 'System Examples', 'System Internal') |
| `workflow_type` | WorkflowType / null | "standard" | What the workflow is: 'standard' runs calls, chats and automations; 'evaluation' analyses a finished conversation. Set at creation and never changed; listings r |
| `attachable_llm_config_id` | string / null |  | ID of the named LLM Configuration to use. If provided, overrides inline configuration. |
| `llms_config` | AzureOpenAILLMConfig-Input / OpenAILLMConfig-Input / GoogleLLMConfig-Input / AnthropicLLMConfig-Input / BedrockLLMConfig-Input / XAILLMConfig-Input / GemmaLLMConfig-Input / GLMLLMConfig-Input / DeepSeekLLMConfig-Input / CustomLLMConfig-Input / WorkflowDefaultLLMConfig-Input / NoLLMConfig-Input / LLMGroupConfig-Input / LLMGroupWithBackchannelConfig-Input / null | {"logical_id": "llm_d17778e8-a5f0-40b2-9519-91d8cde19ccf", "provider": "default_provider", "streaming": false, "max_retries": 3, "max_parse_retries": 3, "model_kwargs": {}, "do_not_split_sentences": false, "type": "no_llm"} | Workflow level configuration for LLM based nodes used in the workflow. This will be used if no specific LLM configuration is provided for a node |
| `main_response_config` | PromptConfig / null |  | Global main response configuration. Contains either a LLM system prompt or exact static messages. This will be used if no specific prompt config is provided for |
| `backchannel_response_config` | PromptConfig / null |  | Global backchannel response configuration. Contains either a LLM system prompt or exact static messages. This will be used if no specific backchannel prompt con |
| `default_prompt_prefix` | string / null |  | If present, this string will be added as prefix to every node's system prompt |
| `default_prompt_suffix` | string / null |  | If present, this string will be added as suffix to every node's system prompt |
| `ignore_content_received_during_llm_tool_call_specification` | boolean | false | If true, every LLM node in this workflow behaves as if ignore_content_received_during_llm_tool_call_specification is true, and every tool behaves as if ignore_c |
| `tools_config` | ToolsConfig-Input / null |  | Global list of tools available to all LLM based nodes in the workflow |
| `mcp_servers` | array<MCPServerConfig> / null |  | List of MCP server connections. Tools discovered from these servers are available to nodes with use_mcp_tools enabled. |
| `global_condition_evaluation_method` | agentic_workflow_framework__configs__workflow__GlobalConditionEdgeEvaluationMethod / null | "tool_call" | Method used to evaluate global conditions for all nodes in this workflow. |
| `nodes` | array<PydanticObjectId> |  | List of node configurations in the workflow |
| `edges` | array<PydanticObjectId> |  | List of edge configurations in the workflow |
| `evaluation_config` | EvaluationConfig-Input / null |  | Configuration for evaluating the workflow execution. If not provided, no evaluation will be performed |
| `guardrail_strikes_config` | GuardrailStrikesConfig / null |  | Configuration for guardrail-node strike counting and escalation. |
| `interface` | WorkflowInterface / null |  | The inputs a caller provides and the outputs a run produces, with their types and sensitivity. Optional: without it the run page infers both from what the run s |
| `miscellaneous` | object |  | Miscellaneous config data that can be used by the workflow |
| `access_config` | WorkflowAccessConfig-Input / null |  | Access control configuration for the workflow |