[[W05D2 - Identity and authorization|← Lesson]] · [[W05D2 - Identity and authorization.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week plan]]

# Practice · Identity and authorization

Week 5 · Day 2 · 40 minutes

## 25 min · Lab

> [!example] [[W05D2 - Identity and authorization.excalidraw|Open the W05D2 Excalidraw canvas]]
> Draw permission inheritance from the folder down to the training VM. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Create a paper role allowing power on and off but no hardware changes. Trace inherited rights to a VM and check what changes when propagation is disabled.

- [ ] Inspect effective access on a scratch folder. Design a group allowed to power on test VMs only. Specify one allowed and one denied action.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q64|Q64]], [[Practice bank#Q65|Q65]], [[Practice bank#Q66|Q66]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid assigning the role at the root with propagation?

> [!success]- Reveal after answering
> It could extend power control to unrelated workloads.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W05D2 - Identity and authorization|the lesson]] to update **done** and **revisit**. [[W05D3 - Licensing and appliance protection|Next session →]]
