---
course: VCP-VVF
session: 35
hours: 3
week: 7
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]]

# Guest visibility and compliance

Week 7 · Day 5 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W07D4 - Storage performance]], [[W07D2 - Policies and thresholds]], [[W06D3 - Correlate metrics and logs]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Determine whether application and compliance evidence is sufficiently current.

**Can a healthy VM still host a broken service?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W06D1 - Analytics architecture|Analytics architecture]].

## 30 min · Learn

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

## 20 min · Reference diagram

A discovered process confirms presence at observation time. An application metric measures behavior. A benchmark defines controls. A control result needs an applicable product build, collection freshness, evidence and a recorded exception process.

```mermaid
flowchart TD
    N0["Guest"] --> N1["Discovery"] --> N2["Service relationship"] --> N3["Application metric"]
    N4["Benchmark"] --> N5["Control"] --> N6["Finding"] --> N7["Reassessment"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W07D5 - Guest visibility and compliance.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Discovering Services and Applications using the Service Discovery Adapter](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/workload-monitoring-and-observability/about-service-discovery.html) · [How To Configure Compliance Benchmarks](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/security-and-compliance/viewing-and-configuring-compliance/how-to-configure-compliance-benchmarks.html) · [[Blueprint evidence map]]

## Continue

**[[W07D5 - Practice|Open today’s practice →]]** · [[W07D5 - Guest visibility and compliance.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
