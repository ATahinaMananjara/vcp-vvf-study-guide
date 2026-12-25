---
title: Exam Defaults and Limits
tags: [vvf, revision]
---
# Exam Defaults and Limits

[[Study dashboard]] · [[ESXCLI and Troubleshooting Commands]] · [[vSphere 8 vs vSphere 9 Differences]]

## Read the number in context

A **default** is the initial setting an administrator can change. A **maximum** is a supported ceiling for a particular configuration. A **recommendation** helps avoid operational problems. Identify which one the question asks for before choosing a number.

## Where do I connect?

| Task | Usual TCP port | What you reach |
|---|---|---|
| Manage inventory, VMs and clusters | 443 | vSphere Client at `https://vc.example.test/ui` |
| Inspect appliance health or schedule a file backup | 5480 | vCenter Server Appliance Management Interface (VAMI) at `https://vc.example.test:5480` |
| Inspect one host directly | 443 | Host Client at `https://esx01.example.test/ui` |
| Open an authorized SSH session | 22 | Shell on the selected system, when enabled |

Replace the example names with your own. The destination matters as much as the port. If the Host Client opens while vCenter is unreachable, you have confirmed only the direct host management path. Check [Broadcom Ports and Protocols](https://ports.broadcom.com/) for additional service flows.

## Network sizes

The maximum transmission unit (MTU) defines the largest IP packet a link can carry without fragmentation. A standard vSphere switch starts at **1500 bytes**. **9000** is a common jumbo configuration that requires end-to-end support.

| IPv4 MTU | IPv4 header without options | ICMP header | vmkping data size |
|---|---|---|---|
| 1500 | 20 | 8 | 1472 |
| 9000 | 20 | 8 | 8972 |

Subtract 28 only for this IPv4 echo test. See [Broadcom’s VMkernel test procedure](https://knowledge.broadcom.com/external/article?legacyId=1003728) and [[W02D2 - VMkernel and switching]].

## Snapshots and VM size

| Scope | Value | Meaning |
|---|---|---|
| Conventional VM snapshot chain | 32 | Supported maximum depth |
| Same chain | 2–3 | Recommended depth for performance |
| One conventional snapshot | 72 hours | Recommended upper duration. No automatic expiry is implied |
| Virtual CPUs per VM in vSphere 8 | 768 | Platform ceiling with compatible hardware |
| Virtual CPUs per VM in vSphere 9.0 | 960 | Platform ceiling with compatible hardware |

A conventional snapshot depends on the underlying virtual disk. Continued writes grow the delta and can fill the datastore. Keep a separate backup. Check [snapshot guidance and ESA exceptions](https://blogs.vmware.com/cloud-foundation/2026/10/16/snapshots-are-your-best-friend/) before applying these numbers to vSAN Express Storage Architecture (ESA).

For CPU limits, verify the [version comparison](https://blogs.vmware.com/cloud-foundation/2025/04/14/announcing-sap-support-for-16-tb-sap-hana-2-0-vms-on-vmware-vsphere-8-0-u3/) and [configuration maximums](https://configmax.broadcom.com/). Host capacity, VM compatibility and the guest OS can impose lower limits. Size lab VMs for the actual workload.

## Test yourself

> [!question]- A VM has one four-day-old conventional snapshot. Is the chain too deep?
> Its age exceeds the guidance. Depth is one. Verify the backup and free space before planning consolidation.

> [!question]- Which interface would you open to investigate a failed scheduled vCenter file backup?
> VAMI on the appliance at TCP 5480. The inventory client serves a different purpose.

> [!question]- An IPv4 test sends 9000 data bytes with fragmentation disabled. Does failure prove a jumbo path is broken?
> No. That packet needs 9028 bytes. Retest with 8972 data bytes from the intended VMkernel interface.
