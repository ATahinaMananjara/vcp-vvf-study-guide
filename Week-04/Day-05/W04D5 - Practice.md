[[W04D5 - VKS and VM Service|← Lesson]] · [[W04D5 - VKS and VM Service.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week plan]]

# Practice · VKS and VM Service

Week 4 · Day 5 · 120 minutes of practice

## 60 min · Select, activate and upgrade services

**Setup · 10 min.** Use [[Kubernetes workshop]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Inspect Supervisor Services and the selected Supervisor. Identify which capabilities are installed, their versions and status. For an optional service document package validation, registration, target selection, installation and readiness.
2. Compare a standalone VM specification with a managed cluster request. Inspect the available class, storage policy, images and supported release. Check the API resources actually served before choosing a manifest.
3. Plan three workers moving one at a time. Check available replacement quota before draining. Identify a readiness gate, workload disruption budget and stop condition for each step.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Three workers use 8 GiB each. Namespace allowance is 28 GiB and the selected strategy adds one full worker before removal. A standalone appliance is also requested.

> [!success]- Expected result and reasoning
> The surge requires 32 GiB for workers alone. Obtain capacity or an allowed alternative strategy. VM Service fits the standalone request. VKS manages the Kubernetes lifecycle.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 28|Ticket 28]], [[Incident workshop#Ticket 29|Ticket 29]]. Use the balance for the task below.

Explain what to check after a failed replacement. Preserve healthy workers and record events before further changes.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W04D5 - VKS and VM Service.excalidraw|Open the W04D5 Excalidraw canvas]]
> Draw the worker pool before and during an upgrade. Mark temporary capacity. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Write two sample requests, one for a standalone database VM and one for a Kubernetes worker pool. Name the service, class, image or release, and quota required for each.

- [ ] Sketch a cluster with three workers. Plan a scale-out and a supported upgrade including spare capacity, readiness and workload checks.

- [ ] Choose a compatible optional service from the installed catalog. Plan registration, version selection, installation, health checks and a consumer request.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 33|card 33]], [[Retrieval deck#Card 34|card 34]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q58|Q58]], [[Practice bank#Q59|Q59]], [[Practice bank#Q60|Q60]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can an upgrade stall at full quota?

> [!success]- Reveal after answering
> Replacement nodes may require temporary capacity before old nodes leave.

Does registering a package make it ready on every Supervisor?

> [!success]- Reveal after answering
> No. Verify installation and service readiness on the intended Supervisor.


## 10 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W04D5 - VKS and VM Service|the lesson]] to update **done** and **revisit**. [[W05D1 - VVF deployment|Next session →]]
