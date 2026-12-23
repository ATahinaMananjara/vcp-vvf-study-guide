---
course: VCP-VVF
session: 31
hours: 3
week: 7
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]]

# Reports and dashboards

Week 7 · Day 1 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W06D5 - Content packs and dashboards]], [[W06D3 - Correlate metrics and logs]], [[W05D4 - Certificate trust]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose a scheduled report or interactive dashboard for the intended audience.

**When should you build a report instead of a dashboard?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D3 - Correlate metrics and logs|Correlate metrics and logs]].

## 30 min · Learn

### What the terms mean

A view defines which objects to examine and how to summarize their data. A report assembles views into an output for a particular audience. A dashboard supports exploration as the user changes selections.

### How it works

An aggregation reduces many samples to one result. An average describes a typical level over a period. A maximum preserves the largest observation. Both depend on the resolution of the underlying samples.

A dashboard interaction passes a selection from a source widget to a receiving widget. For example, selecting a cluster changes which VMs appear in the table. A report schedule instead controls when a fresh output is produced.

### Where you use it

A manager needs the same utilization summary every Monday. An engineer needs to click a busy cluster and find the affected VMs. Choose a delivery method for each and explain what the recipient can change.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Views and reports

A view defines object type, data, transformation and filters. A report template packages views for repeatable delivery.

#### Interactive dashboards

A dashboard can pass the selected object from a provider widget to a receiving chart. A report captures a fixed result.

#### Decision guide

- Choose a scheduled report for repeatable delivery and an interactive dashboard for exploration.

- A view supplies the object type, transformation and columns.

- A dashboard interaction passes a selected object to another widget.

## 20 min · Reference diagram

A list view defines rows, columns, units and aggregation. A template packages views for export. A dashboard uses widgets for exploration. A widget can use fixed input or receive selection from another widget. A scheduled report retains its configured scope.

```mermaid
flowchart TD
    N0["Object type"] --> N1["View"] --> N2["Report template"] --> N3["Schedule"]
    N4["Selector"] --> N5["Receiving widget"] --> N6["Trend"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W07D1 - Reports and dashboards.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Configuring Reports and Views](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/infrastructure-operations/reports-and-views.html) · [[Blueprint evidence map]]

## Continue

**[[W07D1 - Practice|Open today’s practice →]]** · [[W07D1 - Reports and dashboards.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
