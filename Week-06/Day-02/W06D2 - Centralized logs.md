---
course: VCP-VVF
session: 27
week: 6
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Centralized logs

Week 6 · Day 2 · 20 min lesson + 40 min practice · Objectives 4.3

> [!info] Lab setup
> ESXi 8 and VAMI for forwarding. A Logs appliance is needed for ingestion checks.

## 5 min · Start with a problem

> [!goal] Exam target
> Identify which source needs forwarding and where the logs should arrive.

**What is a log and why send it elsewhere?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D1 - Analytics architecture|Analytics architecture]].

## 15 min · Learn

### What the terms mean

A log is a sequence of messages describing events. A message often identifies a time, source and action. Syslog is a standard way to send such messages to a receiver. A host can keep a local copy while forwarding events elsewhere.

### How it works

Ingestion means accepting incoming messages. Parsing extracts fields from text. Indexing organizes events so searches can find them. Retention determines how long the stored events remain available. These stages explain why receipt and searchability can differ.

A cluster of log appliances can distribute work across nodes. A shared ingestion address lets sources use one destination while the load balancer selects an available receiver. Local logs on a failed host may be inaccessible during an incident.

### Where you use it

After a host restarts, search the central receiver for messages immediately before the outage. If only vCenter events appear, verify forwarding from the individual host.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Logs architecture

A Logs cluster has a primary and workers. An integrated load balancer can expose a shared ingestion endpoint. Forwarders send events to that endpoint.

#### Decision guide

- Configure a remote syslog destination for centralized retention and analysis.

- ESXi host forwarding and vCenter appliance forwarding are configured separately.

- Verify receipt using a recent event from each source.

- A working network connection alone does not prove ingestion.

## Continue

**[[W06D2 - Practice|Open today’s practice →]]** · [[W06D2 - Centralized logs.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
