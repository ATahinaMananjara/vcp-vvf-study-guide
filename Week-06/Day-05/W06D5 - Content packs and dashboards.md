---
course: VCP-VVF
session: 30
hours: 3
week: 6
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]]

# Content packs and dashboards

Week 6 · Day 5 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W06D4 - Explore Logs]], [[W06D2 - Centralized logs]], [[W05D3 - Licensing and appliance protection]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Distinguish missing ingestion, missing field extraction and insufficient viewer access.

**How do you turn a useful search into a shared tool?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D4 - Explore Logs|Explore Logs]].

## 30 min · Learn

### What the terms mean

A saved query stores search instructions so you can run them again on new events. A widget turns the results into a number, chart or table. A dashboard places several widgets together for a particular audience.

### How it works

A content pack supplies reusable knowledge for a product’s messages. It can extract fields and supply queries and visualizations. A receiver must already be getting suitable messages before those definitions can produce useful results.

Dashboard sharing gives viewers access to a layout. Their data permissions still affect which events they can see. A widget may also inherit a dashboard time range that excludes the events you found earlier.

### Where you use it

Build a trend showing when failures rise and a table showing which hosts account for them. If a colleague sees an empty table, compare time range, data access and field extraction before changing the source.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Share log dashboards

Saved queries supply dashboard widgets. A count trend shows timing while a grouped table identifies noisy sources.

#### Decision guide

- A Logs content pack supplies product-specific parsing or extracted fields, saved queries, dashboards and sometimes alerts.

- It helps interpret incoming events.

- Forwarding must still be configured separately.

## 20 min · Reference diagram

A useful log dashboard lets a viewer move from a change in volume to the events behind it. A content pack may supply parsing, queries and displays. An empty widget can mean missing input, a changed schema or insufficient visibility.

```mermaid
flowchart TD
    N0["Raw message"] --> N1["Content pack"] --> N2["Extracted fields"] --> N3["Widget"]
    N4["Viewer permissions"] --> N5["Visible results"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W06D5 - Content packs and dashboards.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Dashboards in VCF Operations](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/dashboards-and-widgets/using-dashboards.html) · [Configuring and Analyzing Logs](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/log-analysis.html) · [[Blueprint evidence map]]

## Continue

**[[W06D5 - Practice|Open today’s practice →]]** · [[W06D5 - Content packs and dashboards.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
