---
course: VCP-VVF
session: 36
week: 8
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week 8]] · [[W07D5 - Guest visibility and compliance|← Previous]] · [[W08D2 - Tenant and monitoring capstone|Next →]]

# Automation and migration

Week 8 · Day 1 · 60 minutes · Objectives 2.2, 2.3, 2.4, 4.4

> [!info] Lab setup
> vSphere 8 migration checks. Diagram Orchestrator if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Select a migration method and identify which workflow steps are safe to retry.

**How do you move a running workload without losing its state?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D2 - VMkernel and switching|VMkernel and switching]].

## 15 min · Learn

### What the terms mean

A running VM has live state in memory and persistent state on storage. A compute migration transfers execution to another host. A storage migration changes where the disk files live. A move can require either or both.

### How it works

During a typical live migration, memory is copied while the source continues running. Pages changed during the copy may need to move again. A short handover transfers final state before execution resumes on the destination. The destination must support the guest’s CPU features and network.

An orchestration workflow coordinates multiple steps and tracks results. VCF Operations Orchestrator can connect inventory lookups, policy checks and approved actions. An idempotent retry recognizes work already done so it can safely resume.

### Where you use it

A move succeeds but the tagging step times out. Query the VM’s current host and tags using its stable identity. If placement is correct, resume the unfinished step. Repeating the entire move could create another interruption.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Orchestrate a request

Operations Orchestrator workflows connect inputs, decisions and actions across systems. Validation and error handling protect repeat runs.

#### Migration rehearsal

Migration depends on compatible compute, accessible storage and equivalent destination networking.

#### Decision guide

- vMotion moves running compute state.

- Storage vMotion relocates disks.

- Combine both when moving from inaccessible local storage.

- Enhanced vMotion Compatibility (EVC) presents a shared CPU feature baseline across supported generations of the same vendor.

- Fully automated DRS can evacuate eligible running VMs during maintenance when capacity and rules allow.

- Proactive HA uses provider warnings to avoid or evacuate degraded hosts before failure.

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


Mark **done** in Properties when finished. Use **revisit** for a retry.
