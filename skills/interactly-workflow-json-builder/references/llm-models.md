# LLM providers and models (generated)

Keep `provider` and `type` paired. Default in our builds: openai / openai_llm / gpt-6-luna / reasoning_effort low. DeepSeek routes conditional edges unreliably. Model availability depends on the workspace; if a model works in the Builder dropdown but is not listed, ignore the validator warning.


## openai_llm (provider `openai`)

Models: `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna`, `gpt-6-luna`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.4-nano`, `gpt-5.2`, `gpt-5.1`, `gpt-5-nano`, `gpt-5-mini`, `gpt-5`, `gpt-5.4-pro`, `gpt-5.2-pro`, `gpt-4.1-nano`, `gpt-4.1-mini`, `gpt-4.1`, `gpt-4`, `gpt-4o-mini`, `gpt-4o`, `gpt-audio-1.5`, `gpt-audio-mini`, `gpt-3.5-turbo`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "openai" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | OPENAIModel / null | "gpt-5.4-mini" | Name of the OpenAI model to use |
| `type` | const:openai_llm | "openai_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `base_url` | string / null |  | Base URL path for OpenAI API requests, leave blank if not using a proxy or service emulator. |
| `organization` | string / null |  | Organization ID for OpenAI API requests, Automatically inferred from env var `OPENAI_ORG_ID` if not provided. |
| `reasoning_effort` | string / null | "low" | Reasoning effort level for GPT-5-* models. Options are 'minimal', 'low', 'medium', 'high'. |

## azure_openai_llm (provider `azure_openai`)

Models: `gpt-5-chat`, `gpt-5-mini`, `gpt-5-nano`, `gpt-4.1-nano`, `gpt-4.1-mini`, `gpt-4.1`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "azure_openai" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | AZUREOPENAIModel / null | "gpt-5-mini" | Name of the Azure OpenAI model to use |
| `type` | const:azure_openai_llm | "azure_openai_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `endpoint` | string / null |  | Endpoint URL for Azure OpenAI API requests. Automatically inferred from env var `AZURE_OPENAI_ENDPOINT` if not provided. |
| `api_version` | string / null |  | Azure OpenAI API version. Falls back to `OPENAI_API_VERSION` env var if not provided. |
| `reasoning_effort` | string / null | "low" | Reasoning effort level for GPT-5-* models. Options are 'low', 'medium', 'high'. |

## google_llm (provider `google`)

Models: `gemini-flash-latest`, `gemini-flash-lite-latest`, `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.6-flash`, `gemini-3.1-pro-preview`, `gemini-3.5-flash`, `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`, `gemini-3-flash-preview`, `gemini-2.5-pro`, `gemini-2.5-flash`, `gemini-2.5-flash-lite`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "google" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | GOOGLEModel / null | "gemini-3-flash-preview" | Name of the Google model to use |
| `type` | const:google_llm | "google_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `thinking_budget` | integer / null | 0 | Indicates the thinking budget in tokens. By default, it is set to 0. |
| `thinking_level` | GeminiThinkingLevel / null |  | How hard the model should think, for the Gemini 3 models that take a level instead of a thinking budget in number of tokens |
| `backend` | GoogleBackend / null |  | Which endpoint serves this model. Left unset, a team-scoped Gemini key selects the public Gemini API and its absence selects Vertex AI. Set it to pin one regard |

## anthropic_llm (provider `anthropic`)

Models: `claude-opus-5`, `claude-sonnet-5`, `claude-fable-5`, `claude-opus-4-8`, `claude-opus-4-7`, `claude-opus-4-6`, `claude-opus-4-5-20251101`, `claude-sonnet-4-6`, `claude-sonnet-4-5-20250929`, `claude-haiku-4-5`, `claude-haiku-4-5-20251001`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "anthropic" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | ANTHROPICModel / null | "claude-sonnet-4-6" | Name of the Anthropic Claude model to use |
| `type` | const:anthropic_llm | "anthropic_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `thinking_budget` | integer / null | 0 | Token budget for Claude's extended thinking feature. Set to 0 to disable. When enabled, Claude will show its reasoning process before providing a final answer. |
| `backend` | AnthropicBackend | "direct" | Where the Claude model is served from. 'direct' (the default) calls api.anthropic.com with an Anthropic API key. 'vertex' calls Google Vertex AI Model Garden us |
| `vertex_project` | string / null |  | Google Cloud project that serves the model when the backend is 'vertex'. Leave blank to use the platform default (`GCP_VERTEX_PROJECT` env var). |
| `vertex_location` | string / null |  | Vertex region used when the backend is 'vertex'. Leave blank for the platform default (`GCP_VERTEX_LOCATION`, itself defaulting to 'global'). The global endpoin |

## bedrock_llm (provider `bedrock`)

Models: `zai.glm-5`, `zai.glm-4.7`, `zai.glm-4.7-flash`, `moonshotai.kimi-k2.5`, `moonshot.kimi-k2-thinking`, `qwen.qwen3-vl-235b-a22b`, `qwen.qwen3-32b-v1:0`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "bedrock" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | Amazon Bedrock long-term API key (bearer token). If set, it is used for authentication and the access-key fields below are ignored. Leave empty to authenticate  |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | BEDROCKModel / null | "zai.glm-4.7-flash" | Name of the Amazon Bedrock model to use |
| `type` | const:bedrock_llm | "bedrock_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `region` | string / null |  | AWS region the Bedrock model is invoked in. Defaults to us-east-1 if not provided. |
| `aws_access_key_id` | string / null |  | AWS access key ID for Bedrock. Leave empty to use the platform default (`BEDROCK_ACCESS_KEY` env var, then the AWS credential chain). |
| `aws_secret_access_key` | string / null |  | AWS secret access key for Bedrock. Leave empty to use the platform default (`BEDROCK_SECRET_KEY` env var, then the AWS credential chain). |

## xai_llm (provider `xai`)

Models: `grok-4.6`, `grok-4.3`, `grok-4.20-reasoning`, `grok-4.20-non-reasoning`, `grok-4.1-fast-reasoning`, `grok-4.1-fast-non-reasoning`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "xai" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | XAIModel / null | "grok-4.6" | Name of the xAI Grok model to use |
| `type` | const:xai_llm | "xai_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `vertex_project` | string / null |  | Google Cloud project that serves the model. Leave blank to use the platform default (`GCP_VERTEX_PROJECT` env var). |
| `vertex_location` | string / null |  | Vertex region that serves the model. Grok is served only by Vertex's global endpoint, so this should be left blank (or set to 'global'); any other region is rej |

## gemma_llm (provider `gemma`)

Models: `gemma-4-26b-a4b-it-maas`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "gemma" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | GemmaModel / null | "gemma-4-26b-a4b-it-maas" | Name of the Gemma model to use |
| `type` | const:gemma_llm | "gemma_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `enable_thinking` | boolean | false | Whether Gemma should reason step by step before answering. Off by default: thinking is billed as output tokens and adds noticeable latency -- a live comparison  |
| `vertex_project` | string / null |  | Google Cloud project that serves the model. Leave blank to use the platform default (`GCP_VERTEX_PROJECT` env var). |
| `vertex_location` | string / null |  | Vertex region that serves the model. Gemma is served only by Vertex's global endpoint, so this should be left blank (or set to 'global'); any other region is re |

## glm_llm (provider `glm`)

Models: `glm-5.2-maas`, `glm-5-maas`, `glm-4.7-maas`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "glm" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | GLMModel / null | "glm-5.2-maas" | Name of the GLM model to use |
| `type` | const:glm_llm | "glm_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `enable_thinking` | boolean | false | Whether GLM should reason step by step before answering. Off by default, which is a change from the model's own behaviour and deliberate: with thinking on, GLM  |
| `vertex_project` | string / null |  | Google Cloud project that serves the model. Leave blank to use the platform default (`GCP_VERTEX_PROJECT` env var). |
| `vertex_location` | string / null |  | Vertex region that serves the model. GLM is served only by Vertex's global endpoint, so this should be left blank (or set to 'global'); any other region is reje |

## deepseek_llm (provider `deepseek`)

Models: `deepseek-v3.2-maas`

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "deepseek" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | DeepSeekModel / null | "deepseek-v3.2-maas" | Name of the DeepSeek model to use. Note DeepSeek routes conditional edges much less reliably than the other providers here: measured over five runs it called th |
| `type` | const:deepseek_llm | "deepseek_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `enable_thinking` | boolean | false | Whether DeepSeek should reason step by step before answering. Off by default, which is also the model's own default. Thinking costs roughly 13x the output token |
| `vertex_project` | string / null |  | Google Cloud project that serves the model. Leave blank to use the platform default (`GCP_VERTEX_PROJECT` env var). |
| `vertex_location` | string / null |  | Vertex region that serves the model. DeepSeek is served only by Vertex's global endpoint, so this should be left blank (or set to 'global'); any other region is |

## custom_llm (provider `custom`)

Models: free-form / n.a.

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "custom" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `model` | string / null |  | Name of the model served behind the custom LLM gateway (free-form string, e.g. 'gpt-4.1-mini', 'llama-3-70b', 'mistral-large'). |
| `reasoning_effort` | string / null |  | Reasoning effort level for GPT-5-* models. Options are 'minimal', 'low', 'medium', 'high'. |
| `type` | const:custom_llm | "custom_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |
| `base_url` | string / null |  | Base URL of the custom OpenAI-compatible LLM gateway (e.g. 'http://api.interactly.ai/workflows/llm-proxy'). |
| `default_headers` | object / null |  | Optional HTTP headers to include in every request to the gateway (e.g. routing keys, tenant IDs). |
| `rewrite_base_url` | boolean | false | When True, uses an httpx event hook to rewrite every request URL to the exact base_url. Use this for gateways that don't accept the /chat/completions suffix the |
| `verify_ssl` | boolean | true | Whether to verify SSL certificates. Set to False for gateways with self-signed certificates. |
| `response_unwrap_key` | string / null |  | When set, the gateway response JSON is expected to wrap the standard OpenAI response inside this key (e.g. 'result'). The runtime will extract the nested object |
| `integration_auth` | IntegrationAuthConfig / null |  | Integration-backed authentication configuration for bearer-token injection. Point it at any integration that issues OAuth2 client-credentials tokens. |
| `use_responses_api` | boolean | false | Whether to use the GPT 5.x+ style Responses API, instead of Chat Completions API for this Custom LLM. See https://developers.openai.com/api/reference/resources/ |
| `decisions_api` | enum / null |  | On a Decisions step, answer on this endpoint's Decisions API (POST <base URL>/decisions), which returns each answer with its probability or confidence. Choose t |
| `supports_audio_input` | boolean | false | Whether the model behind this gateway accepts audio input. Off by default: audio sent to a model that cannot take it fails the request. Chat Completions only; i |

## global_default_llm (provider `default_provider`)

Models: free-form / n.a.

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "default_provider" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `type` | const:global_default_llm | "global_default_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |

## no_llm (provider `None`)

Models: free-form / n.a.

| field | type | default | notes |
|---|---|---|---|
| `logical_id` | string / null |  | Unique identifier for the LLM configuration |
| `named_llm_config_id` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its ID. |
| `named_llm_config_name` | string / null |  | If this configuration was resolved from a reusable named LLM configuration, this holds its name. |
| `provider` | LLMProvider / null | "default_provider" | The selected Large Language Model provider from the available options. |
| `streaming` | boolean | false | Whether to enable streaming for the LLM response. |
| `max_retries` | integer / null | 3 | Maximum number of retries for the LLM request in case of failure. |
| `max_parse_retries` | integer / null | 3 | Maximum number of times to re-invoke the LLM when a successful response cannot be parsed into the expected structured (JSON) output. Distinct from `max_retries` |
| `max_tokens` | integer / null |  | Maximum number of tokens to generate in the response. |
| `temperature` | number / null |  | Controls the randomness of the model's output. Lower values make the output more deterministic. |
| `request_timeout_ms` | integer / null |  | Timeout for the request in milliseconds. |
| `seed` | integer / null |  | Seed for random number generation to ensure reproducibility. |
| `model_kwargs` | object |  | Additional keyword arguments to pass to the LLM provider's API. |
| `api_key` | string / null |  | API key to access the LLM provider endpoint. Admins can see the stored key here; for every other role it is stored securely and never shown back, and leaving it |
| `do_not_split_sentences` | boolean | false | Whether to avoid splitting sentences in the LLM response. |
| `truncated_max_recent_messages` | integer / null |  | Maximum number of recent messages to keep when truncating the conversation history. If not set, no truncation is applied. If set, the recent conversation histor |
| `type` | const:no_llm | "no_llm" | Differentiator field that helps in identifying this particular type of config when serializing and deserializing |