---
course: VCP-VVF
session: 12
week: 3
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Quorum and rack failures

Week 3 · Day 2 · 20 min lesson + 40 min practice · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Predict accessibility after a failure by counting available votes.

**Why would a healthy disk refuse a write?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W03D1 - Build a vSAN cluster|Build a vSAN cluster]].

## 15 min · Learn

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

## Continue

**[[W03D2 - Practice|Open today’s practice →]]** · [[W03D2 - Quorum and rack failures.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
