---
course: VCP-VVF
session: 8
week: 2
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]] · [[W02D2 - VMkernel and switching|← Previous]] · [[W02D4 - iSCSI and multipathing|Next →]]

# VMFS and datastore growth

Week 2 · Day 3 · 60 minutes · Objectives 2.3

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Identify which storage layer still needs expansion after the underlying device grows.

**Where does a virtual disk live?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D3 - Choose VM hardware|Choose VM hardware]].

## 15 min · Learn

### What the terms mean

A datastore is a named storage area ESXi uses for VM files. A Virtual Machine Disk (VMDK) is a guest disk represented on that storage. The guest can format its disk without knowing how the host stores it.

### How it works

Block storage presents addressable blocks to the host. A logical unit number (LUN) identifies a logical storage unit. VMware Virtual Machine File System (VMFS) organizes blocks into files that multiple ESXi hosts can access with coordinated locking.

Network File System (NFS) instead exposes files from a server through a shared directory. Mounting makes the remote directory accessible. In both cases the guest can see an ordinary disk, even though the host reaches the data differently.

### Where you use it

Follow a guest file down through its guest filesystem, virtual disk, datastore and physical backing. Increasing one layer’s capacity does not automatically increase the others.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Datastore selection

VMFS formats block storage. NFS mounts a remote file export. vSAN aggregates local devices into shared object storage.

#### Decision guide

- ESXCLI is the host command interface for network, storage and system inspection.

- To grow VMFS, expand the backing LUN, rescan the hosts, then increase datastore capacity using the free space on that LUN.

- Another supported approach adds an extent on a suitable separate device.

- Verify shared visibility first.

- Formatting an existing volume destroys its contents.

## 25 min · Lab

> [!example] [[W02D3 - VMFS and datastore growth.excalidraw|Open the W02D3 Excalidraw canvas]]
> Nest the guest filesystem, virtual disk, VMFS datastore and underlying LUN. Label each size. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Record current device size and datastore size. Diagram how a 500 GB LUN expanded to 700 GB can still show a 500 GB datastore until VMFS is grown. Use the wizard for inspection only.

- [ ] Inventory mounted filesystems on each available host. Match one datastore to its backing type and compare its UUID across hosts.

**ESXi 8 shell · read only**
```sh
esxcli storage filesystem list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q22|Q22]], [[Practice bank#Q23|Q23]], [[Practice bank#Q24|Q24]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can a VM fail to move to a host with an identically named local datastore?

> [!success]- Reveal after answering
> The underlying files differ. Check shared access or include a storage migration.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
