---
course: VCP-VVF
session: 20
week: 4
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]] · [[W04D4 - Supervisor readiness|← Previous]] · [[W05D1 - VVF deployment|Next →]]

# VKS and VM Service

Week 4 · Day 5 · 60 minutes · Objectives 2.5, 4.4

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

## 25 min · Lab

> [!example] [[W04D5 - VKS and VM Service.excalidraw|Open the W04D5 Excalidraw canvas]]
> Draw the worker pool before and during an upgrade. Mark temporary capacity. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Write two sample requests, one for a standalone database VM and one for a Kubernetes worker pool. Name the service, class, image or release, and quota required for each.

- [ ] Sketch a cluster with three workers. Plan a scale-out and a supported upgrade including spare capacity, readiness and workload checks.

- [ ] Choose a compatible optional service from the installed catalog. Plan registration, version selection, installation, health checks and a consumer request.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q58|Q58]], [[Practice bank#Q59|Q59]], [[Practice bank#Q60|Q60]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can an upgrade stall at full quota?

> [!success]- Reveal after answering
> Replacement nodes may require temporary capacity before old nodes leave.

Does registering a package make it ready on every Supervisor?

> [!success]- Reveal after answering
> No. Verify installation and service readiness on the intended Supervisor.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
