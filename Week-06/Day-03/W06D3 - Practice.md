[[W06D3 - Correlate metrics and logs|← Lesson]] · [[W06D3 - Correlate metrics and logs.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 06 - Operations and Logs|Week plan]]

# Practice · Correlate metrics and logs

Week 6 · Day 3 · 120 minutes of practice

## 60 min · Build an incident timeline

**Setup · 10 min.** Use [[Operations workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Select one VM in vSphere Client → Monitor → Performance. Choose the interval around the complaint and record metric name, unit and sampling interval.
2. From Operations select the same object. Match its stable ID to the guest or infrastructure source. Search the corresponding Logs interval, allowing for time zone differences.
3. Use the Operations workbook to align measurements with the backup event. Compare one unaffected control object and look for a competing explanation.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> VM A latency rises at 10:05 UTC. A backup starts at 10:12 UTC. VM B shares the datastore but stays normal.

> [!success]- Expected result and reasoning
> The later backup cannot explain onset under synchronized clocks. Check object-specific demand and path differences. A normal peer weakens a datastore-wide theory.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 39|Ticket 39]]. Use the balance for the task below.

Save a three-column timeline of observation, inference and remaining uncertainty.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W06D3 - Correlate metrics and logs.excalidraw|Open the W06D3 Excalidraw canvas]]
> Align a measurement spike and a log event on a common timeline. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Choose a CPU spike and compare its time zone with a log event. Record what the evidence proves and one alternative explanation.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 47|card 47]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q81|Q81]], [[Practice bank#Q82|Q82]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Metrics arrive but no logs appear. What should you inspect?

> [!success]- Reveal after answering
> Check forwarding, collector trust, destination reachability and the search time range.

Which evidence tells when a VM was restarted?

> [!success]- Reveal after answering
> A timestamped event or log entry. A drop in demand alone is ambiguous.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W06D3 - Correlate metrics and logs|the lesson]] to update **done** and **revisit**. [[W06D4 - Explore Logs|Next session →]]
