---
course: VCP-VVF
session: 4
hours: 3
week: 1
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]]

# Guest operations and recovery

Week 1 · Day 4 · 3 hours · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W01D3 - Choose VM hardware]], [[W01D1 - Host and appliance]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose shutdown, snapshot deletion, reversion or backup recovery based on which changes must survive.

**What happens when you press Shut Down or take a snapshot?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D3 - Choose VM hardware|Choose VM hardware]].

## 30 min · Learn

### What the terms mean

A guest shutdown asks the OS to stop applications and flush pending writes. VMware Tools is software installed inside the guest that carries that request. Cutting virtual power bypasses the guest’s normal shutdown process.

### How it works

A snapshot marks a point in a VM’s history. Subsequent disk writes go into a child file called a delta. Reads use the newest available version of each block, following the chain to older files when needed.

Reverting returns the VM to the saved point. Deleting a snapshot consolidates the necessary changes so the current state survives. A backup stores a recoverable copy independently. A snapshot chain can fail along with its underlying storage.

### Where you use it

Before a short software change, check free space and recovery options. If the change succeeds, consolidate the temporary snapshot. If the entire storage device is lost, recovery depends on a separate backup.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Day two operations

A snapshot retains a chain of disk changes. Deletion consolidates changes while revert returns to the captured state. A backup needs independent recovery.

#### Decision guide

- VMware Tools provides guest drivers, time synchronization and a channel for graceful Shut Down Guest OS.

- Power Off cuts virtual power.

- A snapshot captures a disk state and optionally memory.

- Long-lived delta chains consume space and increase I/O work.

- A linked clone depends on parent base disks and stores changes separately.

- A vCenter alarm evaluates conditions or events and can notify or trigger an action.

## 20 min · Reference diagram

A snapshot protects a point in the disk chain while a backup provides an independent recovery copy. A memory snapshot can resume execution state. Quiescing asks a supported guest to prepare the filesystem. Application consistency depends on the workload and backup integration.

```mermaid
flowchart TD
    N0["Base disk"] --> N1["Snapshot A"] --> N2["Current delta"]
    N3["Guest tools"] --> N4["Guest shutdown"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W01D4 - Guest operations and recovery.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Manage Virtual Machines With Snapshots](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-virtual-machine-administration/managing-virtual-machines/using-snapshots-to-manage-virtual-machines.html) · [[Blueprint evidence map]]

## Continue

**[[W01D4 - Practice|Open today’s practice →]]** · [[W01D4 - Guest operations and recovery.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
