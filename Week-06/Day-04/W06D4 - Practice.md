[[W06D4 - Explore Logs|← Lesson]] · [[W06D4 - Explore Logs.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week plan]]

# Practice · Explore Logs

Week 6 · Day 4 · 120 minutes of practice

## 60 min · Investigate authentication failures

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open Explore Logs or the local event fixture. Use the UTC interval defined in the workbook and find all authentication outcomes.
2. Filter for failures and group by originating client and by account. Compare with receiver host grouping and explain the different questions answered.
3. Inspect a message with missing extracted fields. Save both a broad text query and a stricter field query on paper or in a private view.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Four retry lines share a user. One other failure belongs to another user. A downstream receiver field is identical for both clients.

> [!success]- Expected result and reasoning
> Five failures involve two users. Receiver grouping collapses both clients. A missing parsed result can hide a raw failure, so reconcile raw and filtered counts.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 40|Ticket 40]]. Use the balance for the task below.

Deliver the query criteria, counts and one raw example with identifiers redacted.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Show how each filter narrows the initial event set.

- [ ] Write a search plan for three hosts over the last hour. Explain how a host filter applied too early could hide a shared issue.

- [ ] Search a 15-minute window for failed logins. Group by host, inspect a raw event and save the query. Compare with a preceding window.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 48|card 48]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q83|Q83]], [[Practice bank#Q84|Q84]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why might a search return zero matches despite a known event?

> [!success]- Reveal after answering
> Check clock skew, filters, source forwarding and retention before concluding absence.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W06D4 - Explore Logs|the lesson]] to update **done** and **revisit**. [[W06D5 - Content packs and dashboards|Next session →]]
