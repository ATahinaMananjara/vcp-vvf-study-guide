[[W01D4 - Guest operations and recovery|← Lesson]] · [[W01D4 - Guest operations and recovery.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Guest operations and recovery

Week 1 · Day 4 · 40 minutes

## 25 min · Lab

> [!example] Optional drawing
> Draw a snapshot chain and mark the current write target.

- [ ] Check Tools status and compare power options without shutting down. Inspect one datastore usage alarm and note its trigger and action. Use a snapshot only on a disposable VM.

- [ ] On an idle scratch VM check free space, take a snapshot without memory, identify it, delete it and confirm consolidation is clear. Trace a compute-only migration wizard to compatibility checks and cancel.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q10|Q10]], [[Practice bank#Q11|Q11]], [[Practice bank#Q12|Q12]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Which operation keeps changes made after the snapshot?

> [!success]- Reveal after answering
> Delete the snapshot. Revert would discard subsequent state.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W01D4 - Guest operations and recovery|the lesson]] to update **done** and **revisit**. [[W01D5 - Templates and encryption|Next session →]]
