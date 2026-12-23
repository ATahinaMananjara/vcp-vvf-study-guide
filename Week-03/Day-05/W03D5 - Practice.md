[[W03D5 - Efficiency and capacity|← Lesson]] · [[W03D5 - Efficiency and capacity.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week plan]]

# Practice · Efficiency and capacity

Week 3 · Day 5 · 120 minutes of practice

## 60 min · Forecast the first exhausted resource

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Collect three weekly usage figures or use the sample. Subtract reserves and current consumption from physical capacity.
2. Compute growth per week across the two intervals. Recalculate after a planned import. Identify the decision deadline when procurement takes two weeks.
3. Compare memory and storage timelines. For memory review demand and reclamation before buying more hardware.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Disk capacity 1000 GB, reserve 150 GB, usage 610, 640, 670 GB. A 90 GB import is imminent. Memory has four weeks left.

> [!success]- Expected result and reasoning
> Disk headroom is 180 GB and trend is 30 GB per week. After import it lasts three weeks. With a two-week lead time initiate within one week. Disk now binds first.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 21|Ticket 21]]. Use the balance for the task below.

Repeat with incompressible archives and twice the growth. Explain why historical compression savings are uncertain.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Plot free space over time and mark the estimated exhaustion date.

- [ ] Model 80 GB of usable headroom disappearing at 4 GB per week. Estimate 20 weeks under constant growth. Repeat at twice the rate and explain why the estimate changes.

- [ ] Compare a repetitive dataset with encrypted archives. Budget room for rebuilds using zero assumed savings. Identify a capacity alert threshold.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 25|card 25]], [[Retrieval deck#Card 26|card 26]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q43|Q43]], [[Practice bank#Q44|Q44]], [[Practice bank#Q45|Q45]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid promising a fixed savings ratio?

> [!success]- Reveal after answering
> Data patterns vary and already compressed or encrypted blocks often shrink very little.


## 10 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W03D5 - Efficiency and capacity|the lesson]] to update **done** and **revisit**. [[W04D1 - Supervisor and VKS|Next session →]]
