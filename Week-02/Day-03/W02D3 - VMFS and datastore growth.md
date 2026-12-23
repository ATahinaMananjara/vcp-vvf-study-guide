---
course: VCP-VVF
session: 8
hours: 3
week: 2
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# VMFS and datastore growth

Week 2 · Day 3 · 3 hours · Objectives 2.3

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W02D2 - VMkernel and switching]], [[W01D5 - Templates and encryption]], [[W01D1 - Host and appliance]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Identify which storage layer still needs expansion after the underlying device grows.

**Where does a virtual disk live?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D3 - Choose VM hardware|Choose VM hardware]].

## 30 min · Learn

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

## 20 min · Reference diagram

A storage array presents a block device. ESXi can place VMFS on that device. A VM disk occupies space on a datastore, and partitions inside the guest divide its virtual disk. Extending one layer does not automatically extend all the others.

```mermaid
flowchart TD
    N0["Guest filesystem"] --> N1["Virtual disk"] --> N2["VMFS"] --> N3["LUN"]
    N4["NFS datastore"] --> N5["File export"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W02D3 - VMFS and datastore growth.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [vSphere VMFS Datastore Concepts and Operations](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/working-with-datastores-in-vsphere-storage-environment/vsphere-vmfs-datastore-concepts-and-operations.html) · [Rescan Operations for ESX Storage](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/managing-esxi-storage-devices/rescan-operations-for-esxi-storage.html) · [[Blueprint evidence map]]

## Continue

**[[W02D3 - Practice|Open today’s practice →]]** · [[W02D3 - VMFS and datastore growth.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
