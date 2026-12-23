[[W08D1 - Automation and migration|← Lesson]] · [[W08D1 - Automation and migration.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week plan]]

# Practice · Automation and migration

Week 8 · Day 1 · 40 minutes

## 25 min · Lab

> [!example] [[W08D1 - Automation and migration.excalidraw|Open the W08D1 Excalidraw canvas]]
> Draw validation, approval, clone and tagging. Add the retry branch after a timeout. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draft a workflow that checks EVC, VM overrides, network mapping and storage before migration. Add a stop condition for insufficient capacity and a safe retry after a partial move.

- [ ] Draw a VM request with quota validation, approval, clone, tagging and result logging. Add a lookup for previous requests before retrying.

- [ ] Plan a move of a VM on local VMFS with a VLAN-backed NIC to another host. List prechecks, migration type and postchecks.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q97|Q97]], [[Practice bank#Q98|Q98]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

A clone succeeded but tagging failed. What should a retry do?

> [!success]- Reveal after answering
> Locate the existing VM by request identity and resume tagging to avoid a duplicate.

Can a compute-only migration solve inaccessible local storage?

> [!success]- Reveal after answering
> No. Include storage relocation and verify destination network mapping.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W08D1 - Automation and migration|the lesson]] to update **done** and **revisit**. [[W08D2 - Tenant and monitoring capstone|Next session →]]
