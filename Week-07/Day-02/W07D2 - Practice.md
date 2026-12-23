[[W07D2 - Policies and thresholds|← Lesson]] · [[W07D2 - Policies and thresholds.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week plan]]

# Practice · Policies and thresholds

Week 7 · Day 2 · 120 minutes of practice

## 60 min · Build an alert that distinguishes sustained pressure

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Create a paper or disabled lab symptom for CPU above 80 percent for three consecutive samples. Attach it to a VM alert definition with a recommendation to inspect demand and contention.
2. Choose a dedicated test group, inspect policy priority and identify which definition is effective for one VM. Draft a notification rule without sending a message.
3. Replay the workbook measurements in order. Reset the counter after any nonmatching sample. Compare with a one-sample trigger and define recovery as two consecutive samples below 70.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Values are 85, 70, 83, 90, 88, 68, 64. The local exercise treats an alert as active on the third match.

> [!success]- Expected result and reasoning
> The first isolated peak does not fire. The alert starts at sample five and clears at sample seven. Actual evaluation timing depends on collection and policy settings.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 43|Ticket 43]], [[Incident workshop#Ticket 44|Ticket 44]]. Use the balance for the task below.

Document the active interval, likely impact and action. Remove any temporary definitions created in the sandbox.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Trace a metric through a symptom, alert and notification.

- [ ] Compare a routine nightly 80 percent CPU peak with the same demand at an idle hour. Specify a policy group, symptom, duration, notification and recovery signal.

- [ ] Design a sustained high usage symptom, alert and recovery condition. Apply on paper to a test group and trace effective policy and notification filters.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 51|card 51]], [[Retrieval deck#Card 52|card 52]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q89|Q89]], [[Practice bank#Q90|Q90]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

An alert appears but no email arrives. Where next?

> [!success]- Reveal after answering
> Check notification matching and outbound configuration before changing the symptom.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W07D2 - Policies and thresholds|the lesson]] to update **done** and **revisit**. [[W07D3 - Cost allocation|Next session →]]
