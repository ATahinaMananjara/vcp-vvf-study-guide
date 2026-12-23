[[W07D3 - Cost allocation|← Lesson]] · [[W07D3 - Cost allocation.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week plan]]

# Practice · Cost allocation

Week 7 · Day 3 · 120 minutes of practice

## 60 min · Reconcile costs with tenant prices

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open cost configuration if available. Identify the currency, time period and whether rates use allocation or actual usage. Inspect a cost driver and a pricing rule without changing them.
2. Create an owner grouping from the sample data. Calculate each row before grouping, keep unassigned rows visible and compare total with the source.
3. Model a new owner tag for the missing VM. Explain why reassignment changes department totals while preserving the provider total. Compare with a consumption model.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Three VMs have 2, 4 and 2 allocated vCPUs for five days at 3 dollars per vCPU-day. Owners A, B and missing. Provider cost totals 90 dollars.

> [!success]- Expected result and reasoning
> Charges are 30, 60 and 30 dollars. An owner-only summary misses 30. Total charge is 120 and modeled margin is 30. Utilization does not enter this allocation price.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 45|Ticket 45]]. Use the balance for the task below.

Repeat with half the billable usage under a consumption rule. State the unit before calculating.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Connect each VM to its owner and show where the missing tag affects the total.

- [ ] Assign three VMs to two teams and leave one tag blank. Reconcile the report against the total before and after assigning ownership.

- [ ] Using an illustrative rate of $2 per allocated vCPU per day, price four vCPUs for five days. Compare with $30 provider cost.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 53|card 53]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q91|Q91]], [[Practice bank#Q92|Q92]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

A team pays $2 per allocated vCPU per day for four vCPUs over five days. Provider cost is $30. Compute the charge and margin. Does low utilization affect either under these assumptions?

> [!success]- Reveal after answering
> No. Allocation gives $40, or $10 above modeled cost.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W07D3 - Cost allocation|the lesson]] to update **done** and **revisit**. [[W07D4 - Storage performance|Next session →]]
