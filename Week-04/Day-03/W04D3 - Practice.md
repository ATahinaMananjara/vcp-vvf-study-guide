[[W04D3 - Namespace access|← Lesson]] · [[W04D3 - Namespace access.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week plan]]

# Practice · Namespace access

Week 4 · Day 3 · 120 minutes of practice

## 60 min · Decide whether a request can be admitted

**Setup · 10 min.** Use [[Kubernetes workshop]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. In the namespace inventory inspect permissions, storage, limits, VM classes and image sources. Record which are assigned to the intended namespace. Use the workshop fixture if unavailable.
2. Compare a developer allowed to edit one namespace with a viewer. Follow a request from authorization to quota and placement. List the first failing constraint.
3. Inspect a sample claim and its events. Separate a missing class, a capacity failure and delayed binding until a consumer exists.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Team blue may edit, has 12 GiB remaining and classes small 4 GiB and medium 8 GiB. Only gold storage is exposed. Request two medium workers and a silver claim.

> [!success]- Expected result and reasoning
> The workers require 16 GiB before overhead. Silver is unavailable independently. Changing a role cannot repair either constraint. One small plus one medium fits the simplified memory budget.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 25|Ticket 25]], [[Incident workshop#Ticket 26|Ticket 26]]. Use the balance for the task below.

Write a corrected request and a negative check using the viewer. Explain why granting global administrator is unnecessary.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W04D3 - Namespace access.excalidraw|Open the W04D3 Excalidraw canvas]]
> Connect a namespace to its users, quota, VM classes and storage policies. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Compare two requests from the same user where only one image appears. Inspect the namespace content library or image association before changing permissions.

- [ ] Design a development namespace with a group, quota, allowed class and policy. Map a persistent volume claim to a storage class.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 30|card 30]], [[Retrieval deck#Card 31|card 31]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q52|Q52]], [[Practice bank#Q53|Q53]], [[Practice bank#Q54|Q54]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why might a permitted developer still fail to create a node?

> [!success]- Reveal after answering
> The class may be unavailable or the namespace quota exhausted.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W04D3 - Namespace access|the lesson]] to update **done** and **revisit**. [[W04D4 - Supervisor readiness|Next session →]]
