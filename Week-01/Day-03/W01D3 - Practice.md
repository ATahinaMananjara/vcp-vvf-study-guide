[[W01D3 - Choose VM hardware|← Lesson]] · [[W01D3 - Choose VM hardware.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Choose VM hardware

Week 1 · Day 3 · 120 minutes of practice

## 60 min · Provision a disposable VM

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. On a sandbox host choose Virtual Machines → Create or register VM → Create a new virtual machine. Name it STUDY-EMPTY and choose a supported guest family and compatible hardware.
2. Choose a scratch datastore, one vCPU, 1 GB memory and a 4 GB thin disk. Keep the NIC disconnected. Review controller and provisioning selections before finishing.
3. Leave the VM off. Compare provisioned capacity with used space, inspect the configuration, and identify which hardware choice could prevent a move to an older host.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> A new virtual disk reports 4 GB in settings but the datastore has consumed much less. A second VM asks for a newer compatibility level than the target supports.

> [!success]- Expected result and reasoning
> Thin allocation explains the difference. The destination must support the chosen compatibility level even with enough storage. A missing guest driver is a separate boot issue.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 5|Ticket 5]]. Use the balance for the task below.

Save a redacted settings table and remove only STUDY-EMPTY after checking its identity. Repeat the calculation for ten full disks.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Label the CPU, memory, network adapter and disk controller of the proposed VM.

- [ ] Inspect a powered-off VM’s adapter, SCSI controller, provisioning type and hot-add options. Record one driver dependency. Cancel edits. Estimate the shortfall if a thin disk grows 30 GB with only 12 GB free.

- [ ] Create a powered-off disposable VM with one vCPU, 2 GB RAM, a thin disk and a disconnected NIC. Record compatibility and placement. Remove only your disposable VM after review.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 7|card 7]], [[Retrieval deck#Card 8|card 8]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q7|Q7]], [[Practice bank#Q8|Q8]], [[Practice bank#Q9|Q9]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid automatically choosing the newest virtual hardware?

> [!success]- Reveal after answering
> Older destination hosts may be unable to power it on.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W01D3 - Choose VM hardware|the lesson]] to update **done** and **revisit**. [[W01D4 - Guest operations and recovery|Next session →]]
