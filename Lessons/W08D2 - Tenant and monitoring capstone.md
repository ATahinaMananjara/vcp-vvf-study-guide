---
course: VCP-VVF
session: 37
week: 8
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week 8]] · [[W08D1 - Automation and migration|← Previous]] · [[W08D3 - Review 1 to 20|Next →]]

# Tenant and monitoring capstone

Week 8 · Day 2 · 60 minutes · Objectives 2.5, 4.1, 4.2, 4.3, 4.4

> [!info] Lab setup
> Supervisor and Operations scenario. Simulate missing components.

## 5 min · Start with a problem

> [!goal] Exam target
> Separate a provisioning failure from a gap in monitoring evidence.

**Why can a provisioning request fail while monitoring shows nothing?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D3 - Namespace access|Namespace access]].

## 15 min · Learn

### What the terms mean

A tenant is a team that consumes shared infrastructure within assigned boundaries. A provisioning request asks the platform to create something. An observation describes what a monitoring system has actually collected. These travel through different paths.

### How it works

Follow the request from user identity to namespace access, image and class availability, storage and capacity. A denial at one step can prevent later steps from occurring. Record the first failed condition rather than guessing from the final symptom.

Follow the evidence independently from source event through forwarding, collector trust and search. A broken collector can hide evidence without causing the provisioning failure. Use the source system’s own event time to compare paths.

### Where you use it

A developer cannot see an image, and the log search is empty after certificate renewal. Check image assignment directly in the namespace. Then verify collector trust and look for a new event. State what each successful check actually proves.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Tenant rehearsal

Trace dependencies from Supervisor readiness through namespace entitlement to cluster reconciliation.

#### Operations rehearsal

Certificate rotation can break trust independently on each collection path.

#### Decision guide

- Separate a failed workload request from a failed monitoring path.

- Check the tenant’s image, class, quota and storage first.

- Then verify the collector trust chain and timestamp of the last event before relying on an empty log search.

## 25 min · Lab

> [!example] [[W08D2 - Tenant and monitoring capstone.excalidraw|Open the W08D2 Excalidraw canvas]]
> Draw provisioning and telemetry as separate paths. Mark one fault on each. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Simulate a missing namespace image and a stale collector after certificate rotation. Write one confirming observation and one recovery check for each fault.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q99|Q99]], [[Practice bank#Q100|Q100]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

A tenant creates small VKS workers successfully but a larger VM class fails. What would you check before changing the tenant’s login permissions?

> [!success]- Reveal after answering
> Check permitted classes, quota and placement requirements for that size.

You repaired collector trust after vCenter certificate renewal. How would you demonstrate that log ingestion has resumed?

> [!success]- Reveal after answering
> A new expected event appears from the affected source after trust is restored.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
