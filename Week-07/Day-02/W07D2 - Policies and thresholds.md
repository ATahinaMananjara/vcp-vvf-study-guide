---
course: VCP-VVF
session: 32
hours: 3
week: 7
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]]

# Policies and thresholds

Week 7 · Day 2 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W07D1 - Reports and dashboards]], [[W06D4 - Explore Logs]], [[W05D5 - Host configuration and lifecycle]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Distinguish symptom detection, alert creation and notification delivery.

**How does a measurement turn into an alert?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D3 - Correlate metrics and logs|Correlate metrics and logs]].

## 30 min · Learn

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

## 20 min · Reference diagram

Define the metric, operator, threshold and persistence. A policy determines effective settings for a group. Notification rules route generated alerts. Distinguish a sample count from elapsed time and define a separate recovery condition.

```mermaid
flowchart TD
    N0["Metric"] --> N1["Symptom"] --> N2["Alert definition"] --> N3["Recommendation"]
    N2["Alert definition"] --> N4["Notification rule"] --> N5["Destination"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W07D2 - Policies and thresholds.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Alert Definitions in VCF Operations](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/configuring-alerts-and-actions/alert-definitions.html) · [Symptom Definitions in VCF Operations](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/configuring-alerts-and-actions/symptom-definitions.html) · [[Blueprint evidence map]]

## Continue

**[[W07D2 - Practice|Open today’s practice →]]** · [[W07D2 - Policies and thresholds.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
