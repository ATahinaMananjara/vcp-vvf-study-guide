---
course: VCP-VVF
session: 16
hours: 3
week: 4
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# Supervisor and VKS

Week 4 · Day 1 · 3 hours · Objectives 2.5

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W03D5 - Efficiency and capacity]], [[W03D3 - Mirrors and parity]], [[W02D4 - iSCSI and multipathing]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose the correct API for provisioning a cluster versus deploying an application.

**Why would a team need Kubernetes if it already has VMs?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 30 min · Learn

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

## 20 min · Reference diagram

A registry stores versioned images. A runtime starts a container from an image. A Deployment declares desired replicas and manages ReplicaSets. A ReplicaSet maintains the number of matching pods. A Service selects pods by label to give clients a stable route when pod addresses change.

```mermaid
flowchart TD
    N0["Registry"] --> N1["Image"] --> N2["Container"] --> N3["Pod"]
    N4["Deployment"] --> N5["ReplicaSet"] --> N3["Pod"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W04D1 - Supervisor and VKS.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Supervisor lab.** A compatible Supervisor, services, access and networking are required for live work. The workbook supports an offline run.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [vSphere Supervisor Concepts](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsphere-supervisor-installation-and-configuration/vsphere-supervisor-concepts.html) · [vSphere Kubernetes Service on vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vks-on-vsphere.html) · [[Blueprint evidence map]]

## Continue

**[[W04D1 - Practice|Open today’s practice →]]** · [[W04D1 - Supervisor and VKS.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
