---
course: VCP-VVF
session: 2
hours: 3
week: 1
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]]

# Placement and resource controls

Week 1 · Day 2 · 3 hours · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W01D1 - Host and appliance]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Decide whether a scenario calls for failover capacity, workload placement or a resource limit.

**Payroll and the website both get busy at noon. Who gets the CPU?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 30 min · Learn

### What the terms mean

A cluster groups ESXi hosts under common management. A resource pool groups workloads within available capacity. Think of the first as the machines you have and the second as the rules for dividing their resources.

### How it works

A runnable vCPU sometimes waits for a physical CPU. That waiting is CPU ready time. A reservation guarantees a minimum when needed, a limit caps use, and shares decide how competing siblings divide scarce resources. Shares have little effect when everyone gets what they need.

Distributed Resource Scheduler (DRS) chooses placements and can move running VMs with vMotion. High Availability (HA) restarts guests after a host failure. Admission control checks whether enough capacity would remain for those restarts. A move keeps a running VM alive. A restart interrupts it.

### Where you use it

Two hosts are almost full. DRS may balance today’s load while HA still lacks room for recovery. Check both before promising uninterrupted service.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Cluster admission

HA restarts affected guests after failure. DRS recommends or performs placement changes. Admission control reserves failover capacity.

#### Decision guide

- Resource pools divide cluster CPU and memory hierarchically.

- A reservation guarantees a minimum, a limit caps usage even on an idle host, and shares give relative priority among active siblings during contention.

- A parent cap constrains its children.

- DRS VM–VM anti-affinity separates peers.

- A per-VM Disabled override prevents automatic DRS moves.

- Check explicit rules and capacity separately.

## 20 min · Reference diagram

A restart must satisfy reservations and VM overhead on an eligible surviving host. Aggregate spare memory is necessary but placement rules and large individual VMs can still block recovery. HA admission policies reserve capacity using different calculations.

```mermaid
flowchart TD
    N0["Cluster"] --> N1["Resource pool"] --> N2["VM"]
    N3["HA admission control"] --> N0["Cluster"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W01D2 - Placement and resource controls.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [How vSphere HA Works](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-availability/creating-and-using-vsphere-ha-clusters/how-vsphere-ha-works.html) · [Configure Your Resource Allocation Settings in vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-resource-management/configuring-resource-allocation-settings.html) · [[Blueprint evidence map]]

## Continue

**[[W01D2 - Practice|Open today’s practice →]]** · [[W01D2 - Placement and resource controls.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
