---
course: VCP-VVF
session: 35
week: 7
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]] · [[W07D4 - Storage performance|← Previous]] · [[W08D1 - Automation and migration|Next →]]

# Guest visibility and compliance

Week 7 · Day 5 · 60 minutes · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Determine whether application and compliance evidence is sufficiently current.

**Can a healthy VM still host a broken service?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D1 - Analytics architecture|Analytics architecture]].

## 15 min · Learn

### What the terms mean

A service is a running program that performs a task for clients. A web server might depend on a database process on another VM. Service discovery identifies those components and relationships. Application monitoring measures how they behave.

### How it works

The hypervisor can see resource activity outside the guest. To understand processes and application response times, an integration may need guest tools, credentials or an agent running inside the OS. Missing samples cannot establish zero demand.

A hardening control specifies a security expectation. A compliance check compares observed configuration with that expectation. Its conclusion depends on the scope of systems measured and the freshness of the evidence.

### Where you use it

A website times out although the VM replies to a network check. Trace the web process, database connection and query latency. If the agent stopped yesterday, record the visibility gap before recommending a smaller VM.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Discover and monitor services

Service discovery identifies running services. Application monitoring adds measurements that reveal behavior. Guest access and agent requirements vary by integration.

#### Compliance review

A compliance assessment evaluates objects against controls. A finding needs scope, evidence, ownership and a remediation decision.

#### Decision guide

- Service discovery maps applications and dependencies between VMs.

- Before acting on rightsizing advice check VMware Tools, required guest agents or adapters, collection status and fresh samples.

- Missing telemetry is an unknown measurement.

- A compliance finding also needs reliable current evidence.

## 25 min · Lab

> [!example] [[W07D5 - Guest visibility and compliance.excalidraw|Open the W07D5 Excalidraw canvas]]
> Trace a request from the web VM to its database. Mark which metrics come from inside each guest. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Trace a web server to its database and record the age of guest metrics. Decide whether to resize if guest data stopped yesterday. Record one security control and evidence owner.

- [ ] Map a web VM to a database. Plan discovery prerequisites, select an application metric and compare it to guest CPU over time.

- [ ] Select a hardening benchmark applicable to your build. Inspect one host service against a control. Record observed state, exception owner and reassessment date.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q95|Q95]], [[Practice bank#Q96|Q96]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Does discovering a database service prove queries are fast?

> [!success]- Reveal after answering
> No. Check query latency or equivalent application telemetry.

Why avoid declaring compliance after one passing control?

> [!success]- Reveal after answering
> Other controls or objects may remain unassessed.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
