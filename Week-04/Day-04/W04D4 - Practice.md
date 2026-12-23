[[W04D4 - Supervisor readiness|← Lesson]] · [[W04D4 - Supervisor readiness.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week plan]]

# Practice · Supervisor readiness

Week 4 · Day 4 · 120 minutes of practice

## 60 min · Run a Supervisor activation preflight

**Setup · 10 min.** Use [[Kubernetes workshop]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. In the vSphere Client find Workload Management or Supervisor Management for the installed release. Select the eligible cluster or zones. Record compatibility, capacity, network and licensing validation before proceeding.
2. Prepare control-plane size, management network, address pools, DNS, time, workload network, load balancer and storage policy. Reconcile them with yesterday’s map. Review the summary without enabling a production cluster.
3. On an existing lab Supervisor inspect configuration state, control-plane endpoint and namespace access. Otherwise use the supplied events to order the next checks.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Validation passed. Control-plane instances have addresses. API endpoint resolves. An authorized tenant lists the namespace but its persistent volume is pending with no compatible datastore.

> [!success]- Expected result and reasoning
> The API is reachable and basic listing is authorized. Inspect the assigned storage class, policy and compatible storage capacity. A new load balancer is not the first remedy.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 27|Ticket 27]]. Use the balance for the task below.

Record a check for infrastructure readiness and a separate successful consumer operation. Mark anything you could not observe.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W04D4 - Supervisor readiness.excalidraw|Open the W04D4 Excalidraw canvas]]
> Draw the control plane and its dependencies. Mark the first failure that would block deployment. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Prepare a checklist with one observable success signal for each dependency. Include a failed storage assignment and the expected symptom.

- [ ] Inspect Workload Management if available. Draft cluster selection, network, endpoint and storage inputs. Identify readiness checks before granting access.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 32|card 32]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q55|Q55]], [[Practice bank#Q56|Q56]], [[Practice bank#Q57|Q57]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

What should you verify before creating a workload cluster?

> [!success]- Reveal after answering
> Supervisor health, reachable API, namespace access, storage and class assignments.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W04D4 - Supervisor readiness|the lesson]] to update **done** and **revisit**. [[W04D5 - VKS and VM Service|Next session →]]
