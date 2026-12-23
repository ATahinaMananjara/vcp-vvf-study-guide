---
course: VCP-VVF
session: 6
week: 2
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 02 - Networking and storage|Week 2]]

# Packet path and security

Week 2 · Day 1 · 20 min lesson + 40 min practice · Objectives 2.4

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

## Continue

**[[W02D1 - Practice|Open today’s practice →]]** · [[W02D1 - Packet path and security.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
