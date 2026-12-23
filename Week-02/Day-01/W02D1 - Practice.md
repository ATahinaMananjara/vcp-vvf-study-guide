[[W02D1 - Packet path and security|← Lesson]] · [[W02D1 - Packet path and security.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · Packet path and security

Week 2 · Day 1 · 120 minutes of practice

## 60 min · Isolate a switch fault

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. On an isolated host use Networking → Virtual switches → Add standard virtual switch. Create vSwitchStudy without a physical uplink. Add a port group PG-Study on that switch using untagged traffic.
2. Attach two disposable guests to PG-Study on the same host. Use guest addresses 192.0.2.11 and 192.0.2.12 with mask 255.255.255.0 and no gateway. Confirm their virtual NICs are connected.
3. If guest policy allows ICMP, ping the peer. Inspect guest neighbor entries and switch topology. Explain why moving one guest to another host would break this isolated path.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Two guests on host A communicate on PG-Study. A guest on B uses a same-named isolated switch. There are no uplinks.

> [!success]- Expected result and reasoning
> A local path exists on A. B has no physical connection to A. A failed ping alone is inconclusive if a guest filters ICMP.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 10|Ticket 10]], [[Incident workshop#Ticket 11|Ticket 11]]. Use the balance for the task below.

Restore only test NICs to their original state. Remove empty PG-Study and vSwitchStudy. Draw the additional path needed between hosts.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


> [!example] [[W02D1 - Packet path and security.excalidraw|Open the W02D1 Excalidraw canvas]]
> Trace a frame from the VM through the virtual switch to the gateway. Label the VLAN and uplink. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Read the effective security settings of a test port group. Draw an inbound and outbound frame and mark which policy evaluates each.

- [ ] Trace a guest to its gateway. Record port group, VLAN, switch, vmnic and link speed without changing management networking.

**ESXi 8 shell · read only**
```sh
esxcli network nic list
```
Compare with the client. See [[Lab reference]].

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 12|card 12]], [[Retrieval deck#Card 13|card 13]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q16|Q16]], [[Practice bank#Q17|Q17]], [[Practice bank#Q18|Q18]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Same-host traffic works but remote traffic fails. What next?

> [!success]- Reveal after answering
> Check the active uplink and upstream VLAN allowance. Local switching may never touch the physical switch.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W02D1 - Packet path and security|the lesson]] to update **done** and **revisit**. [[W02D2 - VMkernel and switching|Next session →]]
