---
course: VCP-VVF
session: 17
week: 4
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]] · [[W04D1 - Supervisor and VKS|← Previous]] · [[W04D3 - Namespace access|Next →]]

# Supervisor network design

Week 4 · Day 2 · 60 minutes · Objectives 2.5

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Locate a failure between the client, load balancer and control plane.

**Why can the nodes respond while the API is unreachable?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D1 - Packet path and security|Packet path and security]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W04D2 - Supervisor network design.excalidraw|Open the W04D2 Excalidraw canvas]]
> Trace the client through the virtual IP and load balancer to the control plane. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Make an address plan for management, workload nodes and frontend endpoints. Trace client to virtual IP to backend and circle each potential failure point.

- [ ] Draw one supported topology using a distributed switch and compatible load balancer. Reserve nonoverlapping ranges for nodes and virtual IPs.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q49|Q49]], [[Practice bank#Q50|Q50]], [[Practice bank#Q51|Q51]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can an API endpoint fail while nodes are reachable?

> [!success]- Reveal after answering
> The endpoint may depend on separate load balancer routing and health checks.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
