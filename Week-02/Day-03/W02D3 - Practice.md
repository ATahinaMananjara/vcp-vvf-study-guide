[[W02D3 - VMFS and datastore growth|← Lesson]] · [[W02D3 - VMFS and datastore growth.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · VMFS and datastore growth

Week 2 · Day 3 · 40 minutes

## 25 min · Lab

> [!example] [[W02D3 - VMFS and datastore growth.excalidraw|Open the W02D3 Excalidraw canvas]]
> Nest the guest filesystem, virtual disk, VMFS datastore and underlying LUN. Label each size. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Record current device size and datastore size. Diagram how a 500 GB LUN expanded to 700 GB can still show a 500 GB datastore until VMFS is grown. Use the wizard for inspection only.

- [ ] Inventory mounted filesystems on each available host. Match one datastore to its backing type and compare its UUID across hosts.

**ESXi 8 shell · read only**
```sh
esxcli storage filesystem list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q22|Q22]], [[Practice bank#Q23|Q23]], [[Practice bank#Q24|Q24]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can a VM fail to move to a host with an identically named local datastore?

> [!success]- Reveal after answering
> The underlying files differ. Check shared access or include a storage migration.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W02D3 - VMFS and datastore growth|the lesson]] to update **done** and **revisit**. [[W02D4 - iSCSI and multipathing|Next session →]]
