---
course: VCP-VVF
session: 33
hours: 3
week: 7
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]]

# Cost allocation

Week 7 · Day 3 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W07D2 - Policies and thresholds]], [[W06D5 - Content packs and dashboards]], [[W06D1 - Analytics architecture]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Calculate the charge and explain how missing ownership tags affect allocation.

**Who pays for a VM that sits idle?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D2 - Placement and resource controls|Placement and resource controls]].

## 30 min · Learn

### What the terms mean

Cost describes resources consumed or expenses incurred by the provider. Price is the amount charged to a consumer. A rate needs a unit, such as dollars per allocated vCPU per day. Multiplying by the number of units gives a charge.

### How it works

An allocation model bills for resources assigned. A consumption model bills for measured use. Under allocation the customer pays for a provisioned machine even when the guest is idle. A consumption calculation needs reliable usage samples.

A tag is a label attached to an inventory object. Grouping by an ownership tag links a workload to a business unit. Showback presents the amount for visibility. Chargeback actually assigns the expense to that unit.

### Where you use it

Four allocated vCPUs for five days produce 20 vCPU-days. At two dollars per vCPU-day the charge is 40 dollars. If the VM has no owner tag, the total can be correct while the department report is wrong.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Cost and price

Cost models provider expenses. Price applies a consumer rate. Allocation and usage produce different bills.

#### Decision guide

- A cost model estimates provider expense.

- A price model sets consumer charges.

- Business unit allocation depends on consistent tags or group membership.

- Missing ownership can leave costs unallocated and overlapping groups can double count them.

## 20 min · Reference diagram

Provider cost drivers can include hardware, facilities and operations expenses. Allocation assigns cost to objects. A price specifies what a consumer is billed. Showback displays consumption. Chargeback applies a financial allocation to a business unit.

```mermaid
flowchart TD
    N0["Cost drivers"] --> N1["Provider cost"] --> N2["Comparison"]
    N3["Usage or allocation"] --> N4["Price"] --> N2["Comparison"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W07D3 - Cost allocation.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Overview of Cost Drivers](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/cost-and-capacity-management/business-management/overview-of-cost-drivers.html) · [[Blueprint evidence map]]

## Continue

**[[W07D3 - Practice|Open today’s practice →]]** · [[W07D3 - Cost allocation.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
