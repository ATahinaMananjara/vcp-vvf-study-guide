[[W07D1 - Reports and dashboards|← Lesson]] · [[W07D1 - Reports and dashboards.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week plan]]

# Practice · Reports and dashboards

Week 7 · Day 1 · 120 minutes of practice

## 60 min · Build a report and an interactive investigation

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. In the Operations content area create a private VM list view. Add name, peak CPU and mean memory usage over the same interval. Preview against a small cluster and compare with the fixture.
2. Add the view to a report template. Preview an export and specify weekly frequency and timezone. Do not enable external delivery. Check whether a peak disappears if you replace maximum with mean.
3. Create a private dashboard with a cluster selector, VM list and receiving performance chart. Connect their interactions. Switch clusters and verify that the displayed VM changes.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Cluster East contains app01 and db01. West contains web02. Selecting West changes the list but the chart still shows db01.

> [!success]- Expected result and reasoning
> The selector-to-list connection works. Inspect list-to-chart interaction, fixed inputs and selected object. A report schedule cannot fix an interactive binding.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 42|Ticket 42]]. Use the balance for the task below.

Capture the preview and selection evidence, then remove scratch widgets and templates or keep them private.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W07D1 - Reports and dashboards.excalidraw|Open the W07D1 Excalidraw canvas]]
> Connect the selector to its receiving widgets. Label the data source for the report. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Design a weekly peak CPU report and one interactive chart from the same VM set. Change the selected cluster and describe which output should refresh.

- [ ] Design a VM list with seven-day peak CPU and mean memory use. Add a cluster filter, preview, and draft a weekly report schedule.

- [ ] Create a cluster selector, dependent VM list and CPU trend. Define interactions and share with a read-only group. Change the selection to check scope.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 50|card 50]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q87|Q87]], [[Practice bank#Q88|Q88]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why include peak alongside average?

> [!success]- Reveal after answering
> Short saturation periods can disappear in a mean.

Why does a chart stay on the original cluster?

> [!success]- Reveal after answering
> Check its input interaction and any fixed object configuration.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W07D1 - Reports and dashboards|the lesson]] to update **done** and **revisit**. [[W07D2 - Policies and thresholds|Next session →]]
