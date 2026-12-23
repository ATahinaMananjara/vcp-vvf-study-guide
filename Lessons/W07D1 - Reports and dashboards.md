---
course: VCP-VVF
session: 31
week: 7
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]] · [[W06D5 - Content packs and dashboards|← Previous]] · [[W07D2 - Policies and thresholds|Next →]]

# Reports and dashboards

Week 7 · Day 1 · 60 minutes · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose a scheduled report or interactive dashboard for the intended audience.

**When should you build a report instead of a dashboard?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D3 - Correlate metrics and logs|Correlate metrics and logs]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W07D1 - Reports and dashboards.excalidraw|Open the W07D1 Excalidraw canvas]]
> Connect the selector to its receiving widgets. Label the data source for the report. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Design a weekly peak CPU report and one interactive chart from the same VM set. Change the selected cluster and describe which output should refresh.

- [ ] Design a VM list with seven-day peak CPU and mean memory use. Add a cluster filter, preview, and draft a weekly report schedule.

- [ ] Create a cluster selector, dependent VM list and CPU trend. Define interactions and share with a read-only group. Change the selection to check scope.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q87|Q87]], [[Practice bank#Q88|Q88]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why include peak alongside average?

> [!success]- Reveal after answering
> Short saturation periods can disappear in a mean.

Why does a chart stay on the original cluster?

> [!success]- Reveal after answering
> Check its input interaction and any fixed object configuration.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
