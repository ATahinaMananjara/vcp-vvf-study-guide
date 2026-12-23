---
course: VCP-VVF
session: 7
week: 2
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]] · [[W02D1 - Packet path and security|← Previous]] · [[W02D3 - VMFS and datastore growth|Next →]]

# VMkernel and switching

Week 2 · Day 2 · 60 minutes · Objectives 2.4

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Select the right VMkernel service and preserve connectivity during a switch migration.

**Why can a VM reach the network while migration fails?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D1 - Packet path and security|Packet path and security]].

## 15 min · Learn

### What the terms mean

The VMkernel is the core of ESXi. It manages processors, memory and device access. Host services need their own network endpoints. A VMkernel adapter such as vmk0 has an IP address for the host. A vmnic is a physical port.

### How it works

A standard switch has settings maintained separately on each host. A distributed switch lets vCenter coordinate settings across hosts. Each host still forwards its own traffic. NIC teaming groups uplinks for resilience or load distribution.

vMotion transfers a running VM’s state between hosts. Fault Tolerance (FT) keeps a secondary VM synchronized for supported workloads. These services use designated host paths. Link Aggregation Control Protocol (LACP) negotiates a group of physical links with a cooperating switch.

### Where you use it

You can move a guest network successfully and still strand the host management address. Map the vmk adapter to its port group, VLAN and uplink before planning a switch change.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### VMkernel services

VMkernel adapters carry host traffic such as management, vMotion and storage. A guest NIC uses its own network stack.

#### Switch scope

Standard switches are configured per host. A distributed switch centralizes configuration while member hosts forward traffic locally.

#### Decision guide

- Standard switches default to routing by originating virtual port ID.

- This needs no physical port channel.

- Distributed switches can negotiate an aggregate with a physical switch using LACP.

- Preserve VMkernel services, addresses, VLANs, MTU and reachable uplinks during migration.

- Enable Fault Tolerance logging on the intended VMkernel adapter for FT traffic.

## 25 min · Lab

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

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q19|Q19]], [[Practice bank#Q20|Q20]], [[Practice bank#Q21|Q21]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Does a successful guest ping prove migration connectivity?

> [!success]- Reveal after answering
> No. The migration service uses its own selected VMkernel path.

Do identical standard port group names prove identical connectivity?

> [!success]- Reveal after answering
> No. Compare VLANs, uplink mappings and upstream trunks.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
