[[W08D1 - Automation and migration|← Lesson]] · [[W08D1 - Automation and migration.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week plan]]

# Practice · Automation and migration

Week 8 · Day 1 · 120 minutes of practice

## 60 min · Orchestrate a safe migration

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. In the migration wizard for a scratch VM choose both compute and storage when local storage is inaccessible on the target. Review CPU features, EVC, network mapping and policy compatibility. Cancel at summary.
2. Draft an Orchestrator workflow with VM identifier, target and request ID. Add a lookup, validation decision, approval, move action and result check. Record what is stored before a retry.
3. Replay a simulated timeout between move completion and result logging. Inspect the actual placement first. Compare a duplicate request with a new request for a different destination.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Request R17 records started. The VM is already on target B and datastore Y. The expected tag is absent. Source A is empty.

> [!success]- Expected result and reasoning
> Reconcile identity, confirm target and apply only the missing approved tag. Record success under R17. Repeating the move or clone is unnecessary.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 49|Ticket 49]]. Use the balance for the task below.

Document the failure branch when the target has a different CPU vendor. Explain why EVC cannot bridge vendors.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W08D1 - Automation and migration.excalidraw|Open the W08D1 Excalidraw canvas]]
> Draw validation, approval, clone and tagging. Add the retry branch after a timeout. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draft a workflow that checks EVC, VM overrides, network mapping and storage before migration. Add a stop condition for insufficient capacity and a safe retry after a partial move.

- [ ] Draw a VM request with quota validation, approval, clone, tagging and result logging. Add a lookup for previous requests before retrying.

- [ ] Plan a move of a VM on local VMFS with a VLAN-backed NIC to another host. List prechecks, migration type and postchecks.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 57|card 57]], [[Retrieval deck#Card 58|card 58]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q97|Q97]], [[Practice bank#Q98|Q98]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

A clone succeeded but tagging failed. What should a retry do?

> [!success]- Reveal after answering
> Locate the existing VM by request identity and resume tagging to avoid a duplicate.

Can a compute-only migration solve inaccessible local storage?

> [!success]- Reveal after answering
> No. Include storage relocation and verify destination network mapping.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W08D1 - Automation and migration|the lesson]] to update **done** and **revisit**. [[W08D2 - Tenant and monitoring capstone|Next session →]]
