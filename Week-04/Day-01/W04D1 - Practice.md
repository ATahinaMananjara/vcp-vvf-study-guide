[[W04D1 - Supervisor and VKS|← Lesson]] · [[W04D1 - Supervisor and VKS.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week plan]]

# Practice · Supervisor and VKS

Week 4 · Day 1 · 120 minutes of practice

## 60 min · Follow a container from registry to running pod

**Setup · 10 min.** Use [[Kubernetes workshop]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Open the Kubernetes workshop linked below. Annotate the example manifest. Separate object name, labels, selector and desired count. Match every selector to its target.
2. Use the supplied read-only commands with a permitted test context or the sample status table. Compare desired, current and ready counts. Follow ownership from pod to controller.
3. Model losing a single pod, then losing its node. Describe where spare capacity matters. Check why a running pod might still be absent from Service endpoints.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Desired 3, current 3, ready 2. Pod A ready, B ready, C running but readiness probe fails. All three labels match.

> [!success]- Expected result and reasoning
> The controller has the requested number of pods. Only two are ready to serve under normal readiness handling. Inspect the failed probe before scaling.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 22|Ticket 22]], [[Incident workshop#Ticket 23|Ticket 23]]. Use the balance for the task below.

Draw the control relationship separately from the client traffic path. Predict the effect of changing only the Service selector.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W04D1 - Supervisor and VKS.excalidraw|Open the W04D1 Excalidraw canvas]]
> Draw the Supervisor API and the workload API separately. Trace one request to each. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Sketch who owns each API. Trace a request for an entire cluster separately from a request to run one pod.

- [ ] Draw administrator, Supervisor API, namespace, workload API, node and pod. Mark where each request terminates.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 27|card 27]], [[Retrieval deck#Card 28|card 28]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q46|Q46]], [[Practice bank#Q47|Q47]], [[Practice bank#Q48|Q48]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Where should an app developer deploy an ordinary workload into an existing VKS cluster?

> [!success]- Reveal after answering
> Use that workload cluster context and authorized namespace.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W04D1 - Supervisor and VKS|the lesson]] to update **done** and **revisit**. [[W04D2 - Supervisor network design|Next session →]]
