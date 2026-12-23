---
course: VCP-VVF
session: 35
week: 7
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]]

# Guest visibility and compliance

Week 7 · Day 5 · 20 min lesson + 40 min practice · Objectives 4.3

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

## Continue

**[[W07D5 - Practice|Open today’s practice →]]** · [[W07D5 - Guest visibility and compliance.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
