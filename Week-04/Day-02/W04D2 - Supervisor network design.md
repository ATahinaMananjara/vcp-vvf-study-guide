---
course: VCP-VVF
session: 17
hours: 3
week: 4
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# Supervisor network design

Week 4 · Day 2 · 3 hours · Objectives 2.5

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W04D1 - Supervisor and VKS]], [[W03D4 - Maintenance and resync]], [[W02D5 - Policy decisions]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Locate a failure between the client, load balancer and control plane.

**Why can the nodes respond while the API is unreachable?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D1 - Packet path and security|Packet path and security]].

## 30 min · Learn

### What the terms mean

An endpoint is the address and port where a service accepts requests. A load balancer receives traffic at a frontend address and forwards it to eligible backend servers. A virtual IP address (VIP) gives clients a stable destination when individual servers change.

### How it works

A health check is a request the load balancer uses to decide which servers can accept traffic. If every check fails, the frontend can have an address while no backend receives requests. Test the actual API path as well as basic host reachability.

Management traffic administers the platform. Workload traffic serves applications. Address pools reserve addresses for specific purposes. A zone groups infrastructure within a failure boundary so placement can account for site or cluster failures.

### Where you use it

A client resolves the API name, connects to the VIP and reaches a healthy control-plane endpoint. Mark what happens if the name resolves incorrectly, the route is missing or every backend is marked unhealthy.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Topology and networks

Single-cluster and multi-zone designs have different failure boundaries. Management, workload and load balancer addresses serve distinct purposes.

#### Decision guide

- A control-plane endpoint uses a reachable virtual IP.

- Nodes can be healthy even if clients cannot reach that address.

- Separate routing, address pool exhaustion and load balancer health in your investigation.

## 20 min · Reference diagram

A frontend address represents a service. A backend pool lists eligible endpoints. A network provider supplies connectivity. A single-zone deployment concentrates a failure boundary. Multiple supported zones can distribute workloads, but shared upstream dependencies still matter.

```mermaid
flowchart TD
    N0["Client"] --> N1["API VIP"] --> N2["Load balancer"] --> N3["Control plane"]
    N4["Worker"] --> N5["Service"] --> N6["Ready pod"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W04D2 - Supervisor network design.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Supervisor lab.** A compatible Supervisor, services, access and networking are required for live work. The workbook supports an offline run.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Configuring and Managing vSphere Zones](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsphere-supervisor-installation-and-configuration/configuring-and-managing-vsphere-zones.html) · [Deploying vSphere Supervisor with Foundation Load Balancer](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsphere-supervisor-installation-and-configuration/deploying-vsphere-supervisor-with-foundation-load-balancer.html) · [[Blueprint evidence map]]

## Continue

**[[W04D2 - Practice|Open today’s practice →]]** · [[W04D2 - Supervisor network design.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
