---
course: VCP-VVF
session: 18
hours: 3
week: 4
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# Namespace access

Week 4 · Day 3 · 3 hours · Objectives 2.5

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W04D2 - Supervisor network design]], [[W03D5 - Efficiency and capacity]], [[W03D1 - Build a vSAN cluster]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Identify whether permissions, class, image, quota or storage blocks a request.

**How do two teams share infrastructure without sharing everything?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D1 - Supervisor and VKS|Supervisor and VKS]].

## 30 min · Learn

### What the terms mean

A vSphere namespace is a named area where administrators give a team access to resources. A Kubernetes namespace inside a workload cluster scopes objects within that cluster. Always identify which API you are using before changing permissions.

### How it works

A quota limits the team’s combined consumption. A VM class is an approved size specifying resources such as CPU and memory. An image is the starting software for the machine. A storage class describes how a request for persistent storage should be fulfilled.

Creating a node requires several checks. The caller must be authorized, the class and image must be available, and enough quota and storage must remain. A successful login proves only the first identity step.

### Where you use it

A team has 8 GB left. A 4 GB node fits and a 16 GB node does not. Granting wider permissions cannot create the missing capacity. Check the rejection reason before changing access.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Tenant boundaries

Namespace permissions authorize users. Resource limits constrain aggregate usage. VM classes describe machine sizes and storage policies expose storage choices.

#### Decision guide

- A namespace defines tenant access and limits.

- A VM request needs an approved image available through the appropriate content source, an allowed VM class, an eligible storage policy and enough quota.

- Permission to sign in alone does not grant those resources.

## 20 min · Reference diagram

A Supervisor namespace governs infrastructure consumption. A Kubernetes namespace inside a workload cluster governs objects in that API. A persistent volume claim asks for storage. A StorageClass specifies provisioning behavior. A persistent volume represents the storage bound to the claim.

```mermaid
flowchart TD
    N0["Directory group"] --> N1["Namespace role"] --> N2["Allowed request"]
    N3["Quota"] --> N4["Class and policy"] --> N5["Provisioned object"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W04D3 - Namespace access.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Supervisor lab.** A compatible Supervisor, services, access and networking are required for live work. The workbook supports an offline run.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Configuring and Managing vSphere Namespaces](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsphere-supervisor-installation-and-configuration/configuring-and-managing-vsphere-namespaces.html) · [Set Resource Limits to a vSphere Namespace](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsphere-supervisor-installation-and-configuration/configuring-and-managing-vsphere-namespaces/set-resource-limits-to-a-vsphere-namespace.html) · [[Blueprint evidence map]]

## Continue

**[[W04D3 - Practice|Open today’s practice →]]** · [[W04D3 - Namespace access.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
