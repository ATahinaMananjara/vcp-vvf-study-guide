[[W02D1 - Packet path and security|← Lesson]] · [[W02D1 - Packet path and security.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week plan]]

# Practice · Packet path and security

Week 2 · Day 1 · 40 minutes

## 25 min · Lab

> [!example] [[W02D1 - Packet path and security.excalidraw|Open the W02D1 Excalidraw canvas]]
> Trace a frame from the VM through the virtual switch to the gateway. Label the VLAN and uplink. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Read the effective security settings of a test port group. Draw an inbound and outbound frame and mark which policy evaluates each.

- [ ] Trace a guest to its gateway. Record port group, VLAN, switch, vmnic and link speed without changing management networking.

**ESXi 8 shell · read only**
```sh
esxcli network nic list
```
Compare with the client. See [[Lab reference]].

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q16|Q16]], [[Practice bank#Q17|Q17]], [[Practice bank#Q18|Q18]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Same-host traffic works but remote traffic fails. What next?

> [!success]- Reveal after answering
> Check the active uplink and upstream VLAN allowance. Local switching may never touch the physical switch.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W02D1 - Packet path and security|the lesson]] to update **done** and **revisit**. [[W02D2 - VMkernel and switching|Next session →]]
