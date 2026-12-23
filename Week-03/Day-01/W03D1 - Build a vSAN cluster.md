---
course: VCP-VVF
session: 11
hours: 3
week: 3
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week 3]]

# Build a vSAN cluster

Week 3 · Day 1 · 3 hours · Objectives 2.3

> [!info] Lab setup
> Feature lab • Requires the relevant vSAN or Supervisor infrastructure for live configuration. Use a diagram if absent.

## 10 min · Recall and predict

From memory, revisit [[W02D5 - Policy decisions]], [[W02D3 - VMFS and datastore growth]], [[W01D4 - Guest operations and recovery]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Select ESA or OSA using hardware eligibility, network readiness and device layout.

**How can local disks become shared storage?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D3 - VMFS and datastore growth|VMFS and datastore growth]].

## 30 min · Learn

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

## 20 min · Reference diagram

Hardware eligibility is a combination of platform, release, controller and device support. OSA disk groups tie capacity to a cache device. ESA uses a storage pool and a different data path. Two-node deployments add an external witness for quorum.

```mermaid
flowchart TD
    N0["Storage VMkernel"] --> N1["vSAN network"] --> N2["Peer hosts"]
    N3["Eligible devices"] --> N4["Storage pool"] --> N5["Shared datastore"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W03D1 - Build a vSAN cluster.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Building a vSAN Cluster](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-planning-and-deployment/what-is-vsan/building-a-virtual-san-cluster.html) · [vSAN Terms and Definitions](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-planning-and-deployment/what-is-vsan/vsan-concepts/virtual-san-terms-and-definitions.html) · [[Blueprint evidence map]]

## Continue

**[[W03D1 - Practice|Open today’s practice →]]** · [[W03D1 - Build a vSAN cluster.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
