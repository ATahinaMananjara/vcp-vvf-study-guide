---
course: VCP-VVF
session: 19
week: 4
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# Supervisor readiness

Week 4 · Day 4 · 20 min lesson + 40 min practice · Objectives 4.1

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose the next prerequisite to verify before enabling Supervisor.

**What does enabling Supervisor actually create?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D2 - Supervisor network design|Supervisor network design]].

## 15 min · Learn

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

## Continue

**[[W04D4 - Practice|Open today’s practice →]]** · [[W04D4 - Supervisor readiness.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
