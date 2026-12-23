---
course: VCP-VVF
session: 29
hours: 3
week: 6
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Explore Logs

Week 6 · Day 4 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W06D3 - Correlate metrics and logs]], [[W06D1 - Analytics architecture]], [[W05D2 - Identity and authorization]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Narrow a log query without losing the affected hosts.

**How do you find a handful of events in thousands of messages?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D3 - Correlate metrics and logs|Correlate metrics and logs]].

## 30 min · Learn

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

## 20 min · Reference diagram

Search first for a known event to confirm access. A filter narrows records. Aggregation counts them by selected dimensions. Count distinct users separately from event volume. Time window boundaries can change which retries are included.

```mermaid
flowchart TD
    N0["Time range"] --> N1["Source filter"] --> N2["Parsed field"] --> N3["Group count"]
    N4["Raw event"] --> N5["Parser"] --> N2["Parsed field"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W06D4 - Explore Logs.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Viewing Logs, Queries and Fields](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/log-analysis/the-analyze-page.html) · [[Blueprint evidence map]]

## Continue

**[[W06D4 - Practice|Open today’s practice →]]** · [[W06D4 - Explore Logs.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
