---
course: VCP-VVF
session: 3
week: 1
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]] · [[W01D2 - Placement and resource controls|← Previous]] · [[W01D4 - Guest operations and recovery|Next →]]

# Choose VM hardware

Week 1 · Day 3 · 60 minutes · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose virtual hardware that both the guest and the destination host support.

**What hardware does a VM actually need?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 15 min · Learn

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

## 25 min · Lab

- [ ] Inspect a powered-off VM’s adapter, SCSI controller, provisioning type and hot-add options. Record one driver dependency. Cancel edits. Estimate the shortfall if a thin disk grows 30 GB with only 12 GB free.

- [ ] Create a powered-off disposable VM with one vCPU, 2 GB RAM, a thin disk and a disconnected NIC. Record compatibility and placement. Remove only your disposable VM after review.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q7|Q7]], [[Practice bank#Q8|Q8]], [[Practice bank#Q9|Q9]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid automatically choosing the newest virtual hardware?

> [!success]- Reveal after answering
> Older destination hosts may be unable to power it on.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
