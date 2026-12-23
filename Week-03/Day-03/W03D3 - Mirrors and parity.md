---
course: VCP-VVF
session: 13
week: 3
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Mirrors and parity

Week 3 · Day 3 · 20 min lesson + 40 min practice · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose a protection layout using failure tolerance and independent placement domains.

**How much capacity does resilience cost?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D2 - Quorum and rack failures|Quorum and rack failures]].

## 15 min · Learn

### What the terms mean

Redundant Array of Independent Disks (RAID) describes ways to arrange redundant data. vSAN implements protection across components. RAID 1 mirroring stores complete copies. RAID 5 and RAID 6 distribute data and calculated recovery information called parity.

### How it works

In a mirror, a surviving copy can answer a read. In a parity layout, surviving pieces and parity can reconstruct missing data. RAID 5 tolerates one relevant failure and RAID 6 tolerates two in their corresponding supported layouts.

Failures to tolerate (FTT) states the protection goal. The placement layout states how to achieve it. You need enough independent locations to place the components even if the cluster has plenty of free bytes.

### Where you use it

A 100 GB workload with two complete copies needs about 200 GB before overhead. If capacity is scarce, compare supported parity layouts and their write and rebuild costs before choosing.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Policy tradeoffs

Mirroring duplicates data. Erasure coding uses parity to save capacity at the cost of different placement and processing requirements.

#### Decision guide

- Failures to tolerate (FTT) states how many relevant failures the policy is designed to survive.

- A standard RAID 6 layout with FTT 2 requires at least six eligible fault domains.

- Six hosts in three rack domains supply only three placement domains.

- RAID 5 FTT 1 trades lower capacity overhead for parity work compared with a mirror.

- Check ESA versus OSA placement requirements separately.

## Continue

**[[W03D3 - Practice|Open today’s practice →]]** · [[W03D3 - Mirrors and parity.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
