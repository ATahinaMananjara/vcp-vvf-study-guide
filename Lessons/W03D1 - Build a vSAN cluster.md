---
course: VCP-VVF
session: 11
week: 3
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]] · [[W02D5 - Policy decisions|← Previous]] · [[W03D2 - Quorum and rack failures|Next →]]

# Build a vSAN cluster

Week 3 · Day 1 · 60 minutes · Objectives 2.3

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

## 25 min · Lab

> [!example] [[W03D1 - Build a vSAN cluster.excalidraw|Open the W03D1 Excalidraw canvas]]
> Compare a three-host cluster with two data hosts and a witness. Mark the storage network. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw both topologies and identify where witness traffic travels. On your lab inventory mark which disks are occupied and which devices would need qualification.

**ESXi 8 shell · read only**
```sh
esxcli storage core device list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q31|Q31]], [[Practice bank#Q32|Q32]], [[Practice bank#Q33|Q33]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Can an arbitrary all-flash host use ESA?

> [!success]- Reveal after answering
> Flash alone is insufficient. Verify the supported platform and device combination.

Why check connectivity before storage claims?

> [!success]- Reveal after answering
> Hosts need a functioning cluster network to participate and distribute objects.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
