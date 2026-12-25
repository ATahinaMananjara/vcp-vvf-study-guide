---
title: ESXCLI and Troubleshooting Commands
tags: [vvf, revision]
---
# ESXCLI and Troubleshooting Commands

[[Study dashboard]] · [[Exam Defaults and Limits]] · [[vSphere 8 vs vSphere 9 Differences]]

## Start with the symptom

Use the console of the **nested host** you are investigating. ESXCLI queries the hypervisor. The vCenter appliance has a separate shell. These examples apply to **8 and 9.0** and contain no 9-only command. Check the installed build with `--help` before adapting syntax.

> [!tip] Capture evidence first
> Record the host, time, VM, failing operation and exact error. Compare both hosts. The commands below inspect state or send test packets. Use temporary SSH only when authorized and restore its previous state afterward.

## 1 · Identify the host and interfaces

```sh
esxcli system version get
esxcli network nic list
esxcli network ip interface list
esxcli network ip interface ipv4 get
esxcli network ip route ipv4 list
```

A **vmnic** is an uplink from this host’s perspective. In a nested lab it connects to the outer virtual switch. A **vmk** interface carries host traffic. Match the source IP to its vmk name, MTU and TCP/IP stack. A link marked Up tells you nothing about the remote VLAN.

## 2 · Management works but migration fails

In [[W02D2 - VMkernel and switching]], identify the adapter enabled for vMotion on each host. Replace `vmk1` and the example peer address. These examples assume the default TCP/IP stack.

```sh
vmkping -I vmk1 -c 3 192.0.2.12
vmkping -I vmk1 -d -s 1472 -c 3 192.0.2.12
vmkping -I vmk1 -d -s 8972 -c 3 192.0.2.12
```

Run the last line only for a planned 9000-byte path. The `-d` flag prevents IPv4 fragmentation. For a dedicated vMotion stack use `vmkping ++netstack=vmotion -I vmk1 -c 3 192.0.2.12` and select that stack for the size tests too.

| Observation | Next check |
|---|---|
| Small probes fail | Verify peer IP, stack, subnet, VLAN and outer port group. Check whether ICMP is permitted |
| Only jumbo probes fail | Compare MTUs on both VMkernel adapters, both switches and the outer path |
| Both directions pass | Check migration task details, service selection, CPU compatibility and destination storage access |

## 3 · A datastore disappears on one host

```sh
esxcli storage filesystem list
esxcli storage nfs list
esxcli storage nfs41 list
esxcli storage core device list
esxcli storage core path list
```

Start with the mount state and volume identifier. For Network File System (NFS), compare server, export and mount status with the working host. Test the storage VMkernel path and check export permissions. For block storage, compare device IDs and path states. Several paths can lead to one device. See [[W02D4 - iSCSI and multipathing]].

## 4 · Find the matching event

```sh
esxcli system syslog config get
tail -n 50 /var/log/vmkernel.log
tail -n 50 /var/log/hostd.log
tail -n 50 /var/log/vpxa.log
```

Use **vmkernel** for storage and network events, **hostd** for local management tasks and **vpxa** for communication with vCenter. A configured log destination still needs confirmation at the receiver. Match timestamps and time zones.

On the **vCenter appliance Bash shell only**, run `service-control --status --all` to inspect service states. Check whether a stopped service is required for the failed operation before considering recovery.

> [!question]- Both hosts can ping vCenter. Can you rule out a vMotion network problem?
> No. Test between the actual migration addresses using the correct source interface and stack on each host.

## References

[ESXCLI command reference](https://developer.broadcom.com/xapis/esxcli-command-reference/latest/) · [VMkernel connectivity tests](https://knowledge.broadcom.com/external/article?legacyId=1003728)
