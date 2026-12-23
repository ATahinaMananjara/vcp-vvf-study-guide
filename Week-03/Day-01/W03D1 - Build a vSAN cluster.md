---
course: VCP-VVF
session: 11
week: 3
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Build a vSAN cluster

Week 3 · Day 1 · 20 min lesson + 40 min practice · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Select ESA or OSA using hardware eligibility, network readiness and device layout.

**How can local disks become shared storage?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D3 - VMFS and datastore growth|VMFS and datastore growth]].

## 15 min · Learn

### What the terms mean

A storage area network (SAN) provides storage over a network. VMware vSAN combines devices in the ESXi hosts into a shared datastore. A VM on one host can use components stored on other hosts through the vSAN network.

### How it works

In Original Storage Architecture (OSA), a disk group has a cache device and capacity devices. Express Storage Architecture (ESA) uses a per-host storage pool on supported flash hardware. The architecture changes how devices are organized and which hardware qualifies.

A cluster needs storage traffic between hosts before it can distribute data. Claiming a disk dedicates it to vSAN. A key management server can supply encryption keys through Key Management Interoperability Protocol (KMIP).

### Where you use it

Compare a host with one boot drive and two unused devices to a supported design. Boot media is already occupied. Free disks alone establish neither hardware support nor sufficient failure protection.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Choose ESA or OSA

OSA organizes devices into disk groups with cache and capacity roles. ESA uses a single storage tier with per-host storage pools and qualified hardware.

#### Cluster bring-up

A vSAN cluster requires compatible hosts, a working vSAN VMkernel network and eligible storage. Device claiming can consume existing data.

#### Decision guide

- For a conventional single-site vSAN cluster plan at least three hosts.

- A two-data-node design with an external witness is a distinct topology. vSAN data-at-rest encryption can use a supported external KMIP key management server or a vSphere Native Key Provider.

- Confirm key recovery before enabling encryption.

## Continue

**[[W03D1 - Practice|Open today’s practice →]]** · [[W03D1 - Build a vSAN cluster.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
