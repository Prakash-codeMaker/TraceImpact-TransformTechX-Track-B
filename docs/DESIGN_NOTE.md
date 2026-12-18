# Design note: choosing an agent architecture for change-impact analysis

**Track B · TraceImpact · 17 December 2026**

## Recommendation

Use a **fixed workflow with deterministic computation and a constrained AI explanation step**. Do not use a free-acting agent to decide impact scope. The client provides the governing rules; the system must return a complete, reproducible list and a source trail. This is a rules-and-evidence problem first, language problem second.

## Five common agent-system patterns

| Pattern | What it is | Use it when | Avoid it when | Public implementation example |
|---|---|---|---|---|
| **1. Single agent with tools** | One model interprets a request and calls a bounded set of functions, such as fetching records or calculating a value. | The task is conversational, tool choice varies, and a human can inspect the output. | Completeness depends on exhaustive traversal or exact calculations that must never be skipped. | OpenAI function calling: https://developers.openai.com/api/docs/guides/function-calling |
| **2. Fixed workflow** | A pre-defined sequence of stages with explicit inputs, outputs and control flow. LLM calls can be used at selected nodes, but the order is controlled by code. | Rules are known, auditability matters, and the same process should run the same way every time. | The task is genuinely open-ended and the steps cannot be known in advance. | LangGraph workflows: https://langchain-ai.github.io/langgraph/ |
| **3. Router** | A classifier or triage agent sends each request to one of several specialist handlers. | Requests fall into distinct categories with different policies or expertise. | One request has dependencies across many categories, or misrouting would silently drop work. | OpenAI Agents SDK quickstart: https://developers.openai.com/api/docs/guides/agents/quickstart |
| **4. Orchestrator with worker agents** | A manager decomposes a task, delegates work to specialist agents, then combines their outputs. | Work can be divided into independent research or analysis tasks and combined with validation. | The parts are not independent, handoffs create more failure modes than value, or aggregation must be mathematically complete. | OpenAI agent-building guide: https://developers.openai.com/tracks/building-agents |
| **5. Human approval step** | The system pauses before a consequential action and waits for a named person to approve, reject or edit it. | The output could affect safety, compliance, money, customer data or production systems. | Approval becomes a rubber stamp with no evidence, role checks or audit trail. | LangGraph human-in-the-loop: https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/ |

These are public technical examples, not claims that the linked vendors deploy this exact scientific-instrument workflow.

## MCP in one paragraph

The Model Context Protocol (MCP) is an open client-host-server protocol for connecting AI applications to external capabilities and context. An MCP host contains one or more clients; each client connects to an MCP server that can expose tools, resources and prompts. MCP standardizes the connection surface, not the correctness of a tool's business logic. For TraceImpact, an MCP server could later expose read-only tools such as `get_bom`, `get_parents`, `find_tests` and `find_documents`; authoritative impact computation should remain deterministic and protected by access controls. Reference: https://modelcontextprotocol.io/docs/concepts/architecture

## Application to this brief

| Requirement | Chosen control | Why |
|---|---|---|
| Find every direct use | Indexed BOM lookup | Avoids prompting a model to search by intuition. |
| Travel up the multi-level BOM | Deterministic parent-pointer traversal | Exhaustive, testable and repeatable. |
| Apply type-specific rules | Explicit code branches | Supplier-only changes must not inherit full replace/remove scope. |
| Explain each result | Optional constrained LLM / deterministic fallback | Language generation is useful, but it cannot change the verified set. |
| Prove completeness | Independent fixed-point oracle + 15 requests | Reduces the risk of testing the engine against itself. |
| Prevent unapproved release | Named engineer approval gate | The demo never performs or authorizes a production change. |

## Predicted comparison: fixed workflow vs free-acting agent

A fixed workflow should produce more correct answers for this case. The universe is a structured set of records; every affected parent, test and document is defined by explicit rules. A fixed pipeline can be tested against an answer key and can fail closed if a source record is missing. A free-acting agent may choose a sensible sequence, but it can stop early, overlook one branch, repeat a tool call or provide an explanation without evidence. Agent autonomy may improve exploration, but it is not a substitute for exhaustive graph traversal.

## Data and safety assumptions

1. Data is fully synthetic; no customer, supplier-confidential or patient data is used.
2. Parent references form a tree/forest without cycles. A production system must validate this constraint and reject cycles.
3. A class-scoped test/document record has no assembly association in the provided schema. It is treated as applicable whenever at least one assembly is impacted. This is explicit and must be confirmed with the client.
4. Change-effectivity by revision/date, alternate BOMs, approved substitutes and lot/serial scope are outside the supplied rules.
5. The output is advisory. A named engineer is responsible for verifying the evidence and approving any real change.

## Sources checked

- OpenAI function tools: https://developers.openai.com/api/docs/guides/function-calling
- OpenAI Agents SDK: https://developers.openai.com/api/docs/guides/agents/quickstart
- OpenAI agent-building guide: https://developers.openai.com/tracks/building-agents
- LangGraph overview: https://langchain-ai.github.io/langgraph/
- LangGraph human-in-the-loop: https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/
- MCP architecture: https://modelcontextprotocol.io/docs/concepts/architecture

Accessed 17 December 2026.
