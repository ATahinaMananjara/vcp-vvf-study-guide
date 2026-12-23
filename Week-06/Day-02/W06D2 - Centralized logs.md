---
course: VCP-VVF
session: 27
hours: 3
week: 6
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Centralized logs

Week 6 · Day 2 · 3 hours · Objectives 4.3

> [!info] Lab setup
> ESXi 8 and VAMI for forwarding. A Logs appliance is needed for ingestion checks.

## 10 min · Recall and predict

From memory, revisit [[W06D1 - Analytics architecture]], [[W05D4 - Certificate trust]], [[W04D5 - VKS and VM Service]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Identify which source needs forwarding and where the logs should arrive.

**What is a log and why send it elsewhere?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D1 - Analytics architecture|Analytics architecture]].

## 30 min · Learn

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

## 20 min · Reference diagram

A log source produces an event, a forwarder transports it, an ingestion endpoint receives it and a cluster stores and indexes it. A primary and workers can share processing. A shared address can distribute incoming traffic. Retention constrains later searches.

```mermaid
flowchart TD
    N0["Host syslog"] --> N1["Ingestion address"] --> N2["Log nodes"] --> N3["Search"]
    N4["VAMI forwarding"] --> N1["Ingestion address"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W06D2 - Centralized logs.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Centralized Log Collection Architecture](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/log-analysis/centralized-log-collection-architecture.html) · [Configuring Log Sources](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/log-analysis/getting-started-with-log-analysis/configuring-log-sources.html) · [[Blueprint evidence map]]

## Continue

**[[W06D2 - Practice|Open today’s practice →]]** · [[W06D2 - Centralized logs.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
