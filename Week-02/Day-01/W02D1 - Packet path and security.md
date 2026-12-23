---
course: VCP-VVF
session: 6
hours: 3
week: 2
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# Packet path and security

Week 2 · Day 1 · 3 hours · Objectives 2.4

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W01D5 - Templates and encryption]], [[W01D3 - Choose VM hardware]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Trace a failed packet and identify the first network boundary it cannot cross.

**How does a request leave the website VM?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 30 min · Learn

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

## 20 min · Reference diagram

An Ethernet frame carries source and destination MAC addresses. The virtual switch handles local delivery before considering a physical uplink. A VLAN separates broadcast domains. A default gateway routes between IP subnets.

```mermaid
flowchart TD
    N0["Guest NIC"] --> N1["Port group"] --> N2["Standard switch"] --> N3["Uplink"] --> N4["Physical switch"]
    N2["Standard switch"] --> N5["Local peer"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W02D1 - Packet path and security.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [What is Security Policy](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-networking/networking-policies/security-policy.html) · [VLAN Configuration](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-networking/isolate-network-traffic-by-using-vlans/vlan-configuration.html) · [[Blueprint evidence map]]

## Continue

**[[W02D1 - Practice|Open today’s practice →]]** · [[W02D1 - Packet path and security.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
