<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/header-narrow.svg">
  <img width="100%" src="assets/header.svg" alt="Aman Gupta. I build AI agents that take a crash and keep going. An agent run saves a checkpoint, its process is killed, a new worker resumes from the same step, waits days for a human, and finishes.">
</picture>
</p>

Anyone can demo an agent. I build the ones you can leave alone with a customer, a database and a budget.

**[Can you kill my agent?](https://aman99dex.github.io/?play)** You get 90 seconds and five ways to stop it. The rest of my work is at [aman99dex.github.io](https://aman99dex.github.io).

**By day** I co-own an in-house agent framework and build an AI collections product end to end. My agents read the inbox, pick up the phone, chase the overdue invoice, reconcile the payment and sync the ERP. I work on every layer of it: LangGraph and MCP tools, Kafka, FastAPI, MongoDB, AWS, and the React screens on top.

**By night** I take apart everything that goes wrong with AI agents and build the fix, usually from scratch and always with tests that try to break it.

## The trouble with your agent

<p align="center">
<a href="https://github.com/aman99dex/durable-agent-team"><img width="410" src="assets/cards/durable-agent-team.svg" alt="It crashes, so I built Durable Agent Team"></a>
<a href="https://github.com/aman99dex/agent-approval-gate"><img width="410" src="assets/cards/agent-approval-gate.svg" alt="It spends money, so I built Agent Approval Gate"></a>
<a href="https://github.com/aman99dex/agent-code-sandbox"><img width="410" src="assets/cards/agent-code-sandbox.svg" alt="It runs wild code, so I built Agent Code Sandbox"></a>
<a href="https://github.com/aman99dex/postgres-mcp-raw"><img width="410" src="assets/cards/postgres-mcp-raw.svg" alt="It has your database, so I built Postgres MCP"></a>
<a href="https://github.com/aman99dex/Agentic_Memory"><img width="410" src="assets/cards/Agentic_Memory.svg" alt="It forgets, so I built Agentic Memory"></a>
<a href="https://github.com/aman99dex/trajectory-eval-gate"><img width="410" src="assets/cards/trajectory-eval-gate.svg" alt="It skips steps, so I built Trajectory Eval Gate"></a>
<a href="https://github.com/aman99dex/llm-cost-gateway"><img width="410" src="assets/cards/llm-cost-gateway.svg" alt="It burns cash, so I built LLM Cost Gateway"></a>
<a href="https://github.com/aman99dex/orbis"><img width="410" src="assets/cards/orbis.svg" alt="It can't see your notes, so I built Orbis"></a>
</p>

<details>
<summary><b>How each one works, in words</b></summary>
<br>

| Your agent… | So I built |
|:---|:---|
| **dies halfway through the job** | [**Durable Agent Team**](https://github.com/aman99dex/durable-agent-team)<br>Kill the worker mid-review and another one picks up at the same step. Three agents, one human sign-off, and approval that only counts for the exact code you saw. <br>`Python` `Temporal` `LangGraph` |
| **wants to spend your money** | [**Agent Approval Gate**](https://github.com/aman99dex/agent-approval-gate)<br>It stops, asks a human on Slack, and carries on days later from the exact same step. Edit the audit log and it shows. <br>`Python` `LangGraph` `SQLite` |
| **runs code it made up a second ago** | [**Agent Code Sandbox**](https://github.com/aman99dex/agent-code-sandbox)<br>A throwaway gVisor box with no network and no host files. Its test suite is a list of escape attempts. <br>`Python` `gVisor` `Docker` |
| **has your database password** | [**Postgres MCP**](https://github.com/aman99dex/postgres-mcp-raw)<br>MCP written straight on JSON-RPC, no SDK. A read-only agent can't write even if every check in my code fails, because Postgres itself says no. <br>`Go` `Postgres` `MCP` |
| **forgets everything you told it** | [**Agentic Memory**](https://github.com/aman99dex/Agentic_Memory)<br>Remembers every turn by itself, replaces facts that changed, and never mixes up two projects. <br>`Python` `pgvector` `SQLite` |
| **gives the right answer the wrong way** | [**Trajectory Eval Gate**](https://github.com/aman99dex/trajectory-eval-gate)<br>Fails the pull request when the agent skips an approval or reorders its steps, even if the final answer still looks perfect. <br>`Python` `GitHub Actions` |
| **burns through the budget** | [**LLM Cost Gateway**](https://github.com/aman99dex/llm-cost-gateway)<br>Routes, caches, breaks circuits and prices every request. Then it measures what routing really saves, including when the answer is "not much". <br>`Go` `OpenTelemetry` |
| **can't see your notes** | [**Orbis**](https://github.com/aman99dex/orbis)<br>One place for notes, PDFs and pages that you *and* your coding agents can read. Plain folder, orbit graph, built-in MCP server, Windows and macOS releases. <br>`Go` `Wails` `MCP` |

</details>

## Also built, no cloud required

- [**Night Post**](https://github.com/aman99dex/night-post): learn computer science by running a post office. You write Python and a dark 3D valley lights up, or you open the workshop and fix real C++, Rust and Go. It runs on a Python interpreter I built for it. [Play it](https://aman99dex.github.io/night-post/). `TypeScript` `three.js`
- [**Obligo**](https://github.com/aman99dex/Obligo): tells you what your *deployment* legally owes under SSPL, BSL, AGPL and friends, not just which licenses you have. On PyPI. `Python`
- [**RelayMesh**](https://github.com/aman99dex/relaymesh) (working prototype): an encrypted Android messenger that hops phone to phone when there's no signal. `Kotlin`
- [**p2p**](https://github.com/aman99dex/Decentralised-P2P-File-Sharing): `p2p send ./photos`, share a code, done. No account, and nobody in between can read your files. `Go`

## Open source

Contributor to [**OpenTelemetry**](https://opentelemetry.io), the CNCF standard for tracing and metrics:

- [**opentelemetry-go-compile-contrib**](https://github.com/open-telemetry/opentelemetry-go-compile-contrib/commits/main/?author=aman99dex): tracing AI calls in Go apps without touching their code. `Go`
- [**opentelemetry-go**](https://github.com/open-telemetry/opentelemetry-go/commits/main/?author=aman99dex): the official Go SDK. `Go`

## What I work with

| Area | Tools |
|---|---|
| **Agents** | `LangGraph` `LangChain` `Deep Agents` `MCP` `Temporal` `Claude` `Agent SDK` `OpenAI` `Bedrock` `Ollama` `gVisor` `n8n` |
| **Backend** | `Python` `Go` `FastAPI` `Pydantic` `Kafka` `Redis` `SQS` `SSE` `JSON-RPC` `APScheduler` `Kotlin` `C++` |
| **Data and documents** | `DocumentDB` `MongoDB` `Postgres` `pgvector` `MySQL` `SQLite` `S3` `Neo4j` `PaddleOCR` `LlamaParse` `Cloud Vision` `PyMuPDF` |
| **Cloud and edge** | `AWS ECS` `ECR` `CodeBuild` `SSM` `CloudWatch` `Cloud Map` `Docker` `Kong` `Lua` `Secrets Manager` `nginx` `GitHub Actions` |
| **Integrations** | `Zoho` `SAP` `Xero` `QuickBooks` `NetSuite` `Oracle Fusion` `Twilio` `Nylas` `ElevenLabs` `Deepgram` `Freshdesk` `SharePoint` |
| **Frontend** | `TypeScript` `React` `Next.js` `Vite` `Tailwind` `Material UI` `Auth0` `Zod` `TanStack` `Recharts` `Ant Design` `GrowthBook` |
| **Quality and ops** | `pytest` `Hypothesis` `Vitest` `Playwright` `MSW` `Ruff` `Semgrep` `Jaeger` `Grafana` `Prometheus` `Coralogix` `OpenTelemetry` |
| **Up next** | `Keycloak` `Traefik` `SQLAlchemy` `Alembic` `asyncpg` `React Flow` `CEL` `Testcontainers` `mypy` `Import Linter` `React Router` `Mailpit` |

Also sparring with LeetCode and Codeforces.

## Come argue with me about agents

[LinkedIn](https://www.linkedin.com/in/aman-kumar-gupta-2b294930b) or [kumarguptaaman896@gmail.com](mailto:kumarguptaaman896@gmail.com).
