Phase 1 — LLM application foundations
<br>
Weeks 1–2
<br>
Objective: Understand how to communicate with LLMs and build your first AI-powered application.

Learn:
- What are LLMs, tokens and context windows?
- How inference works at a high level.
- System prompts, user prompts and prompt engineering.
- Temperature, output limits and model parameters.
- API integration and streaming responses.
- Developer tools: browser Network tab, Console, Terminal, logs, JSON and API testing.
Build: A simple chatbot using an LLM API.

Completion criteria:
- [ ] Successfully call an LLM API.
- [ ] Handle user input and model responses.
- [ ] Handle API errors and loading states.
- [ ] Understand request/response JSON.
- [ ] Store conversation history in memory.

Phase 2 — Structured AI applications
<br>
Weeks 3–4
<br>
Objective: Make LLM outputs useful and predictable for software applications.

Learn:
- Structured outputs and JSON schemas.
- Function/tool calling.
- Zod validation.
- Model hallucinations and limitations.
- Conversation state.
- Retry mechanisms and timeout handling.
Build: An AI assistant that can call at least two application functions, such as checking a booking and creating a booking.

Completion criteria:
- [ ] Define tools with clear schemas.
- [ ] Let the model select a tool.
- [ ] Execute the tool in TypeScript.
- [ ] Return the result to the model.
- [ ] Validate inputs and outputs.
- [ ] Handle invalid tool calls safely.

Phase 3 — RAG and knowledge systems
<br>
Weeks 5–7
Objective: Make AI applications work with external knowledge.

Learn:
- Embeddings and vector similarity.
- Vector databases and ChromaDB.
- Document loading and parsing.
- Fixed-size, sentence-based and semantic chunking.
- Similarity search.
- Keyword search (BM25).
- Hybrid retrieval and reranking.
- Retrieval-Augmented Generation (RAG).
Build: A document question-answering system that answers questions using your own PDFs and notes.

Completion criteria:
- [ ] Load PDF/TXT documents.
- [ ] Split documents into chunks.
- [ ] Generate embeddings.
- [ ] Store and retrieve vectors.
- [ ] Return relevant context.
- [ ] Generate answers with source references.
- [ ] Test retrieval quality with sample questions.

Phase 4 — AI agents and workflows
<br>
Weeks 8–10
<br>
Objective: Move from simple LLM calls to autonomous, controlled workflows.

Learn:
- Agent vs chatbot vs workflow.
- ReAct loop: Thought → Action → Observation.
- Tool-using agents.
- Planning and execution.
- Workflow states and transitions.
- Short-term and long-term memory.
- Failure detection and recovery.
- Bounded execution and stopping conditions.
Build: A tool-using agent that can plan, execute, observe results and recover from controlled failures.

Completion criteria:
- [ ] Implement an agent execution loop.
- [ ] Register multiple tools.
- [ ] Maintain execution state.
- [ ] Set maximum execution steps.
- [ ] Detect tool failures.
- [ ] Verify task completion using postconditions.

Phase 5 — Frameworks and architecture
<br>
Weeks 11–13
<br>
Objective: Understand how production-oriented AI systems are structured.

Learn:
- LangChain (JavaScript/TypeScript).
- LangGraph.
- Orchestrator-worker architecture.
- Two-agent systems (worker and reviewer).
- Role-based agents.
- Multi-agent communication and coordination.
- MCP fundamentals.
Build: A small orchestrator-worker application, with a worker performing a task and a reviewer checking the output.

Completion criteria:
- [ ] Understand graph-based workflows.
- [ ] Implement an orchestrator.
- [ ] Implement specialized workers.
- [ ] Pass structured results between agents.
- [ ] Implement reviewer feedback.
- [ ] Understand when multiple agents are unnecessary.

Phase 6 — Production AI engineering
<br>
Weeks 14–16
<br>
Objective: Make AI applications reliable, secure and measurable.

Learn:
- Guardrails and input/output validation.
- Prompt injection and tool security.
- Privacy and sensitive data handling.
- Observability: traces, logs and metrics.
- LLM evaluation and test datasets.
- Latency and token-cost optimization.
- Deployment, monitoring and backups.
- Rate limits, retries and caching.
Build: Production-ready version of your agent framework.

Completion criteria:
- [ ] Add structured logging and execution traces.
- [ ] Add safety policies.
- [ ] Measure task success rate.
- [ ] Measure latency and token usage.
- [ ] Test failure scenarios.
- [ ] Deploy a working application.

Weeks 17–20 are optional extension weeks: deeper multi-agent systems, advanced RAG, LLM evaluation, model fine-tuning fundamentals and additional portfolio projects. Don't rush into these before completing the core phases.
