---
course: VCP-VVF
session: 12
hours: 3
week: 3
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Quorum and rack failures

Week 3 · Day 2 · 3 hours · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W03D1 - Build a vSAN cluster]], [[W02D4 - iSCSI and multipathing]], [[W01D5 - Templates and encryption]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Predict accessibility after a failure by counting available votes.

**Why would a healthy disk refuse a write?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D1 - Build a vSAN cluster|Build a vSAN cluster]].

## 30 min · Learn

### What the terms mean

A vSAN object represents data such as a virtual disk. Components hold parts or copies of the object. A witness contributes voting information without storing another complete data copy.

### How it works

Quorum means enough votes to decide which side can keep serving an object. Without this rule two isolated sides might accept conflicting writes. In the simplified three-equal-vote example, two votes form a majority. Real objects can have different vote assignments.

A fault domain is a set of components that can fail together. A failed power strip can disable a whole rack. Grouping those hosts tells placement logic that independent copies should span racks.

### Where you use it

Draw data A, data B and a witness. If A and B stay connected after witness failure they have two votes. If they then lose contact with each other, each has only one.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Failure domains

Replicas protect data. Votes establish quorum. A witness can break a tie without holding a full data copy.

#### Decision guide

- Group hosts sharing a rack or power feed into a fault domain so redundant components can be placed across independent failures.

- In a healthy two-node mirror, loss of the witness alone normally leaves both connected data nodes serving I/O.

- A subsequent partition can remove quorum.

## 20 min · Reference diagram

Availability requires enough data to reconstruct the object and sufficient votes. A witness carries voting metadata. It cannot serve as a replacement data replica. The equal-vote example here is deliberately simplified.

```mermaid
flowchart TD
    N0["Data replica A"] --> N1["Vote majority"]
    N2["Data replica B"] --> N1
    N3["Witness metadata"] --> N1
    N1 --> N4{"Two votes and complete data?"}
    N4 -->|Yes| N5["Object accessible"]
    N4 -->|No| N6["Object unavailable"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W03D2 - Quorum and rack failures.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Managing Fault Domains in vSAN Clusters](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/administering-vmware-vsan/expanding-and-managing-a-vsan-cluster/managing-fault-domains-in-vsan-clusters.html) · [Designing and Sizing vSAN Fault Domains](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-planning-and-deployment/designing-and-sizing-a-virtual-san-cluster/designing-and-sizing-virtual-san-fault-domains.html) · [[Blueprint evidence map]]

## Continue

**[[W03D2 - Practice|Open today’s practice →]]** · [[W03D2 - Quorum and rack failures.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
