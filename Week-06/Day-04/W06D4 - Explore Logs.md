---
course: VCP-VVF
session: 29
week: 6
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Explore Logs

Week 6 · Day 4 · 20 min lesson + 40 min practice · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Narrow a log query without losing the affected hosts.

**How do you find a handful of events in thousands of messages?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D3 - Correlate metrics and logs|Correlate metrics and logs]].

## 15 min · Learn

### What the terms mean

A query describes what to retrieve. A time range narrows when, a source filter narrows where, and a text match narrows what happened. A parsed field has a consistent name you can filter or group by.

### How it works

Filtering removes events that fail a condition. Grouping collects the remaining events by a shared value. Counting events per host answers which machines logged the most failures. Counting unique usernames answers a different question.

Start with a known event and confirm its source and time. Add one filter at a time. If the event disappears, inspect the last filter and compare the raw message with its extracted fields.

### Where you use it

A service retries the same login 30 times from one host. The report can show 30 failures involving just one account. State which count you are reporting and why.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Explore Logs

Narrow a query by time and source before filtering message text. Grouping by host distinguishes isolated from widespread incidents.

#### Decision guide

- Start with a time window and authentication failure filter across hosts.

- Group by source before narrowing to a single host.

- Inspect an original event to confirm the parsed field and avoid counting retries as distinct users.

## Continue

**[[W06D4 - Practice|Open today’s practice →]]** · [[W06D4 - Explore Logs.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
