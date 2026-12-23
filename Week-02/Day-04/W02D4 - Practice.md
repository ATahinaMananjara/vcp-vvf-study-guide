[[W02D4 - iSCSI and multipathing|← Lesson]] · [[W02D4 - iSCSI and multipathing.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · iSCSI and multipathing

Week 2 · Day 4 · 40 minutes

## 25 min · Lab

> [!example] [[W02D4 - iSCSI and multipathing.excalidraw|Open the W02D4 Excalidraw canvas]]
> Draw two paths to one device. Circle every component shared by both paths. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Open a storage device’s path view. Record its owning plugin, path policy and active paths. If local only, sketch two network paths to one target and explain what remains when one fails.

- [ ] Match one extent to its device and count working paths. If you have only NFS, diagram two initiators reaching a single LUN.

**ESXi 8 shell · read only**
```sh
esxcli storage core path list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q25|Q25]], [[Practice bank#Q26|Q26]], [[Practice bank#Q27|Q27]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Do four paths imply four usable disks?

> [!success]- Reveal after answering
> No. Group paths by device identifier.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W02D4 - iSCSI and multipathing|the lesson]] to update **done** and **revisit**. [[W02D5 - Policy decisions|Next session →]]
