# AI engineering in 2027 • where to place the next hour

**[Read the 2027 evidence review and January build plan](verified-review.md)** · 1 January 2027. The new review supersedes conflicting claims below.

Research baseline • 1 January 2027. Primary accounts describe what teams tried. Controlled studies address narrower causal questions. The experiments below are proposals. There is no defensible universal percentile for agentic engineering.

**Bet on owning outcomes across the application and its runtime.** A powerful demonstration is one request that fails in a realistic way, a trace that explains why, a fix, and a replay proving the fix survives other cases within budget. Build one such system before building a platform for many.

## What changed

Early copilots mostly shortened the path from intent to code. Tool-using agents can inspect the environment, make changes and run checks. A software factory makes that loop repeatable across tasks. It stores a specification, gives each run an isolated workspace, runs checks independent of the implementation, and records an auditable release decision. As generation gets cheaper, writing discriminating tests, finding relevant context, limiting permissions and reviewing consequences consume a greater share of attention. That is the working hypothesis to test locally.

### Read the people behind the systems

| Source | Mechanism worth copying | Where it breaks or costs too much |
|---|---|---|
| Lauren Tan, [how](https://github.com/poteto/how) and [Cursor pstack guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) | Explain a simple flow directly. For complex ones, split exploration across two to four readers and synthesize. For unattended work specify a checkable finish condition, isolated workspace, decision log and stopping rule. Bind approval to the reviewed patch. | A walkthrough can confidently describe a path that never runs. Require file references and one runtime example. The [conference presentation](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine) separately supports speaker-reported Grok Bot counts. They do not establish a causal effect. |
| Alistair Gray, [Stripe Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) | Put deterministic setup, checks and transitions around bounded model decisions. Keep human review. | Internal developer tooling and predictable environments carry much of the value. Start with a script. |
| [StrongDM](https://factory.strongdm.ai/) and [Attractor](https://github.com/strongdm/attractor) | Store realistic acceptance scenarios separately from the agent's working tests. Explore explicit workflow graphs. | Removing human code review is their experimental constraint. An agent can satisfy a weak scenario while corrupting data. Keep review and rollback for consequential changes. |
| Ryan Lopopolo, [harness engineering](https://openai.com/index/harness-engineering/) and [Symphony](https://openai.com/index/open-source-codex-orchestration-symphony/) | Make conventions discoverable in the repository, enforce them mechanically, and dispatch work from issues once the manual path works. | Dispatching an ambiguous backlog multiplies review burden. Measure accepted outcomes per reviewer hour. |
| Wilson Lin, [Cursor scaling agents](https://cursor.com/blog/scaling-agents) and [Anthropic research system](https://www.anthropic.com/research/multi-agent-research-system) | Parallelize distinct searches with a coordinator responsible for coverage and reconciliation. | Anthropic reports roughly 15 times the tokens of chat in its setting. Shared mutable state and tight sequencing erode gains. Compare against one equally funded agent. |
| Prithvi Rajasekaran, [long-running app harnesses](https://www.anthropic.com/research/harness-design-long-running-apps) and [agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Separate construction from judgment. Grade actual end state, sample traces and periodically calibrate graders with people. | An evaluator sharing the generator's blind spots can reward polished errors. Seed known broken outputs. |
| [Mitchell Hashimoto](https://mitchellh.com/writing/my-ai-adoption-journey), [Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/), [Boris Tane](https://boristane.com/blog/how-i-use-claude-code/) | Study delegation from real failures, see a test fail first and annotate the plan before implementation. | Personal accounts generate hypotheses. Skip elaborate plans when the acceptance check is already unambiguous. |

### The uncomfortable evidence

The [Copilot experiment](https://arxiv.org/abs/2302.06590) found 55.8% faster completion on one constrained HTTP-server task. [METR's early 2025 trial](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) found experienced maintainers took 19% longer in familiar repositories. Its [2026 update](https://metr.org/blog/2026-02-24-uplift-update/) warns that developers and tasks willing to forgo AI can become unrepresentative. Neither number predicts a 2027 workday. [Anthropic's skill study](https://www.anthropic.com/research/AI-assistance-coding-skills) reports a 17-point gap using rounded scores. The [revised paper](https://arxiv.org/pdf/2601.20245v3#page=9) gives 15.4 percentage points on an unfamiliar library and no statistically significant speed advantage. This particularly challenges an AI-only learning plan.

Use AI for every build. Before opening the resulting explanation, predict a failure. The next day reconstruct the flow from memory and fix one seeded defect without coaching. Record accepted tasks, review minutes, rework within seven days and correct explanations. Compare paired tasks of similar risk, alternate the order of methods and keep the model version fixed. Include abandoned runs. A small personal series guides decisions and cannot establish a population effect.

## Which graph and why?

- A **workflow graph** encodes legal transitions, retries, checkpoints and approvals. First implement a small state machine. Simulate a crash after a side effect but before acknowledgment. Replay must avoid duplicate effects.
- A **code graph** relates symbols, imports, calls and tests. For a proposed change, compare predicted impacted files with actual changed files and a human assessment. Runtime dispatch and configuration can evade static edges.
- A **knowledge graph** represents entities, relations, dates and provenance. Use it for multi-hop questions or evolving facts. [GraphRAG](https://www.microsoft.com/en-us/research/publication/from-local-to-global-a-graph-rag-approach-to-query-focused-summarization/) addresses global summarization over a collection. Its gains need not transfer to exact lookup. Compare against keyword and hybrid retrieval with [chunk context](https://www.anthropic.com/research/contextual-retrieval).
- A **multi-agent system** delegates choices to multiple model loops. A workflow with several deterministic steps does not require it. Add an independent verifier or parallel readers only when the single-agent trace reveals a recurring gap.

The [SOPHIA targeted run](https://github.com/yash-phoenix79/sophia/blob/main/evals/m2-targeted-results.md) is a useful caution. Across 18 synthetic answers the core scores were 23/24, 24/24 and 23/24. Only the arm given hand-selected documents recovered all 12 document facts. That supports testing access to evidence. It cannot establish a superior retrieval algorithm. Next freeze corpus and queries, label relevant documents, include stale, contradictory and unanswerable cases, then compare keyword, hybrid and graph retrieval with identical generation settings. Track recall at five, supported claims, correct abstentions, latency and cost. Inspect every regression by question type.

## Engineering practice with gates

| Exercise | Evidence to produce | Decision |
|---|---|---|
| One bounded tool call | Typed input/output, evidence IDs, read-only credentials, rejection of malformed input and adversarial document instructions | Block any unauthorized action regardless of average quality |
| Evaluation harness | Freeze 20 cases, reserve five unseen, repeat each three times, report raw counts for first try and all three correct | Preserve failed traces and add a regression case before changing prompts |
| Reliability | Inject timeout, duplicate delivery, process restart and cancellation. Store request ID, state, model and prompt version, tool result and elapsed time with secrets removed | Require zero duplicate effects in the suite. Stop on budget exhaustion |
| Serving | Sweep concurrency 1, 4 and 16 on the same workload. Separate queue time, time to first token, generation speed, tail latency, retries and total spend per accepted task | Try caching or routing only after profiling. Count failed attempts in cost. Never share private cache entries across users |
| Factory | From a clean checkout, issue to proposed patch, isolated checks, withheld scenario, human verdict, rollback rehearsal | Automate one repeated bottleneck after three real uses. Retire machinery if it increases review time |
| User value | Observe one person completing the original task. Ask what they used before and whether they return unprompted | If nobody returns, investigate the problem before expanding infrastructure |

These are suggested experiments. Five held-out cases are a smoke test. Rotate them after inspecting failures and expand the set before relying on small differences. Keep employer data, code and credentials out of personal projects.

## Project atlas · includes specifications

Use this as a lookup index, not a syllabus or popularity ranking. Links point to project sources, with no claim of independent production testing. Pick one per demonstrated need.

- Factory and coordination — [symphony](https://github.com/openai/symphony), [plugins](https://github.com/cursor/plugins), [how](https://github.com/poteto/how), [attractor](https://github.com/strongdm/attractor), [superpowers](https://github.com/obra/superpowers), [gastown](https://github.com/steveyegge/gastown), [goose](https://github.com/block/goose), [OpenHands](https://github.com/OpenHands/OpenHands), [spec-kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec). Compare who owns task state, which check decides completion and how work is isolated.
- Coding interfaces — [aider](https://github.com/Aider-AI/aider), [codex](https://github.com/openai/codex), [claude-code](https://github.com/anthropics/claude-code), [gemini-cli](https://github.com/google-gemini/gemini-cli), [opencode](https://github.com/anomalyco/opencode), [t3code](https://github.com/pingdotgg/t3code). Inspect diffs, tool permission boundaries and noninteractive execution.
- Retrieval and memory — [graphrag](https://github.com/microsoft/graphrag), [pgvector](https://github.com/pgvector/pgvector), [qdrant](https://github.com/qdrant/qdrant), [weaviate](https://github.com/weaviate/weaviate), [chroma](https://github.com/chroma-core/chroma), [graphiti](https://github.com/getzep/graphiti), [mem0](https://github.com/mem0ai/mem0), [llama_index](https://github.com/run-llama/llama_index), [haystack](https://github.com/deepset-ai/haystack). Compare indexing cost, deletion, provenance, temporal updates and tenant filtering.
- Workflow and action — [langgraph](https://github.com/langchain-ai/langgraph), [temporal](https://github.com/temporalio/temporal), [python-sdk](https://github.com/modelcontextprotocol/python-sdk), [openai-agents-python](https://github.com/openai/openai-agents-python), [autogen](https://github.com/microsoft/autogen), [adk-python](https://github.com/google/adk-python), [pydantic-ai](https://github.com/pydantic/pydantic-ai), [browser-use](https://github.com/browser-use/browser-use), [E2B](https://github.com/E2B-dev/E2B), [smolagents](https://github.com/huggingface/smolagents). Distinguish durable execution from model loops, protocol adapters and isolation.
- Evals and observability — [promptfoo](https://github.com/promptfoo/promptfoo), [evals](https://github.com/openai/evals), [langfuse](https://github.com/langfuse/langfuse), [phoenix](https://github.com/Arize-ai/phoenix), [opentelemetry-python](https://github.com/open-telemetry/opentelemetry-python), [SWE-bench](https://github.com/SWE-bench/SWE-bench). Can a failed trace become a replayable case?
- Serving and training — [vllm](https://github.com/vllm-project/vllm), [sglang](https://github.com/sgl-project/sglang), [llama.cpp](https://github.com/ggml-org/llama.cpp), [ollama](https://github.com/ollama/ollama), [litellm](https://github.com/BerriAI/litellm), [transformers](https://github.com/huggingface/transformers), [ray](https://github.com/ray-project/ray), [nanoGPT](https://github.com/karpathy/nanoGPT), [llm.c](https://github.com/karpathy/llm.c). Compare model loading, scheduling, memory management, gateway accounting and implementation complexity.
- Small experiments — [llm](https://github.com/simonw/llm), [aichat](https://github.com/sigoden/aichat), [autoresearch](https://github.com/karpathy/autoresearch). Look for a short loop with a measurable target.

## Research register

The following are primary papers grouped by question, including historical techniques. Consult when a measured failure makes a paper relevant. The links are reading leads, not replications.

### Model behaviour

Does adding examples, test-time compute or tuning solve a specific observed failure?

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)
- [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/abs/2402.03300)
- [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/abs/2408.03314)
- [Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context](https://arxiv.org/abs/2403.05530)
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314)

### Evidence and context

Measure retrieval independently from answer quality. Move the decisive passage around the context window.

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Improving language models by retrieving from trillions of tokens](https://arxiv.org/abs/2112.04426)
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
- [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130)
- [Searching for Best Practices in Retrieval-Augmented Generation](https://arxiv.org/abs/2407.01219)
- [Ragas: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217)

### Agents and tools

Can a better tool interface beat a second agent under the same budget?

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761)
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601)
- [More Agents Is All You Need](https://arxiv.org/abs/2402.05120)
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793)
- [$τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045)

### Serving

Separate memory bandwidth, KV cache pressure and time waiting in a queue before buying capacity.

- [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
- [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135)

### Work and evaluation

What does the benchmark leave out about maintenance, deployment and reviewing a change?

- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770)
- [The Impact of AI on Developer Productivity: Evidence from GitHub Copilot](https://arxiv.org/abs/2302.06590)
- [SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?](https://arxiv.org/abs/2502.12115)
- [SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?](https://arxiv.org/abs/2509.16941)

## Monthly challenge on request after the last-working-day reminder

Choose one newly published production account, one contrary result and one failing local trace. Record the old assumption, new evidence, whether it applies to this workload and exactly one experiment or retirement decision. A new framework release on its own changes nothing.

