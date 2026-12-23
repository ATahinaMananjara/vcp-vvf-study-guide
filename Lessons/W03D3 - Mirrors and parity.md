---
course: VCP-VVF
session: 13
week: 3
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]] · [[W03D2 - Quorum and rack failures|← Previous]] · [[W03D4 - Maintenance and resync|Next →]]

# Mirrors and parity

Week 3 · Day 3 · 60 minutes · Objectives 2.3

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

## 25 min · Lab

> [!example] [[W03D3 - Mirrors and parity.excalidraw|Open the W03D3 Excalidraw canvas]]
> Draw a mirror and a parity layout. Mark independent failure domains. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Compare six independent hosts with six hosts grouped into three racks. Choose which can place a conventional six-domain RAID 6 object and explain why.

- [ ] Draft a policy for one tolerated failure. Compare a mirror with supported parity layouts for the chosen architecture. Check placement eligibility.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q37|Q37]], [[Practice bank#Q38|Q38]], [[Practice bank#Q39|Q39]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

How much raw data space does a simple mirror need for 100 GB written?

> [!success]- Reveal after answering
> About 200 GB before metadata, savings and operational reserves.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
