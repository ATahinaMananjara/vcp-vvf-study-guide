---
course: VCP-VVF
session: 18
week: 4
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week 4]]

# Namespace access

Week 4 · Day 3 · 20 min lesson + 40 min practice · Objectives 2.5

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Identify whether permissions, class, image, quota or storage blocks a request.

**How do two teams share infrastructure without sharing everything?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D1 - Supervisor and VKS|Supervisor and VKS]].

## 15 min · Learn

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

## Continue

**[[W04D3 - Practice|Open today’s practice →]]** · [[W04D3 - Namespace access.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
