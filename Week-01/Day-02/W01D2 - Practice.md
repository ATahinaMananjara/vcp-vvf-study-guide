[[W01D2 - Placement and resource controls|← Lesson]] · [[W01D2 - Placement and resource controls.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Placement and resource controls

Week 1 · Day 2 · 120 minutes of practice

## 60 min · Prove failover headroom

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Select a cluster → Configure → vSphere Availability. Record enabled state and admission policy. In Monitor inspect HA protection and note any unprotected VM.
2. Under Configure → vSphere DRS inspect automation, VM overrides and VM/Host rules. Identify any mandatory rule limiting placement.
3. Build a table of usable capacity after each single host loss. Compare reservations first, then placement eligibility. Avoid triggering a failure.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Usable RAM after overhead is A 32, B 32, C 16 GB. Three VMs reserve 18 GB each. The largest host fails.

> [!success]- Expected result and reasoning
> 48 GB remains against 54 GB reserved. Even with aggregate demand reduced to 48, three indivisible 16 GB placements would need eligibility on C. A DRS move cannot create memory.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 3|Ticket 3]], [[Incident workshop#Ticket 4|Ticket 4]]. Use the balance for the task below.

Show one feasible placement after reducing all three to 16 GB. Now prohibit C and explain the new shortfall.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W01D2 - Placement and resource controls.excalidraw|Open the W01D2 Excalidraw canvas]]
> Draw the three hosts and mark where the reservations would fit after one fails. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Inspect resource allocation without changing it. Two equally busy VMs share a 6 GHz capped pool with 2 to 1 shares and no reservations. Predict 4 and 2 GHz under contention, then explain why a lone VM still cannot consume 8 GHz.

- [ ] Inspect cluster availability and DRS settings. Model three equal hosts with 24 GB usable each and 54 GB of reserved demand.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 4|card 4]], [[Retrieval deck#Card 5|card 5]], [[Retrieval deck#Card 6|card 6]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q4|Q4]], [[Practice bank#Q5|Q5]], [[Practice bank#Q6|Q6]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Three hosts each have 24 GB usable memory. VMs reserve 54 GB in total. One host fails. Can the remaining hosts meet the reservations? Show the shortfall.

> [!success]- Reveal after answering
> No. They have 48 GB before any additional overhead. Reduce demand or add capacity.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W01D2 - Placement and resource controls|the lesson]] to update **done** and **revisit**. [[W01D3 - Choose VM hardware|Next session →]]
