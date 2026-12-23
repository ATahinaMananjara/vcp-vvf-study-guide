---
course: VCP-VVF
session: 19
week: 4
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]] · [[W04D3 - Namespace access|← Previous]] · [[W04D5 - VKS and VM Service|Next →]]

# Supervisor readiness

Week 4 · Day 4 · 60 minutes · Objectives 4.1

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

## 25 min · Lab

> [!example] [[W04D4 - Supervisor readiness.excalidraw|Open the W04D4 Excalidraw canvas]]
> Draw the control plane and its dependencies. Mark the first failure that would block deployment. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Prepare a checklist with one observable success signal for each dependency. Include a failed storage assignment and the expected symptom.

- [ ] Inspect Workload Management if available. Draft cluster selection, network, endpoint and storage inputs. Identify readiness checks before granting access.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q55|Q55]], [[Practice bank#Q56|Q56]], [[Practice bank#Q57|Q57]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

What should you verify before creating a workload cluster?

> [!success]- Reveal after answering
> Supervisor health, reachable API, namespace access, storage and class assignments.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
