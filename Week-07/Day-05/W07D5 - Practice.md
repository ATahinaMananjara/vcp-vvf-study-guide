[[W07D5 - Guest visibility and compliance|← Lesson]] · [[W07D5 - Guest visibility and compliance.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week plan]]

# Practice · Guest visibility and compliance

Week 7 · Day 5 · 40 minutes

## 25 min · Lab

> [!example] [[W07D5 - Guest visibility and compliance.excalidraw|Open the W07D5 Excalidraw canvas]]
> Trace a request from the web VM to its database. Mark which metrics come from inside each guest. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Trace a web server to its database and record the age of guest metrics. Decide whether to resize if guest data stopped yesterday. Record one security control and evidence owner.

- [ ] Map a web VM to a database. Plan discovery prerequisites, select an application metric and compare it to guest CPU over time.

- [ ] Select a hardening benchmark applicable to your build. Inspect one host service against a control. Record observed state, exception owner and reassessment date.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q95|Q95]], [[Practice bank#Q96|Q96]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Does discovering a database service prove queries are fast?

> [!success]- Reveal after answering
> No. Check query latency or equivalent application telemetry.

Why avoid declaring compliance after one passing control?

> [!success]- Reveal after answering
> Other controls or objects may remain unassessed.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W07D5 - Guest visibility and compliance|the lesson]] to update **done** and **revisit**. [[W08D1 - Automation and migration|Next session →]]
