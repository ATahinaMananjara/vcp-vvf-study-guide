[[W06D1 - Analytics architecture|← Lesson]] · [[W06D1 - Analytics architecture.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week plan]]

# Practice · Analytics architecture

Week 6 · Day 1 · 120 minutes of practice

## 60 min · Locate a collection fault

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Use the Operations workbook. Inventory sources, collector groups, last samples and account status. Identify shared dependencies for the remote systems.
2. In a sandbox Operations instance locate the vCenter account under Integrations or Accounts. Inspect endpoint, assigned collector and certificate. Use the connection check if authorized and inspect collection state.
3. Compare source timestamps with a second site and the configured interval. Confirm that a recovered connection produces a new sample. Separate connection success from historical data continuity.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> At 10:20 two branch accounts last reported 10:00 through P1. Headquarters last reported 10:20 through P2. Collection interval is five minutes.

> [!success]- Expected result and reasoning
> Start with the P1 path and common branch dependencies. A primary failure affecting the entire cluster is less consistent with current P2 data. Missing samples alone cannot distinguish DNS from collector outage.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 37|Ticket 37]]. Use the balance for the task below.

Record a falsifying observation, such as a third current source using P1. Preserve existing collector assignments.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W06D1 - Analytics architecture.excalidraw|Open the W06D1 Excalidraw canvas]]
> Draw a proxy in each site and highlight what stops reporting if one goes offline. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw two sites and one proxy per site. Mark which data stops arriving when one proxy goes offline and how you would confirm the scope.

- [ ] Sketch a small deployment and a redundant deployment. Add a remote vCenter account, collector assignment, credentials and trust checks.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 44|card 44]], [[Retrieval deck#Card 45|card 45]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q76|Q76]], [[Practice bank#Q77|Q77]], [[Practice bank#Q78|Q78]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Would adding a cloud proxy replace a failed analytics primary?

> [!success]- Reveal after answering
> No. Collection and analytics availability are separate concerns.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W06D1 - Analytics architecture|the lesson]] to update **done** and **revisit**. [[W06D2 - Centralized logs|Next session →]]
