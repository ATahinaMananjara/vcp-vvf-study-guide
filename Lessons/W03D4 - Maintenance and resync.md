---
course: VCP-VVF
session: 14
week: 3
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]] · [[W03D3 - Mirrors and parity|← Previous]] · [[W03D5 - Efficiency and capacity|Next →]]

# Maintenance and resync

Week 3 · Day 4 · 60 minutes · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Select the evacuation mode that meets the stated protection requirement.

**How can you take a storage host offline safely?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D3 - Mirrors and parity|Mirrors and parity]].

## 15 min · Learn

### What the terms mean

Maintenance mode prepares a host to stop serving workloads. Moving a VM’s running state takes care of compute. Its data may still have components on that host because vSAN distributes storage independently.

### How it works

Full data migration moves storage components elsewhere. Ensure accessibility moves only what is needed to keep objects reachable. No data migration leaves components in place, which can make data inaccessible if the remaining placement is insufficient.

Resynchronization copies missing or changed data to bring components up to date. It consumes bandwidth and capacity. A host leaving maintenance mode may return before every object has regained its protection.

### Where you use it

After a short repair, the website may respond normally while a replica catches up. Check remaining resync work and policy compliance before taking down another host.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Maintenance choices

Ensure accessibility may temporarily reduce redundancy. Full evacuation moves components away and requires spare placement capacity.

#### Decision guide

- Full data migration evacuates components before maintenance.

- Ensure accessibility may leave reduced protection.

- Resynchronization updates stale components or rebuilds missing ones to restore object health and policy compliance.

- Check remaining bytes and object health before another outage.

## 25 min · Lab

> [!example] [[W03D4 - Maintenance and resync.excalidraw|Open the W03D4 Excalidraw canvas]]
> Mark where each component will move before you retire a host. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Write a go or stop decision for a second host entering maintenance while the first is still resynchronizing. Identify the health evidence needed to proceed.

- [ ] Make a maintenance precheck sheet with health, resync backlog, spare space and fault domains. Select a mode for permanent retirement.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q40|Q40]], [[Practice bank#Q41|Q41]], [[Practice bank#Q42|Q42]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why prefer full evacuation for retirement?

> [!success]- Reveal after answering
> The host will not return. Move components and confirm policy compliance before removal.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
