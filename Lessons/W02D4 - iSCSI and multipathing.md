---
course: VCP-VVF
session: 9
week: 2
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]] · [[W02D3 - VMFS and datastore growth|← Previous]] · [[W02D5 - Policy decisions|Next →]]

# iSCSI and multipathing

Week 2 · Day 4 · 60 minutes · Objectives 2.3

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

## 25 min · Lab

> [!example] [[W02D4 - iSCSI and multipathing.excalidraw|Open the W02D4 Excalidraw canvas]]
> Draw two paths to one device. Circle every component shared by both paths. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Open a storage device’s path view. Record its owning plugin, path policy and active paths. If local only, sketch two network paths to one target and explain what remains when one fails.

- [ ] Match one extent to its device and count working paths. If you have only NFS, diagram two initiators reaching a single LUN.

**ESXi 8 shell · read only**
```sh
esxcli storage core path list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q25|Q25]], [[Practice bank#Q26|Q26]], [[Practice bank#Q27|Q27]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Do four paths imply four usable disks?

> [!success]- Reveal after answering
> No. Group paths by device identifier.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
