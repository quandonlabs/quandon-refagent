# quandon-refagent

> **Assertion this repository will satisfy:**
> The action log is provably complete - every one of 20 deliberately seeded exotic action paths appears in the trace, verified by test, not by inspection.

A reference agent built to be measured rather than to be useful. Two MCP servers, a LangGraph
state machine, full OpenTelemetry instrumentation, and twenty seeded action paths that a naive
gateway would never see: direct interface calls, local shell execution, an unregistered second
tool server, an in-process SDK path, and asynchronous callbacks.

This is the ground truth against which any guardrail's coverage can be measured. It is the
second half of the Stage 1 gate and the entire foundation of the Stage 3 silent-path work.

## Status

Stage 1, week 0. Scaffold only. Built in weeks 1-12.

## Licence

Apache-2.0.
