[[W05D2 - Identity and authorization|← Lesson]] · [[W05D2 - Identity and authorization.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week plan]]

# Practice · Identity and authorization

Week 5 · Day 2 · 120 minutes of practice

## 60 min · Prove least privilege with two identities

**Setup · 10 min.** Use [[VVF 9 field workbook]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Identify a disposable VM folder and two lab identities. Compare group membership, parent permissions, propagation and any direct assignments. Use a paper permission matrix if privileges are unavailable.
2. In Administration → Access Control → Roles inspect virtual machine interaction privileges. Draft a role allowing power operations only. On a sandbox folder only, assign a temporary group and select propagation.
3. Compare a permitted action on a disposable VM with the unavailable configuration action and a sibling folder outside scope. Use a separate session and preserve administrator access.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Team A has a propagated power role on Training. A member can change hardware on Production. Another directory group grants edit rights at the root.

> [!success]- Expected result and reasoning
> The additional root assignment explains the unexpected capability. Narrow that assignment through the approved change process. Removing the training role alone would leave the broader grant.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 32|Ticket 32]]. Use the balance for the task below.

Record both expected and actual outcomes. Remove only the temporary assignment and test role you created.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W05D2 - Identity and authorization.excalidraw|Open the W05D2 Excalidraw canvas]]
> Draw permission inheritance from the folder down to the training VM. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Create a paper role allowing power on and off but no hardware changes. Trace inherited rights to a VM and check what changes when propagation is disabled.

- [ ] Inspect effective access on a scratch folder. Design a group allowed to power on test VMs only. Specify one allowed and one denied action.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 37|card 37]], [[Retrieval deck#Card 38|card 38]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q64|Q64]], [[Practice bank#Q65|Q65]], [[Practice bank#Q66|Q66]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid assigning the role at the root with propagation?

> [!success]- Reveal after answering
> It could extend power control to unrelated workloads.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W05D2 - Identity and authorization|the lesson]] to update **done** and **revisit**. [[W05D3 - Licensing and appliance protection|Next session →]]
