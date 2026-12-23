[[W02D5 - Policy decisions|← Lesson]] · [[W02D5 - Policy decisions.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · Policy decisions

Week 2 · Day 5 · 120 minutes of practice

## 60 min · Match requirements before placement

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open Policies and Profiles → VM Storage Policies. Select a policy and inspect its rules and compatible storage.
2. Inspect one test VM under Configure → Policies or its disk settings. Compare the policy assigned to VM home and each disk. Review compliance status.
3. Model a new disk with a redundancy requirement. Compare datastore candidates by capability first, then by remaining usable capacity.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> A supports the rule with 10 GB usable. B lacks it with 500 GB usable. C supports it with 80 GB usable. A disk needs 50 GB usable.

> [!success]- Expected result and reasoning
> Only C satisfies both constraints. If C loses protection the VM may still run while compliance fails. A new request can fail outright.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 16|Ticket 16]]. Use the balance for the task below.

Capture the elimination table and repeat assuming C is unavailable. Do not weaken a production policy to force placement.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Compare two datastores against the required capabilities and available space.

- [ ] Make a two-row decision table. A compatible datastore is full and a second has free space but lacks the required policy. Explain why neither currently satisfies the request.

- [ ] Inspect a VM disk policy and compatible datastores. Draft a migration decision when the target lacks a required capability.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 20|card 20]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q28|Q28]], [[Practice bank#Q29|Q29]], [[Practice bank#Q30|Q30]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can a datastore with ample free space be unsuitable?

> [!success]- Reveal after answering
> It may lack a policy requirement such as a particular resilience capability.


## 10 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W02D5 - Policy decisions|the lesson]] to update **done** and **revisit**. [[W03D1 - Build a vSAN cluster|Next session →]]
