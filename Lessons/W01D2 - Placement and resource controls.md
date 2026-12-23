---
course: VCP-VVF
session: 2
week: 1
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]] · [[W01D1 - Host and appliance|← Previous]] · [[W01D3 - Choose VM hardware|Next →]]

# Placement and resource controls

Week 1 · Day 2 · 60 minutes · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Decide whether a scenario calls for failover capacity, workload placement or a resource limit.

**Payroll and the website both get busy at noon. Who gets the CPU?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W01D2 - Placement and resource controls.excalidraw|Open the W01D2 Excalidraw canvas]]
> Draw the three hosts and mark where the reservations would fit after one fails. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Inspect resource allocation without changing it. Two equally busy VMs share a 6 GHz capped pool with 2 to 1 shares and no reservations. Predict 4 and 2 GHz under contention, then explain why a lone VM still cannot consume 8 GHz.

- [ ] Inspect cluster availability and DRS settings. Model three equal hosts with 24 GB usable each and 54 GB of reserved demand.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q4|Q4]], [[Practice bank#Q5|Q5]], [[Practice bank#Q6|Q6]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Three hosts each have 24 GB usable memory. VMs reserve 54 GB in total. One host fails. Can the remaining hosts meet the reservations? Show the shortfall.

> [!success]- Reveal after answering
> No. They have 48 GB before any additional overhead. Reduce demand or add capacity.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
