[[W03D1 - Build a vSAN cluster|← Lesson]] · [[W03D1 - Build a vSAN cluster.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week plan]]

# Practice · Build a vSAN cluster

Week 3 · Day 1 · 120 minutes of practice

## 60 min · Choose an architecture before claiming disks

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Record host models, boot devices, free drives and network adapters. Check the VMware compatibility guide for the intended architecture and version.
2. In a lab cluster inspect Configure → vSAN → Services and Disk Management. If unconfigured, review the enablement workflow without claiming disks.
3. Map a vSAN-enabled VMkernel endpoint on every data host. Describe separate checks for connectivity, disk eligibility and cluster health.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Three hosts have supported storage networking. One has only a boot disk. A second has an unverified controller. A proposal counts all three as eligible data hosts.

> [!success]- Expected result and reasoning
> Stop before claiming disks. One host lacks eligible storage and the other needs compatibility evidence. Management reachability does not resolve either condition.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 17|Ticket 17]]. Use the balance for the task below.

Prepare a go or stop checklist and draw separate OSA and ESA layouts for one qualified host.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W03D1 - Build a vSAN cluster.excalidraw|Open the W03D1 Excalidraw canvas]]
> Compare a three-host cluster with two data hosts and a witness. Mark the storage network. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw both topologies and identify where witness traffic travels. On your lab inventory mark which disks are occupied and which devices would need qualification.

**ESXi 8 shell · read only**
```sh
esxcli storage core device list
```
Compare with the client. See [[Lab reference]].

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 21|card 21]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q31|Q31]], [[Practice bank#Q32|Q32]], [[Practice bank#Q33|Q33]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Can an arbitrary all-flash host use ESA?

> [!success]- Reveal after answering
> Flash alone is insufficient. Verify the supported platform and device combination.

Why check connectivity before storage claims?

> [!success]- Reveal after answering
> Hosts need a functioning cluster network to participate and distribute objects.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W03D1 - Build a vSAN cluster|the lesson]] to update **done** and **revisit**. [[W03D2 - Quorum and rack failures|Next session →]]
