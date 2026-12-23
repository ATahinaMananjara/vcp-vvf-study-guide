---
course: VCP-VVF
session: 30
week: 6
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week 6]] · [[W06D4 - Explore Logs|← Previous]] · [[W07D1 - Reports and dashboards|Next →]]

# Content packs and dashboards

Week 6 · Day 5 · 60 minutes · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Distinguish missing ingestion, missing field extraction and insufficient viewer access.

**How do you turn a useful search into a shared tool?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D4 - Explore Logs|Explore Logs]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W06D5 - Content packs and dashboards.excalidraw|Open the W06D5 Excalidraw canvas]]
> Sketch the dashboard and label the source query for each widget. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Design a dashboard pairing a failed-login trend with a host ranking. Mark which fields must exist and how you would check viewer permissions.

- [ ] Build a dashboard from the previous query with a time chart and host table. Specify a viewer group and check whether viewers can see underlying data.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q85|Q85]], [[Practice bank#Q86|Q86]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why might an administrator see events while a viewer sees none?

> [!success]- Reveal after answering
> Sharing the layout may leave source or dataset permissions restricted.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
