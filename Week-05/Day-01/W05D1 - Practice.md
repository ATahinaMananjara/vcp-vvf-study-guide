[[W05D1 - VVF deployment|← Lesson]] · [[W05D1 - VVF deployment.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week plan]]

# Practice · VVF deployment

Week 5 · Day 1 · 120 minutes of practice

## 60 min · Prepare a greenfield VVF 9 deployment

**Setup · 10 min.** Use [[VVF 9 field workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Use the VVF 9 field workbook below. Prepare host identities, forward and reverse records, management VLAN, NTP, storage and appliance sizing. Confirm software entitlement, supported hardware and available binaries.
2. For a new VVF deployment review the VCF Installer product selection and input validation. Match appliance addresses to reserved records. Resolve collisions and prerequisite errors before authorizing deployment.
3. Build a post-deployment acceptance sheet. Inspect host connectivity, vCenter inventory, management trust, licensing, data collection and an ordinary VM operation separately.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Installer address .10, vCenter .11, Operations .12. Reverse DNS for .12 names an old appliance. One host resolves time sources only via the administrator laptop.

> [!success]- Expected result and reasoning
> Resolve the inconsistent record and verify infrastructure DNS and NTP from the management network before proceeding. A successful UI login alone does not establish health.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 30|Ticket 30]], [[Incident workshop#Ticket 31|Ticket 31]]. Use the balance for the task below.

Produce a sanitized specification and classify each check as verified, blocked or simulated. Keep credentials out of the file.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W05D1 - VVF deployment.excalidraw|Open the W05D1 Excalidraw canvas]]
> Connect the hosts, vCenter, Operations and Logs. Label each arrow with the traffic it carries. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw the appliances and managed hosts. Mark the direction of management, telemetry and log traffic. Compare the proposed deployment with your current lab.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 35|card 35]], [[Retrieval deck#Card 36|card 36]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q61|Q61]], [[Practice bank#Q62|Q62]], [[Practice bank#Q63|Q63]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Which component should you consult for historical utilization across clusters?

> [!success]- Reveal after answering
> VCF Operations with healthy collection from the relevant vCenters.

Why resolve appliance names from the management network before deployment?

> [!success]- Reveal after answering
> Successful address allocation alone cannot guarantee service discovery or certificate name matching.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W05D1 - VVF deployment|the lesson]] to update **done** and **revisit**. [[W05D2 - Identity and authorization|Next session →]]
