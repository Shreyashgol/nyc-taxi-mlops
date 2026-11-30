# 019: Defending Against Indirect Prompt Injection in RAG Wiki

Stage: S7 · Date: 2026-11-30 · Author: Shreyash · Drafted by agent: yes

## Choice

Apply defense-in-depth across the tool layer, system prompt, and database boundaries:
1. Strict parameter validation in `Warehouse.query` using Redshift Data API named parameters (disallowing arbitrary SQL injection).
2. Explicit `TOOLS_PROMPT` instructing the model to use tools exclusively for trip time estimation and zone metrics.
3. Database-level read-only restriction (`lab_ro`), ensuring that even if an injected instruction directs the assistant to inspect private schemas or drop tables, the database engine enforces rejection.

## Rejected alternative

Relying exclusively on the LLM's system prompt to ignore malicious instructions found inside retrieved wiki context documents. LLMs can be persuaded or confused by adversarial formatting (indirect prompt injection); prompt guidance alone is not a security boundary.

## Why

Security boundaries must be enforced outside the model's stochastic reasoning. Restricting permissions at the database role level and enforcing parameterized queries guarantees that data access invariants hold regardless of what content is injected into retrieved documents.

## What would show this was wrong

If an attacker crafts an input that successfully bypasses tool whitelisting or consumes excess query budget through nested automated calls.
