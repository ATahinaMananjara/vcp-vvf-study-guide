---
course: VCP-VVF
session: 26
week: 6
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]] · [[W05D5 - Host configuration and lifecycle|← Previous]] · [[W06D2 - Centralized logs|Next →]]

# Analytics architecture

Week 6 · Day 1 · 60 minutes · Objectives 4.3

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

## 25 min · Lab

> [!example] [[W06D1 - Analytics architecture.excalidraw|Open the W06D1 Excalidraw canvas]]
> Draw a proxy in each site and highlight what stops reporting if one goes offline. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw two sites and one proxy per site. Mark which data stops arriving when one proxy goes offline and how you would confirm the scope.

- [ ] Sketch a small deployment and a redundant deployment. Add a remote vCenter account, collector assignment, credentials and trust checks.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q76|Q76]], [[Practice bank#Q77|Q77]], [[Practice bank#Q78|Q78]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Would adding a cloud proxy replace a failed analytics primary?

> [!success]- Reveal after answering
> No. Collection and analytics availability are separate concerns.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
