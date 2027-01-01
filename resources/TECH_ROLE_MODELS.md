# Tech Role Models

People whose work I want to study as I grow into a stronger software engineer and builder. This is an inspiration list, not an expectation to copy their careers or personalities.

## People to follow and learn from

- **[Hassan El Mghari (@nutlope)](https://x.com/nutlope)** — Study open-source AI apps, rapid product experiments, developer experience, design quality, and how small projects are shipped and shared.
- **[Tanay Kothari](https://www.google.com/search?q=Tanay+Kothari+software+engineer)** — Study his technical work, building approach, and career decisions. Add primary links to specific projects or talks as I identify the ones most relevant to me.
- **[Lauren Tan](https://www.google.com/search?q=Lauren+Tan+software+engineer)** — Study her engineering work, technical communication, and approach to building.
- **[Harkirat Singh](https://www.google.com/search?q=Harkirat+Singh+software+engineer)** — Study his teaching, practical project-building, and ability to help developers learn by doing.
- **[Khushi Panwar (@smilewithkhushi)](https://x.com/smilewithkhushi)** — Study her blend of developer advocacy, technical education, content creation, and community/ecosystem building across Web3, AI, and developer tools. Focus on how she makes complex technology approachable and helps developers discover and adopt products. Treat public profile claims as self-reported unless independently verified.

- **[Jason Wei](https://www.jasonwei.net/)** — Owner-added reference (2026-12-31): study AI research, model capabilities, reasoning, experimental judgment and technical writing through his published work. Select specific primary articles or papers when relevant; no article-level review or endorsement yet.


- **[Zachary Huang](https://www.youtube.com/@ZacharyLLM)** — Owner-added reference; AI systems, LLM fundamentals and agent engineering. Start with [LLM pre-training](https://www.youtube.com/watch?v=qLEBXkHb_w4); written reference: [Substack](https://zacharyhuang.substack.com/) (linked in channel profile; individual posts not checked).

- **[Yash Bavadiya / xevrion (@xevrion_the1)](https://x.com/xevrion_the1)** — Owner-added active builder and distribution reference (2027-01-01). [GitHub](https://github.com/xevrion) links to the same X handle and [personal site](https://xevrion.dev/); profile lists hatchzip (in-place archive extraction), breakscale (system design simulation), gyotaku (screenshot search), and other shipped projects. Study how he selects painful problems, builds useful products, launches publicly, collects user feedback, and turns attention into adoption or sales. Founder reports sales activity; actual revenue/sales are unverified, and reach/stars are not evidence of paid conversion. Review relevant public launch posts and concrete artifacts in the existing weekend FORGE/MERCATOR reading/review allocation; extract one applicable distribution or product lesson, not an extra feed-scrolling habit. Prefer breakscale for systems learning and a launch case study for product judgment. No new schedule, subscriptions, or project commitments.

## Engineering reading shortlist (2026-12-31)

Candidate primary resources for the existing weekly reading rotation, not additional courses or verified mastery. Source titles/links screened in web results on 2026-12-31; recommendations reflect topical fit, not a comprehensive technical or empirical audit. No new study hours or projects.

### Backend and distributed systems

| Author | Main reading surface | First selection | Capability |
|---|---|---|---|
| Martin Kleppmann | [Blog](https://martin.kleppmann.com/) | [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) | Distributed correctness, consistency |
| Marc Brooker | [Blog](https://brooker.co.za/blog/) | [What Is Backoff For?](https://www.brooker.co.za/blog/2022/08/11/backoff.html) | Reliability, retries, overload |
| Martin Fowler | [Site](https://martinfowler.com/) | [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html) | Architecture and design judgment |
| Umesh Joshi | [Patterns of Distributed Systems](https://martinfowler.com/books/patterns-distributed.html) | Same pattern collection | Distributed primitives |
| Julia Evans | [Blog](https://jvns.ca/blog/) | [DNS propagation is actually caches expiring](https://jvns.ca/blog/2021/12/06/dns-doesn-t-propagate/) | Debugging, networking, Linux |
| Brendan Gregg | [Blog](https://www.brendangregg.com/blog/) | [The USE Method](https://www.brendangregg.com/usemethod.html) | Systems performance |
| Vlad Mihalcea | [Blog](https://vladmihalcea.com/) | [Optimistic vs. Pessimistic Locking](https://vladmihalcea.com/optimistic-vs-pessimistic-locking/) | Java persistence, transactions |
| Chris Richardson | [Microservices.io](https://microservices.io/) | [Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox) | Messaging, consistency, sagas |
| Cindy Sridharan | [Writing](https://copyconstruct.medium.com/) | [Testing Microservices, the Sane Way](https://copyconstruct.medium.com/testing-microservices-the-sane-way-9bb31d158c16) | Distributed testing, observability |
| Aleksey Shipilev | [Site](https://shipilev.net/) | [JVM Anatomy Quarks](https://shipilev.net/jvm/anatomy-quarks/) | JVM internals, performance |

### AI engineering

| Author | Main reading surface | First selection | Capability |
|---|---|---|---|
| Andrej Karpathy | [Blog](https://karpathy.ai/blog/) | [Reproduce GPT-2](https://www.youtube.com/watch?v=l8pRSuU81PU) | Model internals, first-principles implementation |
| Chip Huyen | [Blog](https://huyenchip.com/) | [Building LLM Applications for Production](https://huyenchip.com/2023/04/11/llm-engineering.html) | Production AI architecture |
| Eugene Yan | [Blog](https://eugeneyan.com/) | [Patterns for Building LLM-Based Systems](https://eugeneyan.com/writing/llm-patterns/) | Practical ML and retrieval systems |
| Hamel Husain | [Blog](https://hamel.dev/blog/) | [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/index.html) | Evaluations and error analysis |
| Shreya Shankar | [Blog](https://www.sh-reya.com/blog) | Select a relevant eval/data-quality article from the index | Research and data-driven evaluation |
| Simon Willison | [Blog](https://simonwillison.net/) | [Lethal Trifecta talk](https://simonwillison.net/2025/Aug/9/bay-area-ai/) | AI tooling, prompt injection, agent security |
| Lilian Weng | [Lil'Log](https://lilianweng.github.io/posts/) | LLM Powered Autonomous Agents (in index) | Agent research, planning, memory |
| Jason Wei | [Blog](https://www.jasonwei.net/blog) | [Research I Enjoy](https://www.jasonwei.net/blog/research-i-enjoy) | Research judgment |
| Zachary Huang | [Channel](https://www.youtube.com/@ZacharyLLM) | [LLM pre-training](https://www.youtube.com/watch?v=qLEBXkHb_w4) | Intuitive model/agent foundations |

Suggested default 4-week rotation: Brooker (reliability), Kleppmann or Richardson (correctness), Mihalcea or Evans (practical foundations), and Husain/Yan/Huyen (applied AI). Use excerpts of long-form materials in the existing reading budget and continue only if useful. Other authors stay available for just-in-time retrieval; do not subscribe to all or impose additional assignments. Verify the chosen primary article at delivery time.

## What to learn from them

Focus on repeatable practices rather than status or online activity:

- Build and ship real projects.
- Learn by reading code and reproducing useful ideas.
- Develop strong product taste and care about the user experience.
- Explain technical ideas clearly.
- Share work, get feedback, and iterate.
- Build fundamentals alongside speed.
- Keep a record of lessons that translate into my own work.

## Weekly reading and monthly review

Once each week, use an existing Saturday morning FORGE reading/review window (or another available weekend window) for one article from the owner-added people or the engineering reading shortlist above. Rotate authors based on relevance to the current career or engineering bottleneck; use their primary blogs, papers or technical writing. Aim for 15–20 minutes within the existing discretionary learning budget, not an additional fixed routine. On-call, recovery and unfinished priority work take precedence; no catch-up debt.

Record in the existing learning log only: author, article title and URL, one useful principle, one limitation or counterpoint, and one way to apply it. Mark reading/application as complete only when confirmed. Do not require a new project or experiment each week.

Once a month, select one particularly relevant artifact (repository, talk, article or product) for deeper review. If justified by a real need, apply one small experiment in existing practice and reflect on the evidence. New blogs can be added here as owner-supplied references without replacing the primary curriculum.

The goal is to become a capable engineer with my own judgment, not to imitate someone else's identity.
