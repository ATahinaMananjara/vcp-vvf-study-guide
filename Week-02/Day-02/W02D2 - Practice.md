[[W02D2 - VMkernel and switching|← Lesson]] · [[W02D2 - VMkernel and switching.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · VMkernel and switching

Week 2 · Day 2 · 120 minutes of practice

## 60 min · Preflight a network change

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. Select a host → Configure → Networking → VMkernel adapters. Record service, TCP/IP stack, subnet and switch for the migration adapter.
2. Trace the selected adapter through the switch topology to active and standby physical adapters. Compare its VLAN, MTU and routes with a second host.
3. In Networking inspect distributed switch host membership and uplink mapping. Make a staged migration plan that retains working management reachability. Do not migrate your management network.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> A uses vmk1 VLAN 40 MTU 9000. B uses vmk2 VLAN 40 MTU 9000. An intervening switch supports 1500. Small probes succeed.

> [!success]- Expected result and reasoning
> Adapter numbers need not match. The end-to-end path cannot transport the intended jumbo frames intact. Verify the path before changing any endpoints.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 12|Ticket 12]], [[Incident workshop#Ticket 13|Ticket 13]]. Use the balance for the task below.

Mark the limiting device and sketch a consistent 1500-byte alternative. Specify how a failed uplink would change the path.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W02D2 - VMkernel and switching.excalidraw|Open the W02D2 Excalidraw canvas]]
> Draw separate management and migration paths from each vmk to its physical uplink. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Build a before-and-after mapping for one vmk adapter and both uplinks. Mark a management fallback path. Leave physical and virtual switch settings unchanged.

**ESXi 8 shell · read only**
```sh
esxcli network ip interface list
```
Compare with the client. See [[Lab reference]].

**ESXi 8 shell · read only**
```sh
esxcli network vswitch standard list
```
Compare with the client. See [[Lab reference]].

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 14|card 14]], [[Retrieval deck#Card 15|card 15]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q19|Q19]], [[Practice bank#Q20|Q20]], [[Practice bank#Q21|Q21]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Does a successful guest ping prove migration connectivity?

> [!success]- Reveal after answering
> No. The migration service uses its own selected VMkernel path.

Do identical standard port group names prove identical connectivity?

> [!success]- Reveal after answering
> No. Compare VLANs, uplink mappings and upstream trunks.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W02D2 - VMkernel and switching|the lesson]] to update **done** and **revisit**. [[W02D3 - VMFS and datastore growth|Next session →]]
