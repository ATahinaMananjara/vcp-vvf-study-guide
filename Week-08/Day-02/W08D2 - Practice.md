[[W08D2 - Tenant and monitoring capstone|← Lesson]] · [[W08D2 - Tenant and monitoring capstone.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week plan]]

# Practice · Tenant and monitoring capstone

Week 8 · Day 2 · 120 minutes of practice

## 60 min · Resolve two independent incidents

**Setup · 10 min.** Use [[Kubernetes workshop]] and [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Use the namespace and Operations fixtures. Establish which request works for a control user. Compare images and class bindings and note the first missing dependency.
2. Build a separate event timeline around certificate replacement. Compare endpoint identity, last collector success, source events and search window.
3. Write a service request that validates image availability, quota and collector state independently. Simulate the retry after each individual fix and describe the evidence still missing.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Tenant Blue sees no image v2. Tenant Red deploys v2. Blue has only v1 in its library. Both teams lost log visibility after renewal, but source logs continue.

> [!success]- Expected result and reasoning
> Correct Blue’s approved image binding independently. Verify new collector trust and a fresh source event. A new successful deployment alone does not prove log recovery.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 50|Ticket 50]]. Use the balance for the task below.

Submit a one-page handover with two causes, two independent validation steps and one least-privilege check.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W08D2 - Tenant and monitoring capstone.excalidraw|Open the W08D2 Excalidraw canvas]]
> Draw provisioning and telemetry as separate paths. Mark one fault on each. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Simulate a missing namespace image and a stale collector after certificate rotation. Write one confirming observation and one recovery check for each fault.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 59|card 59]], [[Retrieval deck#Card 60|card 60]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q99|Q99]], [[Practice bank#Q100|Q100]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

A tenant creates small VKS workers successfully but a larger VM class fails. What would you check before changing the tenant’s login permissions?

> [!success]- Reveal after answering
> Check permitted classes, quota and placement requirements for that size.

You repaired collector trust after vCenter certificate renewal. How would you demonstrate that log ingestion has resumed?

> [!success]- Reveal after answering
> A new expected event appears from the affected source after trust is restored.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W08D2 - Tenant and monitoring capstone|the lesson]] to update **done** and **revisit**. [[W08D3 - Review 1 to 20|Next session →]]
