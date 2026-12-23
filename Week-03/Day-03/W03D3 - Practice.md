[[W03D3 - Mirrors and parity|← Lesson]] · [[W03D3 - Mirrors and parity.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week plan]]

# Practice · Mirrors and parity

Week 3 · Day 3 · 120 minutes of practice

## 60 min · Calculate placement and overhead

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open VM Storage Policies and identify failure tolerance and failure tolerance method. Note the target architecture before quoting a RAID 5 minimum.
2. For each candidate layout calculate raw data space and independent placement domains. Keep metadata, operational reserve and rebuild room outside the simple ratio.
3. Inspect vSAN fault domain grouping. Compare physical host count with independent rack count. Do not save a changed policy.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Six hosts in three racks are configured as three fault domains. Requested RAID 6 requires six independent domains. Logical data is 400 GB.

> [!success]- Expected result and reasoning
> The simplified 4+2 calculation is 600 GB before reserves. Three domains cannot satisfy this placement. A two-copy mirror uses 800 GB but provides a different failure tolerance.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 19|Ticket 19]]. Use the balance for the task below.

Show a layout that meets FTT 2 and label the architecture assumption. Explain why more disk capacity cannot add domains.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W03D3 - Mirrors and parity.excalidraw|Open the W03D3 Excalidraw canvas]]
> Draw a mirror and a parity layout. Mark independent failure domains. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Compare six independent hosts with six hosts grouped into three racks. Choose which can place a conventional six-domain RAID 6 object and explain why.

- [ ] Draft a policy for one tolerated failure. Compare a mirror with supported parity layouts for the chosen architecture. Check placement eligibility.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 23|card 23]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q37|Q37]], [[Practice bank#Q38|Q38]], [[Practice bank#Q39|Q39]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

How much raw data space does a simple mirror need for 100 GB written?

> [!success]- Reveal after answering
> About 200 GB before metadata, savings and operational reserves.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W03D3 - Mirrors and parity|the lesson]] to update **done** and **revisit**. [[W03D4 - Maintenance and resync|Next session →]]
