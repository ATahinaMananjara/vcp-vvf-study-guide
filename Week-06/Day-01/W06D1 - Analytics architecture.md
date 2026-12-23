---
course: VCP-VVF
session: 26
hours: 3
week: 6
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Analytics architecture

Week 6 · Day 1 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W05D5 - Host configuration and lifecycle]], [[W05D3 - Licensing and appliance protection]], [[W04D4 - Supervisor readiness]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Use the scope of missing data to distinguish collector and analytics failures.

**How does a dashboard know what happened at another site?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W05D1 - VVF deployment|VVF deployment]].

## 30 min · Learn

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

## 20 min · Reference diagram

A collector retrieves data using an account and adapter. An analytics cluster stores and processes it. Primary, replica and data roles answer different availability and scale questions. A remote proxy places collection near the managed systems.

```mermaid
flowchart TD
    N0["vCenter adapter"] --> N1["Collector"] --> N2["Analytics cluster"] --> N3["Dashboard"]
    N4["Remote site"] --> N5["Cloud proxy"] --> N2["Analytics cluster"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W06D1 - Analytics architecture.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Collecting Data with Cloud Proxy in VCF Operations](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/fleet-management/collecting-data-with-cloud-proxies-in-vrealize-operations-cloud.html) · [[Blueprint evidence map]]

## Continue

**[[W06D1 - Practice|Open today’s practice →]]** · [[W06D1 - Analytics architecture.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
