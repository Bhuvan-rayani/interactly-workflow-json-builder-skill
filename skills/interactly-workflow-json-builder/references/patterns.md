# Proven patterns

1. **Static greeting start**: `say_static` (start) -> `say_llm`. A `say_llm` start stays silent until the caller speaks.
2. **Fetch-then-agent**: agent --(conditional edge with `args_schema`)--> fetch `tool_node` --(direct)--> agent. The agent prompt contains `RESULT: [[result_var]]` and says what to do while it is still unset. Avoids the "speak and fire an edge in one turn" stall.
3. **Writes**: agent collects the arguments, a conditional edge leads into a POST `tool_node` (secret key in the header as `{{secret_global}}`), a direct edge returns to the agent, which reads the result and confirms. Check Logs > Tools for the real HTTP status; run status can say Completed while the tool failed.
4. **Authenticated APIs**: always use `tool_node`s. Secrets are masked for tools an LLM node calls itself.
5. **Shared prompt block**: put date/timezone, voice style and common rules in `prompt_prefix` (workflow default) so every agent obeys them.
6. **Multi-step / multi-agent flows**: give each conditional edge a unique name and a full-sentence condition, and mention the edge by name in the prompt of the node it leaves. Add an explicit fallback for "nothing fits".
7. **Parallel work**: direct edge with `companion_thread_config` (thread_id, stop_with_main_thread); read cross-thread values as `[[thread_<id>.<var>]]`.
8. **Post-call analysis**: `analysis_llm` / `decisions` -> `store_analysis` after `end_conversation`.
9. **Errors**: set `on_failure: route` and branch on `<result>_success` / `_error` where a fallback matters.
10. **Versioning**: edit as a new version, test with Run Workflow or Simulation, then Mark as Active. In-flight runs keep their version.

## Patterns seen in production-style workflows

11. **Global safety-net nodes**: nodes with `global_node_config.is_global: true` and a `condition` (for example urgent/safety wording, opt-out or do-not-contact request, "talk to a human") reachable from anywhere. Each ends in its own short path (log, confirm, hand off) instead of a long edge web.
12. **Prepare step**: a node right after the greeting that computes call-level facts (today's date, which variant applies, which details are missing) so later prompts stay short.
13. **Identity gate before disclosure**: outbound or sensitive flows verify identity first (limited attempts, then hand to a person) and disclose nothing until it succeeds.
14. **Voicemail path**: a `say_static` fixed message with no sensitive details, an optional `send_sms` with only the business name and callback number, then a logging/terminal node.
15. **One playbook node with several tools**: a single `say_llm` node that carries a few attached tools and a prompt that branches on a run variable (such as `call_reason`), instead of one node per reason, when the reasons share most steps.
16. **Trigger workflow**: a small workflow that only starts another call/run with run variables; defaults produce a test run.
17. **Edge naming**: name edges "Source -> Destination" so canvas and logs read clearly.
18. **Attached-tool fields worth knowing** (LLM-called tools): `variable_arguments` (workflow supplies a value and hides it from the model), `result_variable_mappings`, `expand_result_into_runtime_variables`, `static_messages_config` and `wait_messages_config` (what is said while a tool runs), tool timeout, and interruption behaviour. Inline Python tools need `code` as a self-contained function.
19. **Lookup before the agent speaks**: a node that only fetches data (for example open times) sits between the step that gathered the inputs and the agent that presents the result. Confirms pattern 2.
20. **Failure branch**: when a lookup can fail, give the lookup node a failure route to a short "system unavailable" node that apologises and ends, instead of letting the agent improvise.
21. **Catch-all global node**: one global node for "anything this line does not handle" that hands over to a person, next to the safety-net globals.
22. **Typical outbound/inbound spine**: Greeting -> Set up call -> (optional intake/classifier) -> Identify -> Find/lookup -> Act -> End, with globals for urgent, opt-out and handoff.

## Data-heavy / chat analytics workflows

23. **Silent extractor after each conversational turn**: a conversational `say_llm` asks the question; a `worker_llm` with `structured_output_schema` then extracts the value as JSON only, so extraction never drifts into chat prose.
24. **Retry counters as nodes**: small nodes that increment or reset a counter variable (for example `empty_attempts`); a conditional edge on the counter sends the user to a "stuck" help node after N misses.
25. **Deterministic compute in a tool**: do arithmetic, aggregation and formatting in a tool (inline Python / `tool_node`), and let the LLM only explain the formatted result. The LLM never does the maths.
26. **OAuth/token exchange**: a `tool_node` exchanges client credentials for a bearer token (credentials in Secret globals, never in JSON), a following `tool_node` calls the API with the token; each has its own error node that explains the failure.
27. **Free big payloads**: after summarising a large API response, clear that variable in a small node so later nodes do not carry the whole body in state.
28. **Fixture toggle**: a global/run variable (for example `use_api_fixtures`) routes to a node that loads canned data, so the same downstream nodes can be tested without the real API.
29. **Error nodes per failure**: every fallible step (lookup, auth, fetch) has a named error node that explains the problem and returns the user to the step that fixes it.

## More production habits

30. **Descriptive version names**: name versions by what changed (for example "v3 inline tools, create + schedule at confirmation") so Versions and Simulation comparisons are readable.
31. **Inline integration tools**: attach tools directly on the node that uses them (booking node with its lookup/create/book tools) instead of a separate node per call, when the node's prompt owns the whole step.
32. **Warm transfer global**: a global node that forwards to a person with a short spoken hand-off line, next to a global closing line.
33. **One agent, many tools**: a single conversational node with several tools (for example six) is fine for a narrow line; add nodes only when steps need different prompts or hand-offs.
34. **Describe every node**: a one-line description on every node and edge makes the canvas readable and was the norm in every team workflow reviewed.
