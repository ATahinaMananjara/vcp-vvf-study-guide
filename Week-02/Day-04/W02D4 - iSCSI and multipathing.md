---
course: VCP-VVF
session: 9
hours: 3
week: 2
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# iSCSI and multipathing

Week 2 · Day 4 · 3 hours · Objectives 2.3

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W02D3 - VMFS and datastore growth]], [[W02D1 - Packet path and security]], [[W01D2 - Placement and resource controls]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Distinguish redundant paths from separate disks and select the appropriate path policy.

**Why does one disk appear on several paths?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D3 - VMFS and datastore growth|VMFS and datastore growth]].

## 30 min · Learn

### What the terms mean

Internet Small Computer System Interface (iSCSI) transports disk commands across an IP network using Transmission Control Protocol (TCP). An initiator sends commands. A target receives them and exposes logical disks.

### How it works

The ESXi software adapter acts as initiator. A command leaves through host networking, crosses an Ethernet link and reaches a target port on a storage array. The array returns the requested blocks along that connection.

A path is one route from initiator to storage. Multiple paths to the same device can provide alternatives when a link fails. A path selection policy controls which usable path receives a request. Failover requires another working route.

### Where you use it

Two cables plugged into the same switch still share a failure point. Draw both routes all the way to the array and circle any device common to them.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Block paths

An adapter reaches a target through paths. Several paths can reach one device, which can back a VMFS extent.

#### Decision guide

- iSCSI carries SCSI commands over TCP/IP.

- The software iSCSI adapter uses VMkernel networking and Ethernet NICs.

- On devices claimed by the Native Multipathing Plugin (NMP), the array type plugin handles array-specific failover behavior and the path selection plugin selects paths.

- Round Robin rotates I/O among eligible paths.

- Check array support before choosing it.

## 20 min · Reference diagram

An initiator identifies the host endpoint and an array presents authorized logical units. Discovery finds targets. Successful discovery alone does not establish LUN access. Path selection depends on the device plugin and supported array policy.

```mermaid
flowchart TD
    N0["Software initiator"] --> N1["vmk1"] --> N2["Target A"] --> N3["LUN"]
    N0["Software initiator"] --> N4["vmk2"] --> N5["Target B"] --> N3["LUN"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W02D4 - iSCSI and multipathing.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Understanding Multipathing and Failover in the ESX Environment](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/understanding-multipathing-and-failover-in-the-esxi-environment.html) · [Using ESX with iSCSI SAN](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/using-esxi-with-iscsi-san.html) · [[Blueprint evidence map]]

## Continue

**[[W02D4 - Practice|Open today’s practice →]]** · [[W02D4 - iSCSI and multipathing.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
