[[W03D2 - Quorum and rack failures|← Lesson]] · [[W03D2 - Quorum and rack failures.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week plan]]

# Practice · Quorum and rack failures

Week 3 · Day 2 · 40 minutes

## 25 min · Lab

> [!example] [[W03D2 - Quorum and rack failures.excalidraw|Open the W03D2 Excalidraw canvas]]
> Draw three votes. Cross out the witness, then draw a partition between the data nodes. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw two data votes and a witness vote. First remove the witness, then isolate a data node. Write when a majority disappears.

- [ ] Draw a simple two-replica mirror with a witness across three fault domains. Cross out each domain in turn and count remaining votes assuming one each.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q34|Q34]], [[Practice bank#Q35|Q35]], [[Practice bank#Q36|Q36]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Can a lone intact replica with one of three votes serve writes?

> [!success]- Reveal after answering
> No. It lacks a majority even though it contains data.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W03D2 - Quorum and rack failures|the lesson]] to update **done** and **revisit**. [[W03D3 - Mirrors and parity|Next session →]]
