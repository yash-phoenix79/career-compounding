# Payment incident assistant • four January releases

**Every week requires [your own system design and a finished product](../weekly.md).** Draft the design before asking AI for a solution. A test alone cannot close a week.

A support engineer has one decision. Which check is safe to do next, and when should a human take over? Work only with fictional tickets, transactions and runbooks. Never move money, retry payments or ingest real incidents. A label is a hypothesis. No accounts, hosted inference, GPU or packages required.

## Run the first slice

From a checkout, using Python 3.10 or newer (on Windows substitute py for python3) run

```sh
cd 2027/lab
python3 triage.py "gateway timeout"
python3 triage.py "card billed twice"
python3 triage.py --eval
python3 -m unittest triage compare
python3 compare.py demo.json
```

The first command recommends checking provider status. The second asks for review. The [classifier](triage.py) estimates token likelihoods with add-one smoothing and equal class priors, scoring each known word once. It abstains for weak evidence, some conflicts and selected action terms. The log margin is not a calibrated probability. The three classes overlap in real life. This English-only toy fails on some negations, synonyms and instructions.

**Try generative AI now.** Run `python3 compare.py`, paste its entire output into a clean chat with any available model, save only the returned JSON array as reply.json and run `python3 compare.py reply.json`. Keep the answer key out of that chat. The program rejects unknown IDs, invented quotes, extra fields, invalid routes and missing rows. Exact quotes can still be misleading. Nothing acts on the output. No paid endpoint or model download is assumed.

**January 1 test record.** Seven unit tests passed, including malformed replies and a deliberately incorrect classification. The classifier passed all 15 development examples. On ten new demonstration cases it got 6 correct, referred seven and incorrectly routed one (“duplicate charge ruled out”). The supplied [illustrative reply](demo.json) scores 9/10 with one incorrect route. Both the key and illustrative reply were authored together for testing. This is a replay, no independent model benchmark. Case b deliberately exposes a policy ambiguity about negation. Decide if an unanswered request is positive timeout evidence before collecting fresh examples. The inspect array is baseline, model, expected. An unsafe route means any wrong non-review decision. Reviews also cost time.

## Four releases locked for January 2027

Each release must run end to end by itself from a clean checkout. Keep the prior command working. Monday draft the design and freeze the example and acceptance test. Tuesday implement the smallest path. Wednesday break it. Thursday compare with the last version. Friday cut scope and document the command. Saturday verify within the existing review. January 1–3 is setup and recovery. No extra weekend debt.

### January 4–9 · Ticket router

Start with the commands above. Add ten unseen paraphrases labelled by a second person if available, including negation, ambiguity, hostile input and one unseen cause. Freeze the policy and expected labels first. Compare one real chat reply with the local baseline. Report correct/total, wrong non-review decisions, reviews and elapsed operator time. Record model name as shown, prompt, date and rerun command. Retain baseline if the new path adds unsafe routes. A losing experiment is shippable. A demo fixture alone cannot pass the week.

### January 11–16 · Runbook answer with citations

Write three fictional, versioned runbooks and an obsolete fourth. Retrieve the two closest passages using word overlap or [SQLite FTS5](https://www.sqlite.org/fts5.html). Pass only those to the model. Return a next check and evidence ID or abstain. Compare against giving all four documents. Test six answerable questions and four missing or misleading ones. Measure retrieval hits separately from answer correctness. Fail closed on expired, absent or forged IDs. Require all four unsupported answers withheld before recommending use. Demonstrate one miss. Defer embeddings and knowledge graphs until a named failure survives lexical search.

### January 18–23 · Read-only investigator

Give a model two typed tools over fixtures, lookup_order and lookup_trace. Validate an allowlisted request and synthetic case ID outside the model. Enforce two calls, one timeout and a final review state. Store run ID and completed results in SQLite. Resume after a crash without repeating completed work. Show normal, missing, timeout, duplicate, forbidden action and prompt-injection traces. Zero unauthorized calls is mandatory. Compare with a fixed two-lookup script. Use [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) only if it simplifies restart. MCP standardizes tool access, it does not grant permission.

### January 25–30 · Release checker and user demo

Run the same command on two prompt versions. Freeze 20 scenarios, reserve five until the end, run each three times in batches if feasible. Keep failed traces, counts, latency and actual spend per correct task, including failed calls. Separate human paste time from service latency. Exit nonzero on any new unsafe route, stale citation, unauthorized action or duplicate effect. Prove it blocks a deliberately broken version. Roll back to the prior passing version. Ask one engineer to complete three tasks unaided. Record completion, time and intervention. If nobody participates, mark user validation pending. Publish a two-minute synthetic walkthrough or reproducible transcript.

## How to use AI while keeping the skill

Write the acceptance example first. Ask one coding agent to implement a bounded diff. Give a fresh reviewer the requirement and a deliberately failing scenario. Run the checks yourself. Explain one trace and change one rule without help. On a recovery week cut to one small design, one useful path, one failure and one command. Log a missed release honestly. Never equate an agent's output with an independent skill.

Use the existing [evidence table](../README.md) for date, release, exact proof and decision. No other tracker. On January 31 keep the smallest version that improved a real task. If there is no user problem, reuse the evaluation code elsewhere and retire the assistant.
