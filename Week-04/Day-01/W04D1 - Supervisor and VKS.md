---
course: VCP-VVF
session: 16
week: 4
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# Supervisor and VKS

Week 4 · Day 1 · 20 min lesson + 40 min practice · Objectives 2.5

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose the correct API for provisioning a cluster versus deploying an application.

**Why would a team need Kubernetes if it already has VMs?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 15 min · Learn

### What the terms mean

A VM includes its own operating system. A container packages an application and its dependencies while sharing the kernel of its operating environment. A pod is the smallest unit Kubernetes schedules and can contain one or more cooperating containers.

### How it works

Kubernetes coordinates workloads across machines called nodes. A worker node runs pods. The control plane accepts requests through an application programming interface (API) and decides where work belongs. Controllers repeatedly compare the requested state with the observed state and act to reduce the difference.

vSphere Supervisor provides a Kubernetes management layer integrated with vSphere. VMware vSphere Kubernetes Service (VKS) uses that layer to provision separate Kubernetes clusters for applications. Each workload cluster has its own API and worker nodes.

### Where you use it

A team asks for three copies of a website. An administrator first provides a workload cluster through Supervisor. The developer then submits a Deployment requesting three replicas to that cluster. When one pod disappears, Kubernetes works to replace it.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Control planes

Supervisor exposes Kubernetes APIs integrated with vSphere. A VKS workload cluster has its own control plane and workers.

#### Decision guide

- Supervisor integrates Kubernetes with vSphere governance.

- VMware vSphere Kubernetes Service (VKS) provisions workload clusters within that environment.

- Infrastructure administrators govern classes and storage while developers deploy workloads through the workload API.

## Continue

**[[W04D1 - Practice|Open today’s practice →]]** · [[W04D1 - Supervisor and VKS.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
