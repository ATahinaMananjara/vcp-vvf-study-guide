---
course: VCP-VVF
session: 10
week: 2
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]] · [[W02D4 - iSCSI and multipathing|← Previous]] · [[W03D1 - Build a vSAN cluster|Next →]]

# Policy decisions

Week 2 · Day 5 · 60 minutes · Objectives 2.3

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Explain why accessible storage can still violate a VM policy.

**How do you choose storage for a critical database?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D3 - VMFS and datastore growth|VMFS and datastore growth]].

## 15 min · Learn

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

## 25 min · Lab

- [ ] Make a two-row decision table. A compatible datastore is full and a second has free space but lacks the required policy. Explain why neither currently satisfies the request.

- [ ] Inspect a VM disk policy and compatible datastores. Draft a migration decision when the target lacks a required capability.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q28|Q28]], [[Practice bank#Q29|Q29]], [[Practice bank#Q30|Q30]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can a datastore with ample free space be unsuitable?

> [!success]- Reveal after answering
> It may lack a policy requirement such as a particular resilience capability.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
