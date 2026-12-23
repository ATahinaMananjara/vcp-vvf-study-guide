[[W02D2 - VMkernel and switching|← Lesson]] · [[W02D2 - VMkernel and switching.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · VMkernel and switching

Week 2 · Day 2 · 40 minutes

## 25 min · Lab

> [!example] [[W02D2 - VMkernel and switching.excalidraw|Open the W02D2 Excalidraw canvas]]
> Draw separate management and migration paths from each vmk to its physical uplink. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Build a before-and-after mapping for one vmk adapter and both uplinks. Mark a management fallback path. Leave physical and virtual switch settings unchanged.

**ESXi 8 shell · read only**
```sh
esxcli network ip interface list
```
Compare with the client. See [[Lab reference]].

**ESXi 8 shell · read only**
```sh
esxcli network vswitch standard list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q19|Q19]], [[Practice bank#Q20|Q20]], [[Practice bank#Q21|Q21]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Does a successful guest ping prove migration connectivity?

> [!success]- Reveal after answering
> No. The migration service uses its own selected VMkernel path.

Do identical standard port group names prove identical connectivity?

> [!success]- Reveal after answering
> No. Compare VLANs, uplink mappings and upstream trunks.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W02D2 - VMkernel and switching|the lesson]] to update **done** and **revisit**. [[W02D3 - VMFS and datastore growth|Next session →]]
