# Engineering Inspiration & Useful Repositories

A curated collection of projects, tools, patterns, and builders worth studying or borrowing ideas from. The goal is not to collect links endlessly; it is to extract useful ideas and turn them into shipped work.

## Repositories and projects

### Flatpack — local-first, AI-editable personal tools
- **Project:** [Flatpack](https://github.com/ConceptPending/flatpack)
- **Original page:** https://sael.net/flatpack/#lack-coffee
- **Why it is useful:** Flatpack describes a format for small, single-file HTML tools that can run locally without a backend, build step, package installation, or network calls by default. Its stable structure is designed so a person or coding agent can inspect and safely edit the tool later.
- **Ideas worth borrowing:**
  - Build tiny, useful tools before committing to a full application.
  - Prefer local-first and low-dependency designs for personal utilities.
  - Keep purpose, inputs, outputs, constraints, and editing instructions close to the implementation.
  - Make small tools easy to inspect, test, export, and evolve.
- **Potential use in my work:** Prototype personal dashboards, calculators, trackers, and one-off workflow tools quickly. Promote a prototype into a full application only when persistence, collaboration, security, or scale genuinely requires it.
- **How to evaluate it:** Read the specification and examples, build one small utility, then assess portability, maintainability, accessibility, and whether its constraints fit the use case.
- **Status:** Worth exploring; not yet adopted as a standard.

## Supplementary learning resources

### LearnDL — deep learning intuition
- **Resource:** [Learn DL](https://www.learndl.org/learn)
- **Decision (2026-12-31):** Keep as a P1 supplementary reference for AI engineering, not a new curriculum.
- **Use:** Visual explanations of neural networks, backpropagation, gradient descent, attention, transformers, pretraining and retrieval/tool use. Prioritize fundamentals and NLP when relevant to the active FORGE topic.
- **Time budget:** One optional 20-minute exploration within existing learning time; no separate assignments or requirement to complete the course. Deprioritize computer vision and audio unless a concrete need arises.
- **Evidence:** Course index inspected on 2026-12-31; individual lessons and exercises have not been comprehensively reviewed. Keep the existing primary AI engineering resource and Mission 31 priorities unchanged.

### AI systems and tool discovery — approved references (2026-12-31)

All three are owner-approved supplementary resources for selective reading and later inbox review; not new curriculum tracks, installation approvals, or new projects.

| Resource | Use | Disposition |
|---|---|---|
| [Letta — Studying Swarm Architectures](https://www.letta.com/blog/studying-swarm-architectures/) | Compare peer messaging, central delegation and code-driven workflows; measure quality, coordination overhead and cost | Priority technical reading (about 20 minutes). Two reported long-horizon benchmark tasks; results are not universal or independently reproduced here. |
| [Agently](https://agently.dev/) | Product inspiration for a decision inbox, shared knowledge, scheduled work and human approvals | Keep as a product design reference. No subscription, connection of private accounts, or verified security/runtime claim. |
| [Periodic Table of AI 2027](https://table.astrabook.dev/) | Discovery index of 118 advertised repositories, skills and plugins; use to find relevant upstream options against real needs | Keep as a useful on-demand catalog, including for the future inbox audit. Most entries require an X follow per the site. Do not follow accounts or execute install commands automatically; verify upstream identity, license, permissions, dependencies and operating cost first. |

Existing FORGE practice and primary resources remain unchanged. Source pages screened on 2026-12-31; no independent benchmark, full tool audit or implementation undertaken.

## How to use this collection

For every entry, capture:
1. **What it does** — in one or two sentences.
2. **What is worth learning or borrowing** — a concrete pattern, not just admiration.
3. **A small experiment** — something that can be built or tested in a few hours.
4. **Outcome** — keep, adapt, or discard, with a short reason.

Prefer a small number of useful experiments over an ever-growing bookmark list. Do not adopt a tool just because it is popular.
