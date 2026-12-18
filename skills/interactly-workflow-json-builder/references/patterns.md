# Proven patterns

1. **Static greeting start**: say_static (start) -> say_llm. A say_llm start stays silent until the caller speaks.
2. **Verify then route**: identity agent collects and checks details, hands to Router only after success; repeated failures lock out (HTTP 423), so cap retries.
3. **Router + specialists**: Router (say_llm, `max_consecutive_tool_calls` 1) has one named conditional edge per specialist plus Goodbye. Specialists end each task with "Anything else?" and have a `X -> Router` edge. If nothing fits, router says staff will call back.
4. **Fetch-then-agent**: Router --(conditional, args)--> fetch tool_node --(direct)--> agent. Agent prompt contains `TOOL RESULTS: [[result_var]]`. Avoids the speak-and-fire stall.
5. **Writes**: agent collects args, conditional edge into a POST tool_node (secret key in header as `{{secret}}`), direct edge back to the agent, which reads the result and confirms. Check Logs > Tools for real status.
6. **Shared prompt block**: put date/timezone/UTC conversion, voice style and disambiguation rules in `prompt_prefix` (workflow default) so every agent obeys them.
7. **Parallel work**: direct edge with `companion_thread_config` (thread_id, stop_with_main_thread); read cross-thread values as `[[thread_<id>.<var>]]`.
8. **Post-call analysis**: analysis_llm / decisions -> store_analysis after end_conversation.
9. **Errors**: set `on_failure: route` and branch on `<result>_success` / `_error` where fallback matters.
10. **Versioning**: edit as a new version, test with Run Workflow or Simulation, then Mark as Active. In-flight runs keep their version.
