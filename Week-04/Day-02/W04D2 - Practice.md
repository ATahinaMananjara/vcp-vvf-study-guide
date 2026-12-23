[[W04D2 - Supervisor network design|← Lesson]] · [[W04D2 - Supervisor network design.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week plan]]

# Practice · Supervisor network design

Week 4 · Day 2 · 120 minutes of practice

## 60 min · Separate address pools and fault boundaries

**Setup · 10 min.** Use [[Kubernetes workshop]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. On paper reserve management 192.0.2.0/26, frontend 192.0.2.64/26 and workload 192.0.2.128/25. Mark gateway, reserved ranges and example hosts. These documentation addresses are only for the exercise.
2. Trace API DNS resolution, routing, listener, health checks and backend. Identify which step is tested by a direct connection to one node.
3. Compare a single cluster using a supported distributed-switch and load-balancer design with a multi-zone design. Check compatibility for the selected provider and version before deployment.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> VIP .70 accepts a connection. Health probes fail for every backend. Direct access from an administrator laptop succeeds.

> [!success]- Expected result and reasoning
> The frontend pool is in the intended range. A client test does not establish probe reachability from the load balancer. Check backend port, route and probe response from that network.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 24|Ticket 24]]. Use the balance for the task below.

Add a second zone sharing one upstream router. Identify the remaining common failure point.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W04D2 - Supervisor network design.excalidraw|Open the W04D2 Excalidraw canvas]]
> Trace the client through the virtual IP and load balancer to the control plane. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Make an address plan for management, workload nodes and frontend endpoints. Trace client to virtual IP to backend and circle each potential failure point.

- [ ] Draw one supported topology using a distributed switch and compatible load balancer. Reserve nonoverlapping ranges for nodes and virtual IPs.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 29|card 29]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q49|Q49]], [[Practice bank#Q50|Q50]], [[Practice bank#Q51|Q51]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can an API endpoint fail while nodes are reachable?

> [!success]- Reveal after answering
> The endpoint may depend on separate load balancer routing and health checks.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W04D2 - Supervisor network design|the lesson]] to update **done** and **revisit**. [[W04D3 - Namespace access|Next session →]]
