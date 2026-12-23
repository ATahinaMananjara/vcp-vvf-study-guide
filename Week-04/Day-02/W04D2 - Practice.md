[[W04D2 - Supervisor network design|← Lesson]] · [[W04D2 - Supervisor network design.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 04 - Supervisor and Kubernetes|Week plan]]

# Practice · Supervisor network design

Week 4 · Day 2 · 40 minutes

## 25 min · Lab

> [!example] [[W04D2 - Supervisor network design.excalidraw|Open the W04D2 Excalidraw canvas]]
> Trace the client through the virtual IP and load balancer to the control plane. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Make an address plan for management, workload nodes and frontend endpoints. Trace client to virtual IP to backend and circle each potential failure point.

- [ ] Draw one supported topology using a distributed switch and compatible load balancer. Reserve nonoverlapping ranges for nodes and virtual IPs.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q49|Q49]], [[Practice bank#Q50|Q50]], [[Practice bank#Q51|Q51]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can an API endpoint fail while nodes are reachable?

> [!success]- Reveal after answering
> The endpoint may depend on separate load balancer routing and health checks.

- [ ] Explain one failure and the evidence you would collect to confirm it.

## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W04D2 - Supervisor network design|the lesson]] to update **done** and **revisit**. [[W04D3 - Namespace access|Next session →]]
