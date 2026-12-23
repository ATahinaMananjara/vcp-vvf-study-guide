[[W06D2 - Centralized logs|← Lesson]] · [[W06D2 - Centralized logs.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week plan]]

# Practice · Centralized logs

Week 6 · Day 2 · 40 minutes

## 25 min · Lab

> [!example] [[W06D2 - Centralized logs.excalidraw|Open the W06D2 Excalidraw canvas]]
> Show separate syslog paths from vCenter and the ESXi hosts to the receiver. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Read the host syslog destination. Compare with the vCenter forwarding settings in VAMI. If no collector exists, draw the two independent paths.

- [ ] Compare a standalone node with a three-node design. Trace ESXi syslog to ingestion and search. Check the configured host destination.

**ESXi 8 shell · read only**
```sh
esxcli system syslog config get
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q79|Q79]], [[Practice bank#Q80|Q80]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid pointing all sources at a single worker?

> [!success]- Reveal after answering
> That worker becomes a single ingestion dependency.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W06D2 - Centralized logs|the lesson]] to update **done** and **revisit**. [[W06D3 - Correlate metrics and logs|Next session →]]
