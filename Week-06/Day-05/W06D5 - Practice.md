[[W06D5 - Content packs and dashboards|← Lesson]] · [[W06D5 - Content packs and dashboards.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week plan]]

# Practice · Content packs and dashboards

Week 6 · Day 5 · 120 minutes of practice

## 60 min · Publish a useful log view

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Create a private dashboard or draw one. Use the same saved failure search for a time trend and a client ranking. Set explicit time bounds.
2. Group failures by client, show counts and inspect the raw events for the top row. Identify how a missing client field would be handled.
3. Compare the owner and intended reader roles without widening access. In simulation restrict the reader to branch A and recompute the result.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> The owner sees events from A and B. A reader limited to A sees only A. Another panel expects a field absent from both raw messages.

> [!success]- Expected result and reasoning
> Scope explains the first difference. Missing extraction or incompatible content explains the second. Sharing a dashboard does not create source access.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 41|Ticket 41]]. Use the balance for the task below.

Save the dashboard layout and expected viewer counts. Remove the temporary dashboard if created.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W06D5 - Content packs and dashboards.excalidraw|Open the W06D5 Excalidraw canvas]]
> Sketch the dashboard and label the source query for each widget. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Design a dashboard pairing a failed-login trend with a host ranking. Mark which fields must exist and how you would check viewer permissions.

- [ ] Build a dashboard from the previous query with a time chart and host table. Specify a viewer group and check whether viewers can see underlying data.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 49|card 49]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q85|Q85]], [[Practice bank#Q86|Q86]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why might an administrator see events while a viewer sees none?

> [!success]- Reveal after answering
> Sharing the layout may leave source or dataset permissions restricted.


## 10 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W06D5 - Content packs and dashboards|the lesson]] to update **done** and **revisit**. [[W07D1 - Reports and dashboards|Next session →]]
