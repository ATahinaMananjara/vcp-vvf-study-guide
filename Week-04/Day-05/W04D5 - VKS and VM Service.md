---
course: VCP-VVF
session: 20
week: 4
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# VKS and VM Service

Week 4 · Day 5 · 20 min lesson + 40 min practice · Objectives 2.5, 4.4

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose VM Service or VKS based on what the tenant wants to create.

**Should the team request a VM or an entire cluster?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D3 - Namespace access|Namespace access]].

## 15 min · Learn

### What the terms mean

A declarative request describes a desired outcome. A controller reconciles the request by creating, updating or replacing resources. A service is the installed capability that understands a particular kind of request.

### How it works

VM Service lets an authorized team request an individual VM from an image and class. VKS manages Kubernetes clusters. A node pool groups workers with similar settings. Increasing the requested worker count starts reconciliation to provision more nodes.

An upgrade can replace nodes in stages. A replacement may have to become ready before an old worker is drained of workloads and retired. That temporary overlap consumes capacity even when the final cluster size stays the same.

### Where you use it

A standalone legacy database needs a VM and persistent storage. A team releasing multiple containerized services needs cluster capabilities. Trace who owns patching and what must be ready before each workload starts.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### VKS lifecycle

A cluster specification describes desired state. Controllers reconcile node pools and versions. Supported releases depend on installed services.

#### Supervisor services

Platform controllers support core functions such as storage integration. Optional services add capabilities through compatible service packages.

#### Decision guide

- Use VM Service for declarative VM provisioning from administrator-approved images and VM classes.

- Use VKS for Kubernetes cluster lifecycle.

- A service registered in a catalog still needs installation and healthy status on the selected Supervisor.

## Continue

**[[W04D5 - Practice|Open today’s practice →]]** · [[W04D5 - VKS and VM Service.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
