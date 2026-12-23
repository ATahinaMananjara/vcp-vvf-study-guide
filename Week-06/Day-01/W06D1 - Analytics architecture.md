---
course: VCP-VVF
session: 26
week: 6
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Analytics architecture

Week 6 · Day 1 · 20 min lesson + 40 min practice · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Use the scope of missing data to distinguish collector and analytics failures.

**How does a dashboard know what happened at another site?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W05D1 - VVF deployment|VVF deployment]].

## 15 min · Learn

### What the terms mean

Monitoring begins with a source such as vCenter. An adapter understands that source’s API. A collector periodically reads inventory and measurements. A cloud proxy lets collection happen close to remote endpoints and forwards observations to Operations.

### How it works

An analytics node processes collected data. A primary coordinates cluster functions. A replica supports availability of the primary role in an HA configuration. A data node adds processing and storage. These roles address different failure and capacity needs.

A collection interval is the time between samples. The newest timestamp tells you how fresh a chart is. A flat line might represent a stable machine, stale data or a display that has not refreshed.

### Where you use it

If every VM at one branch stops reporting at 10 AM while headquarters remains current, investigate the shared branch collector and route first. A problem spanning all sites suggests a different shared dependency.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Collection architecture

Operations analytics nodes process data. A primary replica supports HA. Cloud proxies collect from endpoints near remote sites.

#### Decision guide

- A collector needs network reachability and credentials.

- A cloud proxy can collect near remote endpoints, while analytics nodes store and analyze observations.

- Distinguish loss of collection at one site from an analytics outage affecting all sites.

## Continue

**[[W06D1 - Practice|Open today’s practice →]]** · [[W06D1 - Analytics architecture.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
