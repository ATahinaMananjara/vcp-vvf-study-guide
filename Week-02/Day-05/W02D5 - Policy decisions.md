---
course: VCP-VVF
session: 10
hours: 3
week: 2
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# Policy decisions

Week 2 · Day 5 · 3 hours · Objectives 2.3

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W02D4 - iSCSI and multipathing]], [[W02D2 - VMkernel and switching]], [[W01D3 - Choose VM hardware]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Explain why accessible storage can still violate a VM policy.

**How do you choose storage for a critical database?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D3 - VMFS and datastore growth|VMFS and datastore growth]].

## 30 min · Learn

### What the terms mean

A storage policy states what a workload needs, such as surviving a device failure. A datastore advertises capabilities. The administrator assigns a policy to the VM or to one disk when the disks have different requirements.

### How it works

During placement, the system compares requirements with capabilities. After placement, compliance checks examine whether the object actually meets the policy. Access and compliance describe different conditions. An object can still answer reads while missing a redundant copy.

A containerized application can request durable storage with a persistent volume claim. The platform uses its storage class to identify the backing policy. A matching datastore still needs capacity before provisioning can succeed.

### Where you use it

A database needs redundancy while a temporary export can be regenerated. Place them under separate policies and explain why the cheaper datastore may suit only the export.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Storage policy compliance

A VM storage policy expresses requirements. Compatibility checks whether a datastore can meet them. Compliance checks an assigned object.

#### Decision guide

- Storage Policy Based Management (SPBM) uses requirements for placement and checks existing objects against the assigned policy.

- A noncompliant object may remain accessible.

- A new persistent volume claim may stay pending or fail if no eligible datastore has capacity.

## 20 min · Reference diagram

A policy defines required capabilities or placement rules. Eligibility is distinct from available space. A subsequent compliance check evaluates what exists now. A policy change may require component reconfiguration and additional temporary storage.

```mermaid
flowchart TD
    N0["VM disk"] --> N1["Assigned policy"] --> N2["Compatible datastore"]
    N3["Policy check"] --> N4["Object compliance"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W02D5 - Policy decisions.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Storage Policy Based Management in vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/storage-policy-based-management-in-vsphere.html) · [[Blueprint evidence map]]

## Continue

**[[W02D5 - Practice|Open today’s practice →]]** · [[W02D5 - Policy decisions.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
