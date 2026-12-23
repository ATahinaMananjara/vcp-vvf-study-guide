[[W05D3 - Licensing and appliance protection|← Lesson]] · [[W05D3 - Licensing and appliance protection.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week plan]]

# Practice · Licensing and appliance protection

Week 5 · Day 3 · 120 minutes of practice

## 60 min · Build independent licensing and recovery plans

**Setup · 10 min.** Use [[VVF 9 field workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Record the product, assignment and expiry in vCenter 8 without copying a key. Use the VVF workbook to order registration, entitlement selection, assignment and status verification for connected and disconnected environments.
2. In VAMI on port 5480 inspect Backup → Schedule and activity. Identify external destination, retention, encryption recovery requirements and most recent successful job. Leave production schedules unchanged.
3. Write the restore sequence using a matching supported appliance installer, reachable backup, deployment target and network plan. Include post-restore checks for services, inventory and backup scheduling.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> A host is healthy. vCenter storage is lost. A recent external backup exists but the only copy of its decryption password was kept inside the failed VM.

> [!success]- Expected result and reasoning
> The recovery dependency is unavailable. Escalate through the authorized secret recovery process. An entitlement or a new product key cannot decrypt a backup.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 33|Ticket 33]], [[Incident workshop#Ticket 34|Ticket 34]]. Use the balance for the task below.

List the independent access paths needed before the outage. Use placeholders for secrets.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W05D3 - Licensing and appliance protection.excalidraw|Open the W05D3 Excalidraw canvas]]
> Compare connected registration with disconnected license file exchange. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Inspect the Backup page and record the last successful job if available. Draft a recovery sequence using the appliance installer and an external backup. Record no secrets.

- [ ] Inspect the assigned product and expiration in vCenter 8 without recording keys. Diagram connected registration and disconnected file exchange using [Broadcom guidance](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/licensing/licensing-overview.html).

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 39|card 39]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q67|Q67]], [[Practice bank#Q68|Q68]], [[Practice bank#Q69|Q69]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Can you paste a vSphere 8 key into the 9 workflow?

> [!success]- Reveal after answering
> No. Use the entitlement and license file workflow for version 9.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W05D3 - Licensing and appliance protection|the lesson]] to update **done** and **revisit**. [[W05D4 - Certificate trust|Next session →]]
