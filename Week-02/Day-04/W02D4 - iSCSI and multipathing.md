---
course: VCP-VVF
session: 9
week: 2
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# iSCSI and multipathing

Week 2 · Day 4 · 20 min lesson + 40 min practice · Objectives 2.3

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Distinguish redundant paths from separate disks and select the appropriate path policy.

**Why does one disk appear on several paths?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D3 - VMFS and datastore growth|VMFS and datastore growth]].

## 15 min · Learn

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

## Continue

**[[W02D4 - Practice|Open today’s practice →]]** · [[W02D4 - iSCSI and multipathing.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
