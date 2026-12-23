[[W03D2 - Quorum and rack failures|← Lesson]] · [[W03D2 - Quorum and rack failures.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 03 - vSAN engineering|Week plan]]

# Practice · Quorum and rack failures

Week 3 · Day 2 · 120 minutes of practice

## 60 min · Predict availability after a partition

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Inspect vSAN Virtual Objects and select a protected object if available. Identify component locations, witness placement and policy. Otherwise use the supplied model.
2. Create three columns for data availability, votes and permitted access. Simulate losing one replica, then losing the witness instead.
3. Draw a partition separating one data node from its peer and witness. Repeat with both data nodes disconnected from the witness but connected to each other.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> A, B and W have one vote each. A and B contain full copies. W contains metadata. Network groups are A alone and B with W.

> [!success]- Expected result and reasoning
> B plus W retains two votes and a complete copy. A cannot write alone. With W lost alone, connected A plus B retain a majority.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 18|Ticket 18]]. Use the balance for the task below.

Explain why two racks sharing one power feed may still fail together. Never disconnect live hosts for this exercise.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W03D2 - Quorum and rack failures.excalidraw|Open the W03D2 Excalidraw canvas]]
> Draw three votes. Cross out the witness, then draw a partition between the data nodes. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw two data votes and a witness vote. First remove the witness, then isolate a data node. Write when a majority disappears.

- [ ] Draw a simple two-replica mirror with a witness across three fault domains. Cross out each domain in turn and count remaining votes assuming one each.

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 22|card 22]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q34|Q34]], [[Practice bank#Q35|Q35]], [[Practice bank#Q36|Q36]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Can a lone intact replica with one of three votes serve writes?

> [!success]- Reveal after answering
> No. It lacks a majority even though it contains data.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W03D2 - Quorum and rack failures|the lesson]] to update **done** and **revisit**. [[W03D3 - Mirrors and parity|Next session →]]
