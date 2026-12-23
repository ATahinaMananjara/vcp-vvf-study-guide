---
course: VCP-VVF
session: 14
hours: 3
week: 3
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Maintenance and resync

Week 3 · Day 4 · 3 hours · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W03D3 - Mirrors and parity]], [[W03D1 - Build a vSAN cluster]], [[W02D2 - VMkernel and switching]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Select the evacuation mode that meets the stated protection requirement.

**How can you take a storage host offline safely?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D3 - Mirrors and parity|Mirrors and parity]].

## 30 min · Learn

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

## 20 min · Reference diagram

A VM can execute on another host while its disk components remain on the host being serviced. A data migration precheck estimates the impact on object accessibility, policy and capacity. Actual data movement depends on the chosen mode.

```mermaid
flowchart TD
    N0["Maintenance request"] --> N1["Data precheck"] --> N2["Evacuation"] --> N3["Resync"] --> N4["Compliance"]
    N5["Precheck failure"] --> N6["Postpone"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W03D4 - Maintenance and resync.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Working with Members of the vSAN Cluster in Maintenance Mode](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/administering-vmware-vsan/expanding-and-managing-a-vsan-cluster/working-with-members-of-vsan-cluster-in-maintenance-mode.html) · [About vSAN Cluster Resynchronization](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-monitoring-and-troubleshooting/monitor-the-vsan-cluster/about-vsan-cluster-resynchronization.html) · [[Blueprint evidence map]]

## Continue

**[[W03D4 - Practice|Open today’s practice →]]** · [[W03D4 - Maintenance and resync.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
