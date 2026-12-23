---
course: VCP-VVF
session: 20
hours: 3
week: 4
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# VKS and VM Service

Week 4 · Day 5 · 3 hours · Objectives 2.5 4.4

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W04D4 - Supervisor readiness]], [[W04D2 - Supervisor network design]], [[W03D3 - Mirrors and parity]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose VM Service or VKS based on what the tenant wants to create.

**Should the team request a VM or an entire cluster?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D3 - Namespace access|Namespace access]].

## 30 min · Learn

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

## 20 min · Reference diagram

A core capability supports normal platform operation. An optional service requires a compatible version, installation and readiness on the target Supervisor. A service package version, a Kubernetes release and a node image are separate compatibility decisions.

```mermaid
flowchart TD
    N0["Supervisor"] --> N1["VKS"] --> N2["Cluster"] --> N3["Worker pool"]
    N0["Supervisor"] --> N4["VM Service"] --> N5["VM"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W04D5 - VKS and VM Service.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Supervisor lab.** A compatible Supervisor, services, access and networking are required for live work. The workbook supports an offline run.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Vendor reference or worked support case](https://blogs.vmware.com/cloud-foundation/2025/06/17/kubernetes-on-vmware-cloud-foundation-9-0-a-single-platform-for-all-workloads/) · [[Blueprint evidence map]]

## Continue

**[[W04D5 - Practice|Open today’s practice →]]** · [[W04D5 - VKS and VM Service.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
