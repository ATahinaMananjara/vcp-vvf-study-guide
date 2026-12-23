---
course: VCP-VVF
session: 33
week: 7
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]] · [[W07D2 - Policies and thresholds|← Previous]] · [[W07D4 - Storage performance|Next →]]

# Cost allocation

Week 7 · Day 3 · 60 minutes · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 5 min · Start with a problem

> [!goal] Exam target
> Calculate the charge and explain how missing ownership tags affect allocation.

**Who pays for a VM that sits idle?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D2 - Placement and resource controls|Placement and resource controls]].

## 15 min · Learn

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

## 25 min · Lab

- [ ] Assign three VMs to two teams and leave one tag blank. Reconcile the report against the total before and after assigning ownership.

- [ ] Using an illustrative rate of $2 per allocated vCPU per day, price four vCPUs for five days. Compare with $30 provider cost.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q91|Q91]], [[Practice bank#Q92|Q92]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

A team pays $2 per allocated vCPU per day for four vCPUs over five days. Provider cost is $30. Compute the charge and margin. Does low utilization affect either under these assumptions?

> [!success]- Reveal after answering
> No. Allocation gives $40, or $10 above modeled cost.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
