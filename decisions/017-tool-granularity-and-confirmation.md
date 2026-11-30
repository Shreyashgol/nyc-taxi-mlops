# 017: Tool Granularity and Automatic Execution for Assistant

Stage: S7 · Date: 2026-11-30 · Author: Shreyash · Drafted by agent: yes

## Choice

Expose three fine-grained read-only tools to the assistant: `get_model_info`, `predict_duration`, and `query_zone_stats`. Allow all three tools to execute automatically via `allow_tool_call` without human confirmation.

## Rejected alternative

Requiring a human approval step before tool execution, or providing a single generalized warehouse querying tool (e.g. arbitrary SQL execution).
- Generalized SQL execution would violate the principle of least privilege and expose the system to prompt injection.
- Requiring human confirmation on read-only queries (e.g., getting a trip duration estimate) introduces prohibitive latency and friction for standard customer support queries.

## Why

All three exposed tools are strictly read-only and deterministic. They operate with validated schemas (`contracts/mcp-tools.json`), typed parameters, and cannot mutate application state or warehouse tables. If an external tool were added that performed writes (such as booking a ride, issuing a refund, or modifying account data), human-in-the-loop confirmation would be mandatory.

## What would show this was wrong

If prompt injections manipulate tool arguments to cause denial of service or if write operations are introduced without an approval gate.
