---
course: VCP-VVF
session: 36
hours: 3
week: 8
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week 8]]

# Automation and migration

Week 8 · Day 1 · 3 hours · Objectives 4.4 2.2

> [!info] Lab setup
> vSphere 8 migration checks. Diagram Orchestrator if absent.

## 10 min · Recall and predict

From memory, revisit [[W07D5 - Guest visibility and compliance]], [[W07D3 - Cost allocation]], [[W06D4 - Explore Logs]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Select a migration method and identify which workflow steps are safe to retry.

**How do you move a running workload without losing its state?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D2 - VMkernel and switching|VMkernel and switching]].

## 30 min · Learn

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

## 20 min · Reference diagram

An Orchestrator workflow accepts typed inputs and passes outputs between actions. A decision can branch on compatibility. A workflow run records execution state. Idempotence means retrying reaches the intended state without creating additional side effects.

```mermaid
flowchart TD
    N0["Request"] --> N1["Validation"] --> N2["Approval"] --> N3["Action"] --> N4["Verification"]
    N5["Timeout"] --> N6["Lookup by request ID"] --> N7["Resume"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W08D1 - Automation and migration.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Mixed lab.** vSphere 8 supports the inventory checks. Use the workbook for missing Supervisor, monitoring or Orchestrator infrastructure.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [vSphere Virtual Machines Migration](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vcenter-and-host-management/migrating-virtual-machines.html) · [Key Workflow Concepts](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/configuration-of-vmware-cloud-foundation-operations-orchestrator/developing-workflows-with-vcf-operations-orchestrator/vcfoo-key-workflow-concepts.html) · [[Blueprint evidence map]]

## Continue

**[[W08D1 - Practice|Open today’s practice →]]** · [[W08D1 - Automation and migration.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
