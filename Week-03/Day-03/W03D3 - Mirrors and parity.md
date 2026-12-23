---
course: VCP-VVF
session: 13
hours: 3
week: 3
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Mirrors and parity

Week 3 · Day 3 · 3 hours · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W03D2 - Quorum and rack failures]], [[W02D5 - Policy decisions]], [[W02D1 - Packet path and security]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose a protection layout using failure tolerance and independent placement domains.

**How much capacity does resilience cost?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D2 - Quorum and rack failures|Quorum and rack failures]].

## 30 min · Learn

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

## 20 min · Reference diagram

A conventional RAID 6 stripe with four data chunks and two parity chunks consumes roughly 1.5 times the logical data before other overhead. A two-copy mirror consumes roughly twice the logical data. Layout and protection level must be compared together.

```mermaid
flowchart TD
    N0["Protection goal"] --> N1["FTT"] --> N2["RAID layout"] --> N3["Fault domains"]
    N2["RAID layout"] --> N4["Capacity overhead"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W03D3 - Mirrors and parity.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Using RAID 5 or RAID 6 Erasure Coding in vSAN Cluster](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/administering-vmware-vsan/increasing-space-efficiency-in-a-vsan-cluster/using-raid-5-6-erasure-coding-in-vsan-cluster.html) · [[Blueprint evidence map]]

## Continue

**[[W03D3 - Practice|Open today’s practice →]]** · [[W03D3 - Mirrors and parity.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
