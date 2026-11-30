# 018: Read-Only Database Role Scope for MCP Server

Stage: S7 · Date: 2026-11-30 · Author: Shreyash · Drafted by agent: yes

## Choice

The MCP server connects to Redshift as a dedicated database user `lab_ro` (`PASSWORD DISABLE`, authenticated via IAM Redshift Data API). It is granted `USAGE` only on the `marts` schema and `SELECT` only on `marts.zone_hour_stats`.

## Rejected alternative

Using the administrative user `labadmin` or granting broader access across `ingest` and `staging` schemas.

## Why

Following the principle of least privilege, the customer-facing AI assistant only requires access to aggregated business statistics in marts. Limiting permissions to `SELECT` on `marts.zone_hour_stats` ensures that even in the event of an indirect prompt injection or unintended tool execution, raw customer trip records (`ingest.raw_trips`) and feature sets cannot be queried, altered, or deleted.

## What would show this was wrong

If a legitimate analytics feature requires accessing another mart that is blocked, in which case specific `SELECT` privileges should be granted explicitly rather than granting broad schema ownership.
