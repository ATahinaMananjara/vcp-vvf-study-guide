[[W08D2 - Tenant and monitoring capstone|← Lesson]] · [[W08D2 - Tenant and monitoring capstone.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week plan]]

# Practice · Tenant and monitoring capstone

Week 8 · Day 2 · 40 minutes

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

## Finish

Return to [[W08D2 - Tenant and monitoring capstone|the lesson]] to update **done** and **revisit**. [[W08D3 - Review 1 to 20|Next session →]]
