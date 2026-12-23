---
course: VCP-VVF
session: 4
week: 1
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]]

# Guest operations and recovery

Week 1 · Day 4 · 20 min lesson + 40 min practice · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose shutdown, snapshot deletion, reversion or backup recovery based on which changes must survive.

**What happens when you press Shut Down or take a snapshot?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D3 - Choose VM hardware|Choose VM hardware]].

## 15 min · Learn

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

## Continue

**[[W01D4 - Practice|Open today’s practice →]]** · [[W01D4 - Guest operations and recovery.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
