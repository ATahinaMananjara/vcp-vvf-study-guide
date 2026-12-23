---
course: VCP-VVF
session: 8
week: 2
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# VMFS and datastore growth

Week 2 · Day 3 · 20 min lesson + 40 min practice · Objectives 2.3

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

## Continue

**[[W02D3 - Practice|Open today’s practice →]]** · [[W02D3 - VMFS and datastore growth.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
