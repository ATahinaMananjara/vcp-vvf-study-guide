---
course: VCP-VVF
session: 15
week: 3
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Efficiency and capacity

Week 3 · Day 5 · 20 min lesson + 40 min practice · Objectives 2.3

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

## Continue

**[[W03D5 - Practice|Open today’s practice →]]** · [[W03D5 - Efficiency and capacity.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
