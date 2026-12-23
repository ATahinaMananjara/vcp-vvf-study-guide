---
course: VCP-VVF
session: 3
hours: 3
week: 1
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]]

# Choose VM hardware

Week 1 · Day 3 · 3 hours · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W01D2 - Placement and resource controls]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose virtual hardware that both the guest and the destination host support.

**What hardware does a VM actually need?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 30 min · Learn

### What the terms mean

A virtual device is a software interface that the guest treats as hardware. A driver is the guest software that knows how to use it. The VM compatibility level determines which virtual hardware features the host can present.

### How it works

An emulated device imitates familiar hardware so an existing driver can talk to it. A paravirtualized device uses a driver designed for virtualization. VMXNET3 handles network traffic. VMware Paravirtual SCSI (PVSCSI) carries disk requests. SCSI means Small Computer System Interface.

A virtual disk has a size visible to the guest and a separate amount of storage occupied on the host. Thin provisioning allocates space as writes arrive. Thick provisioning allocates the full capacity upfront. Zeroing prepares blocks before guest data is written.

### Where you use it

A 100 GB thin disk may occupy 12 GB today. The guest can believe it has space even when the shared storage is nearly full. Check both views before expanding the VM.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Build a VM

Guest type influences defaults. Compatibility determines which hosts can run the VM. Thin disks grow as data is written.

#### Decision guide

- Compare the guest support matrix, virtual hardware version and ESXi limits before choosing vCPU count.

- CPU and memory hot add require compatible guests and settings enabled beforehand.

- Prefer VMXNET3 for networking and PVSCSI for demanding disk I/O when drivers are available.

- Thick lazy zeroed reserves the full disk immediately and zeros blocks on first write.

- Thin disks can stall writes or pause a VM when the datastore fills.

## 20 min · Reference diagram

A VM configuration records virtual hardware and references to files. Sockets and cores describe the topology visible to the guest. CPU count is separate from guaranteed scheduling time. A driver must be available during installation if the boot disk relies on it.

```mermaid
flowchart TD
    N0["Guest driver"] --> N1["Virtual controller"] --> N2["VMDK"] --> N3["Datastore"]
    N4["ESXi version"] --> N5["VM compatibility"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W01D3 - Choose VM hardware.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Configuring Virtual Machine Hardware](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-virtual-machine-administration/configuring-virtual-machine-hardware.html) · [Virtual Disk Thin Provisioning with vSphere Storage](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/storage-provisioning-and-space-reclamation-in-vsphere/virtual-disk-thin-provisioning-in-vsphere.html) · [[Blueprint evidence map]]

## Continue

**[[W01D3 - Practice|Open today’s practice →]]** · [[W01D3 - Choose VM hardware.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
