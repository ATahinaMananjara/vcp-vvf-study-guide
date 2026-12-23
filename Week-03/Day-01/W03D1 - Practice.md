[[W03D1 - Build a vSAN cluster|← Lesson]] · [[W03D1 - Build a vSAN cluster.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week plan]]

# Practice · Build a vSAN cluster

Week 3 · Day 1 · 40 minutes

## 25 min · Lab

> [!example] [[W03D1 - Build a vSAN cluster.excalidraw|Open the W03D1 Excalidraw canvas]]
> Compare a three-host cluster with two data hosts and a witness. Mark the storage network. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw both topologies and identify where witness traffic travels. On your lab inventory mark which disks are occupied and which devices would need qualification.

**ESXi 8 shell · read only**
```sh
esxcli storage core device list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q31|Q31]], [[Practice bank#Q32|Q32]], [[Practice bank#Q33|Q33]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Can an arbitrary all-flash host use ESA?

> [!success]- Reveal after answering
> Flash alone is insufficient. Verify the supported platform and device combination.

Why check connectivity before storage claims?

> [!success]- Reveal after answering
> Hosts need a functioning cluster network to participate and distribute objects.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W03D1 - Build a vSAN cluster|the lesson]] to update **done** and **revisit**. [[W03D2 - Quorum and rack failures|Next session →]]
