---
course: VCP-VVF
session: 28
week: 6
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]] · [[W06D2 - Centralized logs|← Previous]] · [[W06D4 - Explore Logs|Next →]]

# Correlate metrics and logs

Week 6 · Day 3 · 60 minutes · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose the evidence that establishes event order across systems.

**What evidence explains a slow website?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D2 - Centralized logs|Centralized logs]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W06D3 - Correlate metrics and logs.excalidraw|Open the W06D3 Excalidraw canvas]]
> Align a measurement spike and a log event on a common timeline. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Choose a CPU spike and compare its time zone with a log event. Record what the evidence proves and one alternative explanation.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q81|Q81]], [[Practice bank#Q82|Q82]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Metrics arrive but no logs appear. What should you inspect?

> [!success]- Reveal after answering
> Check forwarding, collector trust, destination reachability and the search time range.

Which evidence tells when a VM was restarted?

> [!success]- Reveal after answering
> A timestamped event or log entry. A drop in demand alone is ambiguous.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
