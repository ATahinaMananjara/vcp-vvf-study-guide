---
course: VCP-VVF
session: 6
week: 2
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]] · [[W01D5 - Templates and encryption|← Previous]] · [[W02D2 - VMkernel and switching|Next →]]

# Packet path and security

Week 2 · Day 1 · 60 minutes · Objectives 2.4

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Trace a failed packet and identify the first network boundary it cannot cross.

**How does a request leave the website VM?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 15 min · Learn

### What the terms mean

A network interface card (NIC) sends and receives data. A virtual NIC is the guest’s adapter. Its Media Access Control (MAC) address identifies it on the local network. An IP address helps systems route traffic between networks.

### How it works

The guest sends a frame through a virtual port. A virtual switch forwards the frame based on the destination MAC address. A port group gives several ports shared settings. A virtual local area network (VLAN) separates traffic into distinct local networks.

Two guests on the same switch and VLAN can communicate inside ESXi. To reach another server the switch uses an uplink, a physical NIC often named vmnic0. To reach another IP network the guest normally sends the frame to its gateway, a router.

### Where you use it

If two local guests can communicate while a remote peer on the same VLAN cannot, first trace the uplink and physical switch. A local test can succeed without exercising that path.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Follow a packet

A VM NIC attaches to a port group. The switch selects an uplink for off-host traffic. VLAN settings must agree with the physical path.

#### Decision guide

- A port group applies a common VLAN, security policy and teaming configuration to connected ports.

- Reject MAC Address Changes blocks inbound delivery to an altered effective MAC.

- Reject Forged Transmits checks the source MAC on outbound frames.

- Promiscuous mode controls visibility of other traffic.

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


Mark **done** in Properties when finished. Use **revisit** for a retry.
