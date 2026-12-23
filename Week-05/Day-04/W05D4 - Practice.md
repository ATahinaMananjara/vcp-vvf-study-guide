[[W05D4 - Certificate trust|← Lesson]] · [[W05D4 - Certificate trust.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week plan]]

# Practice · Certificate trust

Week 5 · Day 4 · 120 minutes of practice

## 60 min · Validate a certificate rotation

**Setup · 10 min.** Use [[VVF 9 field workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Use the browser certificate viewer for the vCenter FQDN. Record subject alternative names, issuer and expiry without recording private material. Compare with Certificate Management in vCenter if permitted.
2. Draw the chain for default VMCA, an enterprise-signed endpoint and subordinate VMCA. Identify which design changes the issuer of host certificates.
3. Inspect the affected integration and compare its configured endpoint with the names in the certificate. Draft a rollback and post-change verification plan. Do not replace a live certificate.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> New certificate lists vc01.lab.example. Collector connects to 192.0.2.11. No IP alternative name exists. The browser uses the FQDN and succeeds.

> [!success]- Expected result and reasoning
> The client address does not match the certificate identity. Use the verified matching endpoint or an appropriately issued certificate. Inspect issuer trust and pinning separately.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 35|Ticket 35]]. Use the balance for the task below.

Give a second case where the FQDN matches but the intermediate is missing. Never disable validation as the fix.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W05D4 - Certificate trust.excalidraw|Open the W05D4 Excalidraw canvas]]
> Trace each certificate chain to its root and label the issuer of the host certificate. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw both chains. Identify which issuer signs a host certificate in each design. Inspect the browser certificate and list collectors that may need trust updated.

- [ ] Inspect the vCenter machine SSL certificate. Record expiry and matching DNS name. Plan replacement, trust distribution and adapter reconnection checks.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 40|card 40]], [[Retrieval deck#Card 41|card 41]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q70|Q70]], [[Practice bank#Q71|Q71]], [[Practice bank#Q72|Q72]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why might a collector fail after renewal even with correct credentials?

> [!success]- Reveal after answering
> The issuer or pinned certificate may have changed. Verify the new chain before accepting trust.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W05D4 - Certificate trust|the lesson]] to update **done** and **revisit**. [[W05D5 - Host configuration and lifecycle|Next session →]]
