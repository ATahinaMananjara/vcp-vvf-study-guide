[[W01D2 - Placement and resource controls|← Lesson]] · [[W01D2 - Placement and resource controls.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Placement and resource controls

Week 1 · Day 2 · 40 minutes

## 25 min · Lab

> [!example] [[W01D2 - Placement and resource controls.excalidraw|Open the W01D2 Excalidraw canvas]]
> Draw the three hosts and mark where the reservations would fit after one fails. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Inspect resource allocation without changing it. Two equally busy VMs share a 6 GHz capped pool with 2 to 1 shares and no reservations. Predict 4 and 2 GHz under contention, then explain why a lone VM still cannot consume 8 GHz.

- [ ] Inspect cluster availability and DRS settings. Model three equal hosts with 24 GB usable each and 54 GB of reserved demand.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q4|Q4]], [[Practice bank#Q5|Q5]], [[Practice bank#Q6|Q6]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Three hosts each have 24 GB usable memory. VMs reserve 54 GB in total. One host fails. Can the remaining hosts meet the reservations? Show the shortfall.

> [!success]- Reveal after answering
> No. They have 48 GB before any additional overhead. Reduce demand or add capacity.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W01D2 - Placement and resource controls|the lesson]] to update **done** and **revisit**. [[W01D3 - Choose VM hardware|Next session →]]
