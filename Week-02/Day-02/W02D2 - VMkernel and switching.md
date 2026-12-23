---
course: VCP-VVF
session: 7
hours: 3
week: 2
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# VMkernel and switching

Week 2 · Day 2 · 3 hours · Objectives 2.4

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W02D1 - Packet path and security]], [[W01D4 - Guest operations and recovery]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Select the right VMkernel service and preserve connectivity during a switch migration.

**Why can a VM reach the network while migration fails?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D1 - Packet path and security|Packet path and security]].

## 30 min · Learn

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

## 20 min · Reference diagram

A physical NIC carries traffic for a host. A VMkernel adapter supplies a host network endpoint. A distributed switch coordinates port policy at vCenter while forwarding remains on hosts. Standby uplinks and active uplinks must both reach the intended VLAN.

```mermaid
flowchart TD
    N0["vMotion service"] --> N1["vmk adapter"] --> N2["Distributed port group"] --> N3["Uplink"]
    N4["Management service"] --> N5["Management vmk"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W02D2 - VMkernel and switching.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [VMkernel Networking Layer](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-networking/setting-up-vmkernel-networking/the-vmkernel-networking-layer.html) · [Configure Load Balancing for NIC Teams](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-network-design/nic-teaming-failover-and-load-balancing/basic-nic-teaming/configure-load-balancing-for-nic-teams.html) · [[Blueprint evidence map]]

## Continue

**[[W02D2 - Practice|Open today’s practice →]]** · [[W02D2 - VMkernel and switching.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
