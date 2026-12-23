---
course: VCP-VVF
session: 15
hours: 3
week: 3
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Efficiency and capacity

Week 3 · Day 5 · 3 hours · Objectives 2.3 4.3

> [!info] Lab setup
> Use the supplied numbers if Operations is unavailable.

## 10 min · Recall and predict

From memory, revisit [[W03D4 - Maintenance and resync]], [[W03D2 - Quorum and rack failures]], [[W02D3 - VMFS and datastore growth]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Estimate remaining capacity and identify which resource will run out first.

**How long until the cluster fills up?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D1 - Build a vSAN cluster|Build a vSAN cluster]].

## 30 min · Learn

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

## 20 min · Reference diagram

Physical consumption reflects actual writes, replicas and data reduction. Logical allocation can exceed consumed space with thin disks. A capacity forecast must use a consistent unit and time window. An average growth rate can hide a large upcoming import.

```mermaid
flowchart TD
    N0["Physical capacity"] --> N1["Subtract reserves"] --> N2["Headroom"] --> N3["Forecast"]
    N4["Growth history"] --> N3["Forecast"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W03D5 - Efficiency and capacity.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [vSAN Space Efficiency Features](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/administering-vmware-vsan/increasing-space-efficiency-in-a-vsan-cluster/vsan-space-efficiency-features.html) · [About Reserved Capacity in vSAN Cluster](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-monitoring-and-troubleshooting/monitor-the-vsan-cluster/about-reserved-capacity-in-vsan-cluster.html) · [[Blueprint evidence map]]

## Continue

**[[W03D5 - Practice|Open today’s practice →]]** · [[W03D5 - Efficiency and capacity.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
