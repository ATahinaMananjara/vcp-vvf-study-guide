[[W06D2 - Centralized logs|← Lesson]] · [[W06D2 - Centralized logs.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week plan]]

# Practice · Centralized logs

Week 6 · Day 2 · 120 minutes of practice

## 60 min · Follow a message through ingestion

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Read the ESXi destination with the lesson command and inspect appliance forwarding separately. Record destination, transport and port without altering either endpoint.
2. In Logs inspect cluster status, ingestion endpoint, available storage and retention. Use a recent maintenance event with known source and timestamp as the reference.
3. Search the event by source and time. Compare raw host name and parsed fields. If using the fixture compare each expected source with actual messages.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> The receiver sees vc01 every minute. No esx02 messages appear. The host destination field is empty. Other hosts continue sending.

> [!success]- Expected result and reasoning
> Configure the missing host forwarding path through an approved change. Changing vCenter forwarding cannot substitute for a missing host source. Confirm arrival with a fresh event.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 38|Ticket 38]]. Use the balance for the task below.

Draw a redundant ingestion design and mark where a single hard-coded worker address can interrupt collection.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W06D2 - Centralized logs.excalidraw|Open the W06D2 Excalidraw canvas]]
> Show separate syslog paths from vCenter and the ESXi hosts to the receiver. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Read the host syslog destination. Compare with the vCenter forwarding settings in VAMI. If no collector exists, draw the two independent paths.

- [ ] Compare a standalone node with a three-node design. Trace ESXi syslog to ingestion and search. Check the configured host destination.

**ESXi 8 shell · read only**
```sh
esxcli system syslog config get
```
Compare with the client. See [[Lab reference]].

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 46|card 46]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q79|Q79]], [[Practice bank#Q80|Q80]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid pointing all sources at a single worker?

> [!success]- Reveal after answering
> That worker becomes a single ingestion dependency.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W06D2 - Centralized logs|the lesson]] to update **done** and **revisit**. [[W06D3 - Correlate metrics and logs|Next session →]]
