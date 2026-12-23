---
course: VCP-VVF
session: 19
hours: 3
week: 4
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# Supervisor readiness

Week 4 · Day 4 · 3 hours · Objectives 4.1 2.5

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W04D3 - Namespace access]], [[W04D1 - Supervisor and VKS]], [[W03D2 - Quorum and rack failures]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose the next prerequisite to verify before enabling Supervisor.

**What does enabling Supervisor actually create?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D2 - Supervisor network design|Supervisor network design]].

## 30 min · Learn

### What the terms mean

A conventional vSphere cluster runs VMs. Enabling Supervisor creates a control plane and connects Kubernetes requests to vSphere compute, networking and storage. A network provider supplies connectivity. The storage integration turns persistent storage requests into backing volumes.

### How it works

During setup, control-plane machines need placement, addresses and storage. Clients must reach the API endpoint. Controllers then need working connections to the infrastructure they manage. Each step can succeed while the next one fails.

Readiness has levels. A healthy control plane can answer requests. An authorized tenant can submit them. A successfully provisioned workload demonstrates that the requested resources can actually be delivered.

### Where you use it

Imagine the API lists namespaces but a new volume never appears. Inspect the storage policy, capacity and events for that claim. Reinstalling the control plane would skip the evidence already available.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Enable Supervisor

Enabling Supervisor creates infrastructure for its control plane. Validate compute, networking, storage and address availability first.

#### Decision guide

- Separate infrastructure readiness from tenant readiness.

- A reachable control plane still needs a healthy network provider, usable storage and namespace assignments before a developer can provision resources.

## 20 min · Reference diagram

Supervisor enablement provisions control-plane infrastructure and connects it to the compute cluster. Appliance readiness, service readiness and tenant access must be demonstrated independently. Exact wizard names depend on release and provider.

```mermaid
flowchart TD
    N0["Cluster readiness"] --> N1["Network and storage"] --> N2["Supervisor"] --> N3["API"]
    N4["Namespace"] --> N5["Consumer test"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W04D4 - Supervisor readiness.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Supervisor lab.** A compatible Supervisor, services, access and networking are required for live work. The workbook supports an offline run.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Troubleshooting Networking](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsphere-supervisor-installation-and-configuration/troubleshooting-vsphere-with-kubernetes/troubleshooting-networking.html) · [[Blueprint evidence map]]

## Continue

**[[W04D4 - Practice|Open today’s practice →]]** · [[W04D4 - Supervisor readiness.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
