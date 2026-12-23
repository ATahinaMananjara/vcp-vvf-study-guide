[[W03D4 - Maintenance and resync|← Lesson]] · [[W03D4 - Maintenance and resync.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week plan]]

# Practice · Maintenance and resync

Week 3 · Day 4 · 120 minutes of practice

## 60 min · Approve or postpone maintenance

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open a vSAN cluster → Monitor → Resyncing Objects and Skyline Health. Record backlog and degraded objects.
2. Inspect a maintenance precheck or model the decision offline. Compare full data migration, ensure accessibility and no data migration against the expected absence.
3. For permanent retirement require available destinations and room for data. For a brief outage explain the reduced-protection window and how you will close it.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> A host holds 280 GB to evacuate. Only 240 GB is eligible elsewhere. Another host has an active rebuild.

> [!success]- Expected result and reasoning
> Postpone full evacuation. At least 40 GB is missing before additional overhead, and the rebuild increases exposure. A quicker mode does not restore the missing protection.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 20|Ticket 20]]. Use the balance for the task below.

Record stop conditions and the post-maintenance checks. Do not enter maintenance just to generate a fault.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W03D4 - Maintenance and resync.excalidraw|Open the W03D4 Excalidraw canvas]]
> Mark where each component will move before you retire a host. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Write a go or stop decision for a second host entering maintenance while the first is still resynchronizing. Identify the health evidence needed to proceed.

- [ ] Make a maintenance precheck sheet with health, resync backlog, spare space and fault domains. Select a mode for permanent retirement.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 24|card 24]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q40|Q40]], [[Practice bank#Q41|Q41]], [[Practice bank#Q42|Q42]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why prefer full evacuation for retirement?

> [!success]- Reveal after answering
> The host will not return. Move components and confirm policy compliance before removal.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W03D4 - Maintenance and resync|the lesson]] to update **done** and **revisit**. [[W03D5 - Efficiency and capacity|Next session →]]
