---
course: VCP-VVF
session: 32
week: 7
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]]

# Policies and thresholds

Week 7 · Day 2 · 20 min lesson + 40 min practice · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Distinguish symptom detection, alert creation and notification delivery.

**How does a measurement turn into an alert?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D3 - Correlate metrics and logs|Correlate metrics and logs]].

## 15 min · Learn

### What the terms mean

A threshold is a boundary used to evaluate a metric. A symptom is an observed condition, such as a value staying above a threshold. An alert combines symptoms to describe a problem. A recommendation suggests a response.

### How it works

A policy controls which monitoring rules apply to a group. A static threshold uses a fixed value. A dynamic threshold learns an expected range from historical behavior. A duration requirement can filter out brief spikes.

A notification sends an alert to a destination. The alert can exist even if no notification rule matches. Recovery criteria determine when the condition has cleared. Check each stage of the chain separately.

### Where you use it

A backup drives CPU to 85 percent for five minutes every night. Compare that with 85 percent for an hour during a quiet morning. Decide whether a fixed safety boundary, unusual behavior or sustained demand matters most.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Policies and alerts

A symptom expresses a condition. An alert combines symptoms and recommendations. Policies determine effective settings. Notification rules route alerts.

#### Decision guide

- Policies assign monitoring behavior to groups.

- Symptoms express observed conditions, alerts combine symptoms and recommendations suggest responses.

- Dynamic thresholds learn normal variation, useful when a predictable nightly batch triggers fixed-limit noise.

- Keep hard limits for absolute constraints.

## Continue

**[[W07D2 - Practice|Open today’s practice →]]** · [[W07D2 - Policies and thresholds.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
