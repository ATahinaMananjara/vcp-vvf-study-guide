[[W05D5 - Host configuration and lifecycle|← Lesson]] · [[W05D5 - Host configuration and lifecycle.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week plan]]

# Practice · Host configuration and lifecycle

Week 5 · Day 5 · 120 minutes of practice

## 60 min · Plan a rolling lifecycle change

**Setup · 10 min.** Use [[VVF 9 field workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Select cluster → Updates → Image. Record current release, vendor additions, extra components and hardware support integration. For an older baseline-managed lab describe migration prerequisites separately.
2. Review compliance results and remediation prechecks. Check interoperability, release notes, backups, device compatibility and evacuation capacity. Identify a host whose placement rules block maintenance.
3. Plan one host at a time. Require reconnect, storage health, networking, workload checks and image compliance before proceeding. Use the VVF 9 management workflow appropriate to each component.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Three hosts. One carries an extra driver, one has a wrong time source, and one cannot evacuate due to a required affinity rule.

> [!success]- Expected result and reasoning
> Review driver support before image remediation. Fix the time source through configuration management. Resolve the evacuation blocker before taking a host down. These are three distinct issues.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 36|Ticket 36]]. Use the balance for the task below.

Produce a change record with rollback dependencies and stop criteria. Do not apply the update in a shared lab.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] Optional drawing
> Draw the path from desired image to compliance check and remediation.

- [ ] Classify a changed VIB, a wrong NTP server and a host IP as image drift, configuration drift or host customization. Inspect the cluster image without remediation.

- [ ] Review cluster Updates. Draft an ordered change with interoperability checks, backups, image compliance, prechecks, staged remediation and postchecks. Do not apply it.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 42|card 42]], [[Retrieval deck#Card 43|card 43]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q73|Q73]], [[Practice bank#Q74|Q74]], [[Practice bank#Q75|Q75]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why check HA capacity first?

> [!success]- Reveal after answering
> Taking a host offline can leave too few resources for workloads and failover.


## 10 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W05D5 - Host configuration and lifecycle|the lesson]] to update **done** and **revisit**. [[W06D1 - Analytics architecture|Next session →]]
