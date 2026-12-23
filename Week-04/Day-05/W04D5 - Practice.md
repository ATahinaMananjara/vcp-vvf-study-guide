[[W04D5 - VKS and VM Service|← Lesson]] · [[W04D5 - VKS and VM Service.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week plan]]

# Practice · VKS and VM Service

Week 4 · Day 5 · 40 minutes

## 25 min · Lab

> [!example] [[W04D5 - VKS and VM Service.excalidraw|Open the W04D5 Excalidraw canvas]]
> Draw the worker pool before and during an upgrade. Mark temporary capacity. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Write two sample requests, one for a standalone database VM and one for a Kubernetes worker pool. Name the service, class, image or release, and quota required for each.

- [ ] Sketch a cluster with three workers. Plan a scale-out and a supported upgrade including spare capacity, readiness and workload checks.

- [ ] Choose a compatible optional service from the installed catalog. Plan registration, version selection, installation, health checks and a consumer request.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q58|Q58]], [[Practice bank#Q59|Q59]], [[Practice bank#Q60|Q60]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can an upgrade stall at full quota?

> [!success]- Reveal after answering
> Replacement nodes may require temporary capacity before old nodes leave.

Does registering a package make it ready on every Supervisor?

> [!success]- Reveal after answering
> No. Verify installation and service readiness on the intended Supervisor.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W04D5 - VKS and VM Service|the lesson]] to update **done** and **revisit**. [[W05D1 - VVF deployment|Next session →]]
