[[W02D4 - iSCSI and multipathing|← Lesson]] · [[W02D4 - iSCSI and multipathing.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · iSCSI and multipathing

Week 2 · Day 4 · 120 minutes of practice

## 60 min · Find hidden single points of failure

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open the host storage adapters view. Locate software iSCSI if present and inspect discovery targets and associated network configuration. Leave bindings unchanged.
2. Open Storage Devices → select the device → Paths. Group rows by device identifier, then compare target portal, state and physical switch.
3. Trace active routes and mark any shared NIC, switch or target controller. Check the supported policy before proposing a path selection change.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Device naa.01 has two paths via switch S1. Device naa.02 has one via S2. Both paths to naa.01 are active.

> [!success]- Expected result and reasoning
> Two devices exist. S1 failure could remove both paths to naa.01 even while naa.02 remains reachable. Round Robin cannot repair this physical dependency.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 15|Ticket 15]]. Use the balance for the task below.

Redraw naa.01 using independent paths and state which failures would still be shared.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W02D4 - iSCSI and multipathing.excalidraw|Open the W02D4 Excalidraw canvas]]
> Draw two paths to one device. Circle every component shared by both paths. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Open a storage device’s path view. Record its owning plugin, path policy and active paths. If local only, sketch two network paths to one target and explain what remains when one fails.

- [ ] Match one extent to its device and count working paths. If you have only NFS, diagram two initiators reaching a single LUN.

**ESXi 8 shell · read only**
```sh
esxcli storage core path list
```
Compare with the client. See [[Lab reference]].

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 18|card 18]], [[Retrieval deck#Card 19|card 19]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q25|Q25]], [[Practice bank#Q26|Q26]], [[Practice bank#Q27|Q27]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Do four paths imply four usable disks?

> [!success]- Reveal after answering
> No. Group paths by device identifier.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W02D4 - iSCSI and multipathing|the lesson]] to update **done** and **revisit**. [[W02D5 - Policy decisions|Next session →]]
