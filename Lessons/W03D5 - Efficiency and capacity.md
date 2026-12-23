---
course: VCP-VVF
session: 15
week: 3
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]] · [[W03D4 - Maintenance and resync|← Previous]] · [[W04D1 - Supervisor and VKS|Next →]]

# Efficiency and capacity

Week 3 · Day 5 · 60 minutes · Objectives 2.3

> [!info] Lab setup
> Use the supplied numbers if Operations is unavailable.

## 5 min · Start with a problem

> [!goal] Exam target
> Estimate remaining capacity and identify which resource will run out first.

**How long until the cluster fills up?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D1 - Build a vSAN cluster|Build a vSAN cluster]].

## 15 min · Learn

### What the terms mean

Capacity measures how much a resource can hold. Utilization describes what is in use. Headroom is the amount still available after accounting for reserves. Forecasting estimates when demand will consume that headroom.

### How it works

Compression represents data using fewer bytes. Deduplication avoids storing repeated blocks where supported. Thin provisioning postpones allocation. These mechanisms have different effects, so estimate their benefits separately and check support for the selected architecture.

A storage forecast follows written data and growth. A memory forecast follows demand, guarantees and reclaimable allocation. Rightsizing means adjusting a VM to match observed needs while preserving room for peaks.

### Where you use it

Two teams each add 10 GB weekly. Repetitive documents may compress well while encrypted archives may barely shrink. Start with a conservative forecast and compare it with actual growth.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Space efficiency

Compression reduces stored bytes. Deduplication can share repeated blocks where supported. Thin provisioning defers allocation. Support varies by architecture and release.

#### Decision guide

- Capacity forecasting projects time remaining from demand trends and usable capacity.

- If memory runs out first, inspect active demand, oversized VMs, reservations and reclamation opportunities.

- Spare CPU cannot satisfy memory demand.

## 25 min · Lab

- [ ] Model 80 GB of usable headroom disappearing at 4 GB per week. Estimate 20 weeks under constant growth. Repeat at twice the rate and explain why the estimate changes.

- [ ] Compare a repetitive dataset with encrypted archives. Budget room for rebuilds using zero assumed savings. Identify a capacity alert threshold.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q43|Q43]], [[Practice bank#Q44|Q44]], [[Practice bank#Q45|Q45]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid promising a fixed savings ratio?

> [!success]- Reveal after answering
> Data patterns vary and already compressed or encrypted blocks often shrink very little.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
