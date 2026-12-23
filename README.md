<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/header-narrow.svg">
  <img width="100%" src="assets/header.svg" alt="Aman Gupta. I build AI agents that take a crash and keep going. An agent run saves a checkpoint, its process is killed, a new worker resumes from the same step, waits days for a human, and finishes.">
</picture>
</p>

Anyone can demo an agent. I build the ones you can leave alone with a customer, a database and a budget.

**By day** I co-own an in-house agent framework and build an AI collections product end to end. My agents read the inbox, pick up the phone, chase the overdue invoice, reconcile the payment and sync the ERP. I work on every layer of it: LangGraph and MCP tools, Kafka, FastAPI, MongoDB, AWS, and the React screens on top.

**By night** I take apart everything that goes wrong with AI agents and build the fix, usually from scratch and always with tests that try to break it.

## Everything that can go wrong with an agent, and what I built for it

| Your agent… | So I built |
|:---|:---|
| **dies halfway through the job** | [**Durable Agent Team**](https://github.com/aman99dex/durable-agent-team)<br>Kill the worker mid-review and another one picks up at the same step. Three agents, one human sign-off, and approval that only counts for the exact code you saw. <br>`Python` `Temporal` `LangGraph` |
| **wants to spend your money** | [**Agent Approval Gate**](https://github.com/aman99dex/agent-approval-gate)<br>It stops, asks a human on Slack, and carries on days later from the exact same step. Edit the audit log and it shows. <br>`Python` `LangGraph` `SQLite` |
| **runs code it made up a second ago** | [**Agent Code Sandbox**](https://github.com/aman99dex/agent-code-sandbox)<br>A throwaway gVisor box with no network and no host files. Its test suite is a list of escape attempts. <br>`Python` `gVisor` `Docker` |
| **has your database password** | [**Postgres MCP**](https://github.com/aman99dex/postgres-mcp-raw)<br>MCP written straight on JSON-RPC, no SDK. A read-only agent can't write even if every check in my code fails, because Postgres itself says no. <br>`Go` `Postgres` `MCP` |
| **forgets everything you told it** | [**Agentic Memory**](https://github.com/aman99dex/Agentic_Memory)<br>Remembers every turn by itself, replaces facts that changed, and never mixes up two projects. <br>`Python` `pgvector` `SQLite` |
| **gives the right answer the wrong way** | [**Trajectory Eval Gate**](https://github.com/aman99dex/trajectory-eval-gate)<br>Fails the pull request when the agent skips an approval or reorders its steps, even if the final answer still looks perfect. <br>`Python` `GitHub Actions` |
| **burns through the budget** | [**LLM Cost Gateway**](https://github.com/aman99dex/llm-cost-gateway)<br>Routes, caches, breaks circuits and prices every request. Then it measures what routing really saves, including when the answer is "not much". <br>`Go` `OpenTelemetry` |

## No cloud required

- [**Orbis**](https://github.com/aman99dex/orbis): one place for your notes, PDFs and pages that both you *and* your coding agents can read. Plain folder, orbit graph, built-in MCP server, Windows and macOS releases. `Go`
- [**Obligo**](https://github.com/aman99dex/Obligo): tells you what your *deployment* legally owes under SSPL, BSL, AGPL and friends, not just which licenses you have. On PyPI. `Python`
- [**RelayMesh**](https://github.com/aman99dex/relaymesh) (in progress): an encrypted Android messenger that hops phone to phone when there's no signal. `Kotlin`
- [**p2p**](https://github.com/aman99dex/Decentralised-P2P-File-Sharing) (in progress): `p2p send ./photos`, share a code, done. No account, and nobody in between can read your files. `Go`

## What I reach for

**Agents**<br>
![LangGraph](https://img.shields.io/badge/LangGraph-17122B?style=flat-square&logo=langchain&logoColor=FFC21F)
![Temporal](https://img.shields.io/badge/Temporal-17122B?style=flat-square&logo=temporal&logoColor=FFC21F)
![MCP](https://img.shields.io/badge/MCP-17122B?style=flat-square&logo=modelcontextprotocol&logoColor=FFC21F)
![Claude](https://img.shields.io/badge/Claude-17122B?style=flat-square&logo=anthropic&logoColor=FFC21F)
![Twilio](https://img.shields.io/badge/Twilio-17122B?style=flat-square&logo=twilio&logoColor=FFC21F)

**Backend**<br>
![Python](https://img.shields.io/badge/Python-17122B?style=flat-square&logo=python&logoColor=FFC21F)
![Go](https://img.shields.io/badge/Go-17122B?style=flat-square&logo=go&logoColor=FFC21F)
![FastAPI](https://img.shields.io/badge/FastAPI-17122B?style=flat-square&logo=fastapi&logoColor=FFC21F)
![Kafka](https://img.shields.io/badge/Kafka-17122B?style=flat-square&logo=apachekafka&logoColor=FFC21F)
![Postgres](https://img.shields.io/badge/Postgres-17122B?style=flat-square&logo=postgresql&logoColor=FFC21F)
![MongoDB](https://img.shields.io/badge/MongoDB-17122B?style=flat-square&logo=mongodb&logoColor=FFC21F)
![Redis](https://img.shields.io/badge/Redis-17122B?style=flat-square&logo=redis&logoColor=FFC21F)

**Everything around it**<br>
![TypeScript](https://img.shields.io/badge/TypeScript-17122B?style=flat-square&logo=typescript&logoColor=FFC21F)
![React](https://img.shields.io/badge/React-17122B?style=flat-square&logo=react&logoColor=FFC21F)
![Kotlin](https://img.shields.io/badge/Kotlin-17122B?style=flat-square&logo=kotlin&logoColor=FFC21F)
![C++](https://img.shields.io/badge/C%2B%2B-17122B?style=flat-square&logo=cplusplus&logoColor=FFC21F)
![AWS](https://img.shields.io/badge/AWS-17122B?style=flat-square&logo=amazonwebservices&logoColor=FFC21F)
![Docker](https://img.shields.io/badge/Docker-17122B?style=flat-square&logo=docker&logoColor=FFC21F)
![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-17122B?style=flat-square&logo=opentelemetry&logoColor=FFC21F)

Also contributing to cloud-native and AI infra projects, and sparring with LeetCode and Codeforces.

## Come argue with me about agents

[LinkedIn](https://www.linkedin.com/in/aman-kumar-gupta-2b294930b) or [kumarguptaaman896@gmail.com](mailto:kumarguptaaman896@gmail.com).
