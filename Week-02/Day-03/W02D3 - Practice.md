[[W02D3 - VMFS and datastore growth|← Lesson]] · [[W02D3 - VMFS and datastore growth.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · VMFS and datastore growth

Week 2 · Day 3 · 120 minutes of practice

## 60 min · Trace storage capacity

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open Storage → Datastores → select a datastore → Summary. Record type, capacity, free space and connected hosts.
2. For VMFS, inspect device backing and compare the canonical identifier on each host. For NFS, compare the export and server instead.
3. Inspect the increase-capacity wizard if available. Distinguish growing an existing extent from adding a new one and cancel. Draw the subsequent guest-level steps separately.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Backing device 800 GB, VMFS 500 GB, guest virtual disk 100 GB, guest partition 60 GB. The guest needs another 20 GB.

> [!success]- Expected result and reasoning
> The guest already has 40 GB of virtual disk capacity beyond its partition if the remaining area is unallocated and adjacent. Check the guest partition map first. VMFS growth is a separate request.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 14|Ticket 14]]. Use the balance for the task below.

Label who owns each layer and describe when a rescan is needed. Do not format an existing device.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W02D3 - VMFS and datastore growth.excalidraw|Open the W02D3 Excalidraw canvas]]
> Nest the guest filesystem, virtual disk, VMFS datastore and underlying LUN. Label each size. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Record current device size and datastore size. Diagram how a 500 GB LUN expanded to 700 GB can still show a 500 GB datastore until VMFS is grown. Use the wizard for inspection only.

- [ ] Inventory mounted filesystems on each available host. Match one datastore to its backing type and compare its UUID across hosts.

**ESXi 8 shell · read only**
```sh
esxcli storage filesystem list
```
Compare with the client. See [[Lab reference]].

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 16|card 16]], [[Retrieval deck#Card 17|card 17]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q22|Q22]], [[Practice bank#Q23|Q23]], [[Practice bank#Q24|Q24]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can a VM fail to move to a host with an identically named local datastore?

> [!success]- Reveal after answering
> The underlying files differ. Check shared access or include a storage migration.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W02D3 - VMFS and datastore growth|the lesson]] to update **done** and **revisit**. [[W02D4 - iSCSI and multipathing|Next session →]]
