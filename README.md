<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=venom&color=0:ff0080,50:7928ca,100:00d4ff&height=220&section=header&text=Aman%20Gupta&fontSize=70&fontColor=ffffff&fontAlignY=38&desc=I%20build%20AI%20agents%20by%20day%20and%20local-first%20systems%20by%20night&descSize=18&descAlignY=60&animation=fadeIn"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=22&pause=900&color=FF0080&center=true&vCenter=true&width=760&lines=Production+AI+agents+%E2%80%94+email%2C+voice%2C+reconciliation;Durable+agents%2C+approvals%2C+evals%2C+sandboxes;Local-first+%2B+end-to-end+encrypted+by+default;Go+%E2%80%A2+Python+%E2%80%A2+Kotlin+%E2%80%A2+TypeScript;Reading+Kafka%2C+K8s+%26+OTel+source+for+fun" />

</div>

### ⚡ Right now

- 🏢 **At work:** I co-own our in-house agent framework (LangGraph + Deep Agents, MCP tools) and build an AI collections product end to end: agents that chase overdue invoices over email and voice calls, reconcile payments and sync with ERPs. Python/FastAPI services on Kafka + MongoDB on AWS, with a React + TypeScript UI.
- 🤝 **Open source:** contributing to cloud-native and AI infra projects.
- 🌙 **Side projects:** the parts that make AI agents safe to run (memory, approvals, evals, sandboxes, crash-proof workflows), plus local-first, encrypted tools in Go and Kotlin.
- 📚 **Grinding:** LeetCode + Codeforces in C++ and Python.

### 🤖 AI agent infrastructure

| Project | What it does | Stack |
|---|---|---|
| [**Agentic Memory**](https://github.com/aman99dex/Agentic_Memory) | Long-term memory for LLM agents. It saves every turn on its own, updates facts that change, keeps projects separate and briefs each new session. | Python · pgvector · SQLite |
| [**Durable Agent Team**](https://github.com/aman99dex/durable-agent-team) | Researcher, Coder and Reviewer agents that survive crashes and wait days for a human's sign-off. Typed handoffs, sandboxed code, approval tied to the exact version. | Python · Temporal · LangGraph |
| [**Agent Approval Gate**](https://github.com/aman99dex/agent-approval-gate) | Pauses an agent before it touches money or a customer, asks a human in Slack or the terminal, and resumes days later from the same step. Hash-chained audit log. | Python · LangGraph · SQLite |
| [**Agent Code Sandbox**](https://github.com/aman99dex/agent-code-sandbox) | Runs agent-written Python in a throwaway container with no network, no host files and hard limits, tested with a suite of escape attempts. | Python · gVisor · Docker |
| [**Trajectory Eval Gate**](https://github.com/aman99dex/trajectory-eval-gate) | CI gate that grades the agent's journey, not just its answer: fails a PR when tool calls, their order or approvals change. Reusable GitHub Action. | Python · GitHub Actions |
| [**Postgres MCP**](https://github.com/aman99dex/postgres-mcp-raw) | MCP server for Postgres written directly on JSON-RPC, no SDK. What an agent may do is enforced by database logins, not by a filter that reads SQL. | Go · Postgres · MCP |
| [**LLM Cost Gateway**](https://github.com/aman99dex/llm-cost-gateway) | OpenAI-compatible gateway with learned routing, circuit breakers, caching and a cost record per request, plus honest measurements of what routing really saves. | Go · OpenTelemetry |

### 🔐 Local-first and developer tools

| Project | What it does | Stack |
|---|---|---|
| [**Orbis**](https://github.com/aman99dex/orbis) | Local-first context store for you *and* your coding agents: notes, PDFs and pages in a plain folder, an orbit graph and a built-in MCP server. Win/macOS releases. | Go · Wails · MCP |
| [**Obligo**](https://github.com/aman99dex/Obligo) | License scanner that checks what your *deployment* actually obliges you to do (SSPL, BSL, AGPL…), not just the license names. On PyPI. | Python |
| [**RelayMesh**](https://github.com/aman99dex/relaymesh) 🚧 | E2E-encrypted Android messenger that falls back to phone-to-phone BLE / Wi-Fi Aware mesh when there's no signal. | Kotlin |
| [**p2p**](https://github.com/aman99dex/Decentralised-P2P-File-Sharing) 🚧 | `p2p send ./photos` → share a code → encrypted direct transfer. No account, no server. | Go |

### 🛠️ Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=flat-square&logo=kotlin&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![Claude](https://img.shields.io/badge/Claude-D97757?style=flat-square&logo=anthropic&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-000000?style=flat-square&logo=modelcontextprotocol&logoColor=white)
![Temporal](https://img.shields.io/badge/Temporal-000000?style=flat-square&logo=temporal&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Kafka](https://img.shields.io/badge/Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-425CC7?style=flat-square&logo=opentelemetry&logoColor=white)
![Twilio](https://img.shields.io/badge/Twilio-F22F46?style=flat-square&logo=twilio&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=white)

### 📡 Reach me

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/aman-kumar-gupta-2b294930b)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:kumarguptaaman896@gmail.com)

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:00d4ff,50:7928ca,100:ff0080&height=110&section=footer"/>
