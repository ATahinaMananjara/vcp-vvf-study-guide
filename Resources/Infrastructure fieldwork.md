# Infrastructure fieldwork

[[Study dashboard]] · Weeks 1–3 and Week 8

Use a dedicated training sandbox. Complete the numbered lab in the daily practice note first. Spend the remaining lab time on the corresponding case below. On paper, specify input, observation, inference, change, rollback and a second observation that would invalidate the inference.

## Week 1 · Build a two-host inventory

| Resource | Host A | Host B |
|---|---|---|
| Management address | 192.0.2.21 | 192.0.2.22 |
| Usable RAM | 32 GiB | 24 GiB |
| Guest reservations | payroll 12, web 4 | inventory 8, reporting 4 |
| Networks | Front, Data | Front |
| Storage | shared01, localA | shared01, localB |

1. Map services to dependencies. The inventory application is a guest, distinct from the vCenter inventory. Compare failure of management, the guest OS and a whole host.
2. Demand totals 28 GiB. Calculate both single-host failures. A loss leaves B short by 4 GiB. A B loss leaves A with 4 GiB spare before other constraints. Check network and storage access separately.
3. Compare a web guest requiring only Front on shared01 with a database on localA requiring Data. Identify why CPU compatibility alone cannot establish mobility.
4. Trace snapshot creation, new writes, delete and revert on separate timelines. Estimate space for 2 GiB of changed blocks per hour over six hours. Treat 12 GiB as an exercise estimate, not a guaranteed delta size.
5. Plan publication to a disconnected site. Verify synchronization and key recovery before claiming that the image can be used. Record the last successful transfer and the required software version.

## Week 2 · Trace each path

| Endpoint | Host A | Host B |
|---|---|---|
| Front | VLAN 20 | VLAN 20 |
| Data | VLAN 30 | Absent |
| Migration | VLAN 40 MTU 9000 | VLAN 40 MTU 9000 |
| Switch trunk | 20, 30, 40 | 20, 40 |
| Storage | naa.01 via S1 and S2 | naa.01 via S1 |

1. Draw where a Data frame would stop after moving a guest to B. Both the host port group and upstream allowance matter.
2. Introduce a physical hop with MTU 1500. Separate service selection, addressing, VLAN and packet size. Record how small probes could mislead you.
3. Compare the device identifier on both hosts. Trace VMFS to the virtual disk, then to the partition inside the guest.
4. Remove S1 on paper. Only A retains the illustrated storage path. Explain why seeing two host names cannot prove redundant storage access.
5. Add an encryption requirement unsupported on shared01. Write an alternative placement decision and identify which remaining capacity checks it needs.

## Week 3 · Work with failure boundaries

Use six hosts across three racks. A rack contains two hosts. One maintenance request and one independent failure must be considered separately.

1. Compare OSA cache device loss with loss of an ESA storage-pool device. Verify supported architecture and avoid assuming identical failure scope.
2. Draw an equal-vote mirror and its witness across the racks. For every single rack loss show which components and votes survive.
3. Compare six host domains with three configured rack domains. Explain why a six-domain policy cannot be placed in the latter design.
4. Classify each host retirement as safe, blocked or needing more evidence using placement, free space and resync status.
5. Forecast capacity under normal growth and one large import. Keep rebuild space out of the usable budget.

## Week 8 · Automation handover

For requests R17 and R18 keep a ledger of intended state, observed state, action and proof. R17 already moved to the correct datastore but lacks a tag. R18 was rejected before a VM existed. Reconcile R17 without cloning again. Correct R18 prerequisites before retrying under the same identity. For both, name the event that would prove completed work and what happens if monitoring is down.
