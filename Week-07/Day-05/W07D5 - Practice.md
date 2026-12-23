[[W07D5 - Guest visibility and compliance|← Lesson]] · [[W07D5 - Guest visibility and compliance.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week plan]]

# Practice · Guest visibility and compliance

Week 7 · Day 5 · 120 minutes of practice

## 60 min · Separate performance evidence from compliance evidence

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Select the lab integration and inspect prerequisites for discovery, guest access and supported monitoring. Identify the web-to-database relationship and the newest guest metric timestamp.
2. Compare request latency and service availability. In compliance views choose an applicable benchmark, inspect one failed control and record the affected object, recommended change and collection time.
3. Use a mock change ticket to assign an owner, exception expiry and reassessment. Do not apply a benchmark wholesale. Distinguish a stale result from a confirmed pass.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Web process is present, requests time out, DB agent last reported yesterday. A host passed its control before being rebuilt today.

> [!success]- Expected result and reasoning
> Verify database telemetry and current connectivity before resizing. Recollect the rebuilt host state before declaring compliance. A discovered service does not establish performance.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 47|Ticket 47]], [[Incident workshop#Ticket 48|Ticket 48]]. Use the balance for the task below.

Provide a service dependency diagram and a control record with evidence, owner and retest date.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W07D5 - Guest visibility and compliance.excalidraw|Open the W07D5 Excalidraw canvas]]
> Trace a request from the web VM to its database. Mark which metrics come from inside each guest. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Trace a web server to its database and record the age of guest metrics. Decide whether to resize if guest data stopped yesterday. Record one security control and evidence owner.

- [ ] Map a web VM to a database. Plan discovery prerequisites, select an application metric and compare it to guest CPU over time.

- [ ] Select a hardening benchmark applicable to your build. Inspect one host service against a control. Record observed state, exception owner and reassessment date.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 56|card 56]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q95|Q95]], [[Practice bank#Q96|Q96]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Does discovering a database service prove queries are fast?

> [!success]- Reveal after answering
> No. Check query latency or equivalent application telemetry.

Why avoid declaring compliance after one passing control?

> [!success]- Reveal after answering
> Other controls or objects may remain unassessed.


## 10 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W07D5 - Guest visibility and compliance|the lesson]] to update **done** and **revisit**. [[W08D1 - Automation and migration|Next session →]]
