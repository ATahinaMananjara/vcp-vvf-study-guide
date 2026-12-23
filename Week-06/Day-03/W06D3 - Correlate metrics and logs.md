---
course: VCP-VVF
session: 28
hours: 3
week: 6
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Correlate metrics and logs

Week 6 · Day 3 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W06D2 - Centralized logs]], [[W05D5 - Host configuration and lifecycle]], [[W05D1 - VVF deployment]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose the evidence that establishes event order across systems.

**What evidence explains a slow website?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D2 - Centralized logs|Centralized logs]].

## 30 min · Learn

### What the terms mean

A metric is a numerical measurement sampled over time, such as CPU utilization. A property describes an object, such as its configured CPU count. A log records an event, such as the start of a backup. These answer different questions about the same incident.

### How it works

A performance chart groups samples into time intervals. Averages can hide short peaks. Match the object identifier, clock, time zone and sample interval before linking a message to a spike. Different machines can share similar display names.

Correlation means observations vary together. To evaluate a cause, look for the suspected event before the effect and compare against another interval or unaffected machine. A simultaneous event is a lead to investigate.

### Where you use it

The website slowed at 14:05. CPU peaked at 14:04 and a backup began at 14:15. Check clock alignment first. If the times agree, that backup started too late to explain the initial slowdown.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Integrate components

Inventory collection and log forwarding have separate configurations. Successful metrics collection alone cannot establish log delivery.

#### Choose evidence

A metric varies over time, a property describes an object, and a log records an event. Correlate by object and time zone.

#### Decision guide

- Use vSphere Client performance charts for historical CPU, memory, disk and network trends.

- In Operations identify the affected object and spike window, then search integrated Logs by source and time.

- Application messages require collection from the guest or application.

## 20 min · Reference diagram

A performance metric is a sample. A property identifies the object or its configuration. An event records a transition. Aggregation intervals and time zones affect the apparent order. A shared timestamp supports investigation without proving causality.

```mermaid
flowchart TD
    N0["VM property"] --> N1["Object identity"] --> N2["Time window"]
    N3["Metrics"] --> N2["Time window"] --> N4["Log events"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W06D3 - Correlate metrics and logs.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Viewing Metrics and Properties](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/metric-property-and-alert-definitions.html) · [Troubleshooting Log Analysis and Log Collection](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/log-analysis/troubleshooting-log-analysis.html) · [[Blueprint evidence map]]

## Continue

**[[W06D3 - Practice|Open today’s practice →]]** · [[W06D3 - Correlate metrics and logs.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
