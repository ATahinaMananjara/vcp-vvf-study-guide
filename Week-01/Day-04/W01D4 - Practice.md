[[W01D4 - Guest operations and recovery|← Lesson]] · [[W01D4 - Guest operations and recovery.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Guest operations and recovery

Week 1 · Day 4 · 120 minutes of practice

## 60 min · Reason about a snapshot chain

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. On a disposable test VM inspect VMware Tools, free datastore space and existing snapshots. Skip the live exercise if a backup is running or other snapshots exist.
2. Create a snapshot named STUDY-BEFORE without memory. In a test guest create a harmless file after the snapshot. Compare the snapshot manager and datastore usage.
3. Choose Delete for STUDY-BEFORE to retain current changes. Wait for the task to finish. Verify the new file exists and check for a consolidation warning.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> A snapshot is taken at 09:00. A document is created at 09:10. At 09:20 the patch is accepted and all current data must remain.

> [!success]- Expected result and reasoning
> Removing the snapshot retains the document. Reverting to 09:00 loses subsequent writes in the snapshot scope. Manual deletion of delta files can break the chain.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 6|Ticket 6]], [[Incident workshop#Ticket 7|Ticket 7]]. Use the balance for the task below.

Record final task status. Explain what would change if the datastore itself were lost.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Draw a snapshot chain and mark the current write target.

- [ ] Check Tools status and compare power options without shutting down. Inspect one datastore usage alarm and note its trigger and action. Use a snapshot only on a disposable VM.

- [ ] On an idle scratch VM check free space, take a snapshot without memory, identify it, delete it and confirm consolidation is clear. Trace a compute-only migration wizard to compatibility checks and cancel.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 9|card 9]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q10|Q10]], [[Practice bank#Q11|Q11]], [[Practice bank#Q12|Q12]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Which operation keeps changes made after the snapshot?

> [!success]- Reveal after answering
> Delete the snapshot. Revert would discard subsequent state.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W01D4 - Guest operations and recovery|the lesson]] to update **done** and **revisit**. [[W01D5 - Templates and encryption|Next session →]]
