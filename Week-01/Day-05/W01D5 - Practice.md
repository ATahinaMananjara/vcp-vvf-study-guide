[[W01D5 - Templates and encryption|← Lesson]] · [[W01D5 - Templates and encryption.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Templates and encryption

Week 1 · Day 5 · 120 minutes of practice

## 60 min · Distribute a recoverable template

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open vSphere Client → Content Libraries. Compare a local library with a subscribed one. In the new-library wizard inspect publication, subscription URL and download choices, then cancel.
2. Select an available template. Start a deployment, examine target host, storage policy and network mapping. Stop at the summary. Record what must be cached at an offline site.
3. Select vCenter → Configure → Key Providers. Record only provider type and backup state. Inspect the VM migration encryption setting without changing it.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Branch cache contains item metadata only. The WAN is down. Another site has a complete encrypted copy but lacks provider recovery material.

> [!success]- Expected result and reasoning
> The branch cannot fetch uncached content. The second site must recover key access. Fixing network access alone cannot replace missing key material.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 8|Ticket 8]], [[Incident workshop#Ticket 9|Ticket 9]]. Use the balance for the task below.

Produce separate preflight checks for offline deployment, encrypted storage and mandatory transport protection.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W01D5 - Templates and encryption.excalidraw|Open the W01D5 Excalidraw canvas]]
> Connect the publisher, subscriber and branch VM. Mark which files must arrive before a network outage. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] In a template deployment wizard locate storage and network mapping, then cancel. Compare an uncached template during a publisher outage with an encrypted VM whose keys are unavailable. Record the separate recovery dependency for each.

- [ ] Diagram template distribution to a second site. Inspect key provider status and list the backup and restore dependencies before proposing an encrypted clone.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 10|card 10]], [[Retrieval deck#Card 11|card 11]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q13|Q13]], [[Practice bank#Q14|Q14]], [[Practice bank#Q15|Q15]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Will a copied encrypted disk alone recover the guest?

> [!success]- Reveal after answering
> No. Recovery also requires access to the appropriate keys and compatible infrastructure.


## 10 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W01D5 - Templates and encryption|the lesson]] to update **done** and **revisit**. [[W02D1 - Packet path and security|Next session →]]
