[[W07D4 - Storage performance|← Lesson]] · [[W07D4 - Storage performance.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week plan]]

# Practice · Storage performance

Week 7 · Day 4 · 120 minutes of practice

## 60 min · Investigate storage latency

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. In VCF Storage Operations or the cluster’s vSAN performance view select the affected cluster and time window. Record health, capacity, IOPS, latency and active resync.
2. Follow the VM to its datastore and object placement. Compare an unaffected peer. Align sample units and intervals before comparing frontend and backend demand.
3. Use the workbook to compute throughput at 4 KiB and 64 KiB for the same rate. Test whether a resync starts before the symptom and involves the affected storage.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> At 2000 IOPS requests grow from 4 to 64 KiB. Latency rises before scheduled resync. Only one VM shows the larger sizes.

> [!success]- Expected result and reasoning
> Throughput grows from about 7.81 to 125 MiB/s. Resync starts too late to explain onset. Compare queue depth and VM workload before assigning causality.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 46|Ticket 46]]. Use the balance for the task below.

Build a timeline and list a measurement that would contradict your preferred cause.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W07D4 - Storage performance.excalidraw|Open the W07D4 Excalidraw canvas]]
> Plot the same IOPS with two different request sizes. Label throughput and latency separately. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Sketch two equal-IOPS workloads with different request sizes. Identify which has higher throughput and which additional measurement would expose delay.

- [ ] Trace a VM to its vSAN datastore and cluster. Align latency, IOPS, free space and resync activity across a common interval.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 54|card 54]], [[Retrieval deck#Card 55|card 55]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q93|Q93]], [[Practice bank#Q94|Q94]]. Explain each answer before revealing it.

- [ ] Explain the decision below from memory. Then compare your answer.

What would weaken a resync explanation for latency?

> [!success]- Reveal after answering
> The latency predates the resync or occurs on an unrelated cluster.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W07D4 - Storage performance|the lesson]] to update **done** and **revisit**. [[W07D5 - Guest visibility and compliance|Next session →]]
