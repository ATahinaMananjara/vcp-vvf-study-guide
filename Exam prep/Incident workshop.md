# Incident workshop

[[Study dashboard]] · [[Blueprint evidence map]]

Four decisions per case. Use 10 minutes per ticket within the daily challenge. Write a reason before looking at either answer. Award one point per correct step and record the weakest step. These are original guided case exercises, separate from the scored forms.

## Ticket 1

The browser cannot open vCenter. Both VMs still answer and the host console is healthy.

1. Choose the better conclusion. **A** — Central management failure. **B** — Loss of physical power.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Only the laptop fails.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Central management failure.
> 2. Running guests require the physical host.
> 3. Host Client inventory and vCenter appliance service health.
> 4. Investigate the client path before diagnosing an appliance outage.
>
> [[W01D1 - Host and appliance]] · [[W01D1 - Practice|Return to lab]]

## Ticket 2

A Windows desktop launches a lab VM. Suspending the desktop stops the lab.

1. Choose the better conclusion. **A** — Independent bare-metal server. **B** — Hosted virtualization.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The server boots straight into ESXi.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Hosted virtualization.
> 2. The guest depends on the running desktop OS.
> 3. Identify the application owning the VM and its parent OS.
> 4. Classify the outer layer as Type 1.
>
> [[W01D1 - Host and appliance]] · [[W01D1 - Practice|Return to lab]]

## Ticket 3

Three equal hosts provide 20 GB each. Two VMs reserve 22 GB each. One host is due for maintenance.

1. Choose the better conclusion. **A** — Placement infeasible. **B** — Placement guaranteed by the remaining cluster total.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Each VM reserves 18 GB.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Placement infeasible.
> 2. No host can fit a 22 GB reservation even before maintenance.
> 3. Compare largest reservation with per-host capacity.
> 4. Two hosts can fit one each if overhead, rules and other resources permit.
>
> [[W01D2 - Placement and resource controls]] · [[W01D2 - Practice|Return to lab]]

## Ticket 4

Two equally demanding siblings have shares 3000 and 1000. Available capacity is 8 GHz with no other constraints.

1. Choose the better conclusion. **A** — 4 and 4 GHz. **B** — 6 and 2 GHz.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The smaller VM only needs 1 GHz.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — 6 and 2 GHz.
> 2. Contention activates the three-to-one ratio.
> 3. Check limits, demand and actual CPU entitlement.
> 4. The other may consume the remaining 7 GHz.
>
> [[W01D2 - Placement and resource controls]] · [[W01D2 - Practice|Return to lab]]

## Ticket 5

A recovery VM boots until the controller changes, then reports no boot device. Its disk file is intact.

1. Choose the better conclusion. **A** — Guest controller driver. **B** — CPU contention.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The original controller also fails and the disk path is absent.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Guest controller driver.
> 2. Storage became inaccessible at the controller transition.
> 3. Compare controller support with the installed boot driver.
> 4. Check datastore access and disk attachment first.
>
> [[W01D3 - Choose VM hardware]] · [[W01D3 - Practice|Return to lab]]

## Ticket 6

The update succeeds. The team must keep all files created after the restore point.

1. Choose the better conclusion. **A** — Delete snapshot. **B** — Revert.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The patch failed and all later writes are disposable.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Delete snapshot.
> 2. The active state contains the new files.
> 3. Verify files and consolidation status.
> 4. Revert to the known restore point after confirming scope.
>
> [[W01D4 - Guest operations and recovery]] · [[W01D4 - Practice|Return to lab]]

## Ticket 7

A power action succeeds but the guest records an unclean shutdown. Tools is unavailable.

1. Choose the better conclusion. **A** — Guaranteed orderly shutdown. **B** — Virtual power cut.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The OS shuts down cleanly from inside the guest.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Virtual power cut.
> 2. A completed power task alone does not prove guest shutdown.
> 3. Guest event history and Tools status.
> 4. The guest can stop itself even if Tools is unavailable.
>
> [[W01D4 - Guest operations and recovery]] · [[W01D4 - Practice|Return to lab]]

## Ticket 8

A remote operator sees a published ISO name. WAN is down and there is no cached file.

1. Choose the better conclusion. **A** — Missing local content. **B** — Insufficient guest memory.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Content is cached but the VM cannot unlock disks.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Missing local content.
> 2. Metadata does not supply installation bytes.
> 3. Inspect item download state at the subscriber.
> 4. Verify encryption key availability.
>
> [[W01D5 - Templates and encryption]] · [[W01D5 - Practice|Return to lab]]

## Ticket 9

A host pair cannot negotiate encrypted migration. The security policy forbids cleartext.

1. Choose the better conclusion. **A** — Allow opportunistic fallback. **B** — Block migration.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A storage-only encryption requirement is stated.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Block migration.
> 2. The transport requirement is mandatory.
> 3. Inspect effective migration encryption and peer support.
> 4. Assess disk protection and keys separately from live transport.
>
> [[W01D5 - Templates and encryption]] · [[W01D5 - Practice|Return to lab]]

## Ticket 10

A guest reaches local peers on VLAN 42. A remote peer becomes unreachable after an uplink switch change.

1. Choose the better conclusion. **A** — Guest lacks a CPU reservation. **B** — VLAN path mismatch.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Only one guest now fails even locally.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — VLAN path mismatch.
> 2. Local delivery can bypass the uplink.
> 3. Check allowed VLANs on the active physical port.
> 4. Check its NIC connection, addressing and effective security policy.
>
> [[W02D1 - Packet path and security]] · [[W02D1 - Practice|Return to lab]]

## Ticket 11

An appliance sends frames with a source address different from the effective virtual NIC address.

1. Choose the better conclusion. **A** — Forged Transmits evaluation. **B** — Inbound MAC change evaluation.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The guest changes its effective address and stops receiving.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Forged Transmits evaluation.
> 2. The affected traffic leaves the guest.
> 3. Compare frame direction and effective port policy.
> 4. Inspect MAC Address Changes.
>
> [[W02D1 - Packet path and security]] · [[W02D1 - Practice|Return to lab]]

## Ticket 12

The migration network uses 9000-byte MTU at both ends and one transit link at 1500.

1. Choose the better conclusion. **A** — Path MTU inconsistency. **B** — Missing VM template.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Every hop is consistent but vMotion is disabled on the adapter.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Path MTU inconsistency.
> 2. The smallest supported hop constrains intact frames.
> 3. Compare switch, uplink and vmk MTUs.
> 4. Enable the required service through an approved change.
>
> [[W02D2 - VMkernel and switching]] · [[W02D2 - Practice|Return to lab]]

## Ticket 13

Two hosts have identically named port groups. Only one carries VLAN 70.

1. Choose the better conclusion. **A** — Configuration drift. **B** — Guaranteed same network.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Both hosts join one distributed port group.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Configuration drift.
> 2. Display names do not determine frame tagging.
> 3. Inspect effective VLAN IDs on both hosts.
> 4. Still inspect uplink mapping and physical trunks.
>
> [[W02D2 - VMkernel and switching]] · [[W02D2 - Practice|Return to lab]]

## Ticket 14

The array reports 4 TB. ESXi sees 4 TB but VMFS remains 2 TB.

1. Choose the better conclusion. **A** — Array capacity missing. **B** — Filesystem expansion pending.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **ESXi still sees 2 TB.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Filesystem expansion pending.
> 2. The new device size is already visible.
> 3. Inspect usable free space on the backing extent.
> 4. Check array presentation and host rescan first.
>
> [[W02D3 - VMFS and datastore growth]] · [[W02D3 - Practice|Return to lab]]

## Ticket 15

Four paths share two adapters but every route crosses switch X.

1. Choose the better conclusion. **A** — Independent fabrics. **B** — Shared failure point.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Two paths now traverse independent switch Y.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Shared failure point.
> 2. The switch is common to every path.
> 3. Draw initiator-to-target routes with switch names.
> 4. Check controller and power independence before claiming end-to-end redundancy.
>
> [[W02D4 - iSCSI and multipathing]] · [[W02D4 - Practice|Return to lab]]

## Ticket 16

A new 80 GB disk can use gold only. Gold has 50 GB available. Silver has 200 GB.

1. Choose the better conclusion. **A** — Select silver automatically. **B** — Insufficient eligible capacity.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A second eligible gold target has 100 GB usable.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Insufficient eligible capacity.
> 2. A rule match and sufficient space are both required.
> 3. Inspect the compatibility and capacity columns.
> 4. Select it if remaining constraints and reserves are satisfied.
>
> [[W02D5 - Policy decisions]] · [[W02D5 - Practice|Return to lab]]

## Ticket 17

A proposed ESA cluster uses fast flash devices with unverified platform support.

1. Choose the better conclusion. **A** — Stop for compatibility evidence. **B** — Proceed based on media type.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Only the boot drive appears claimable.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Stop for compatibility evidence.
> 2. Device speed alone cannot demonstrate qualification.
> 3. Find the supported release and hardware combination.
> 4. Exclude it and resolve the missing eligible devices.
>
> [[W03D1 - Build a vSAN cluster]] · [[W03D1 - Practice|Return to lab]]

## Ticket 18

The witness and replica B remain connected while replica A is isolated. Each has one vote.

1. Choose the better conclusion. **A** — B side can serve. **B** — A can independently write.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Only the witness survives.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — B side can serve.
> 2. The B side has data and majority.
> 3. Count connected votes and data components.
> 4. The witness lacks the data required for recovery.
>
> [[W03D2 - Quorum and rack failures]] · [[W03D2 - Practice|Return to lab]]

## Ticket 19

A 4+2 layout must store 800 GB logical before overhead.

1. Choose the better conclusion. **A** — 1200 GB. **B** — 1600 GB.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A two-copy mirror is chosen.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — 1200 GB.
> 2. Six chunks hold four chunks worth of logical data.
> 3. Compare the actual policy layout and independent domains.
> 4. Budget 1600 GB plus reserves, with a different protection level.
>
> [[W03D3 - Mirrors and parity]] · [[W03D3 - Practice|Return to lab]]

## Ticket 20

Permanent removal requires 500 GB migration. Only 450 GB is eligible.

1. Choose the better conclusion. **A** — Postpone evacuation. **B** — Use a temporary reduced-protection mode as a permanent fix.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A destination is added with suitable capacity.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Postpone evacuation.
> 2. Retirement requires a sustainable placement.
> 3. Run the migration precheck and inspect resync backlog.
> 4. Repeat the precheck and confirm compliance before removal.
>
> [[W03D4 - Maintenance and resync]] · [[W03D4 - Practice|Return to lab]]

## Ticket 21

Usable capacity is 900 GB including 100 GB reserved. 600 GB is occupied. Growth is 25 GB weekly.

1. Choose the better conclusion. **A** — Twelve weeks. **B** — Eight weeks.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A one-time import consumes 100 GB now.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Eight weeks.
> 2. Only 200 GB remains after reserve.
> 3. Check whether the usage and growth figures use the same unit.
> 4. Four weeks remain at the same growth rate.
>
> [[W03D5 - Efficiency and capacity]] · [[W03D5 - Practice|Return to lab]]

## Ticket 22

Three pods run. Only two are ready and the Service selector matches all three.

1. Choose the better conclusion. **A** — Two ordinary ready backends. **B** — Three healthy backends.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The Service selector matches none.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Two ordinary ready backends.
> 2. Running and ready are different states.
> 3. Read readiness conditions and EndpointSlices.
> 4. No matching backend is available.
>
> [[W04D1 - Supervisor and VKS]] · [[W04D1 - Practice|Return to lab]]

## Ticket 23

A standalone pod was deleted. It has no owner controller.

1. Choose the better conclusion. **A** — No automatic replica reconciliation. **B** — A Deployment must recreate it.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A Deployment owns the matching ReplicaSet.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — No automatic replica reconciliation.
> 2. No controller requests the missing replica.
> 3. Inspect owner references and desired counts.
> 4. The controller attempts to restore the requested count.
>
> [[W04D1 - Supervisor and VKS]] · [[W04D1 - Practice|Return to lab]]

## Ticket 24

Clients resolve a VIP correctly but its health pool is empty. Node addresses respond directly.

1. Choose the better conclusion. **A** — Proof of a healthy API. **B** — Backend check failure.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The client instead resolves an old VIP.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Backend check failure.
> 2. A successful direct test skips the load-balancer path.
> 3. Inspect probe path, expected response and source network.
> 4. Correct name resolution first.
>
> [[W04D2 - Supervisor network design]] · [[W04D2 - Practice|Return to lab]]

## Ticket 25

A namespace has 10 GiB left and permits both 4 GiB and 8 GiB classes. A request needs one of each.

1. Choose the better conclusion. **A** — Quota shortfall. **B** — Missing class binding.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Two 4 GiB workers are requested.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Quota shortfall.
> 2. Twelve GiB exceeds available quota.
> 3. Inspect the admission event and current namespace consumption.
> 4. Eight GiB fits the simplified budget before additional overhead.
>
> [[W04D3 - Namespace access]] · [[W04D3 - Practice|Return to lab]]

## Ticket 26

The PVC is pending with delayed binding and no consuming pod.

1. Choose the better conclusion. **A** — Wait for a consumer decision. **B** — Immediately recreate storage.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A consumer exists and the named class is absent.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Wait for a consumer decision.
> 2. Some provisioning is intentionally deferred.
> 3. Check binding mode and claim events.
> 4. Resolve class availability and policy mapping.
>
> [[W04D3 - Namespace access]] · [[W04D3 - Practice|Return to lab]]

## Ticket 27

Supervisor lists namespaces. Creating a volume returns a policy compatibility event.

1. Choose the better conclusion. **A** — API endpoint unreachable. **B** — Storage path failure.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The API cannot be reached at all.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Storage path failure.
> 2. The control plane processed the request.
> 3. Compare storage policy with eligible datastore capabilities.
> 4. Start with endpoint resolution, routes and listener health.
>
> [[W04D4 - Supervisor readiness]] · [[W04D4 - Practice|Return to lab]]

## Ticket 28

Three workers use 6 GiB each. A fourth must start before any old node drains. Quota is 20 GiB.

1. Choose the better conclusion. **A** — Two GiB spare is sufficient. **B** — Replacement blocked by four GiB.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Quota increases to 24 GiB.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Replacement blocked by four GiB.
> 2. Surge demand reaches 24 GiB.
> 3. Inspect node pool strategy and projected peak.
> 4. Worker memory fits the simplified model. Recheck other consumers.
>
> [[W04D5 - VKS and VM Service]] · [[W04D5 - Practice|Return to lab]]

## Ticket 29

An extension is registered but absent from one Supervisor.

1. Choose the better conclusion. **A** — Target installation is incomplete. **B** — Global registration proves readiness.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The service is ready but a tenant is denied.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Target installation is incomplete.
> 2. The catalog and target state are separate.
> 3. Inspect installation conditions for that target.
> 4. Check permissions and namespace entitlements.
>
> [[W04D5 - VKS and VM Service]] · [[W04D5 - Practice|Return to lab]]

## Ticket 30

Forward resolution succeeds. The appliance address points back to a retired name.

1. Choose the better conclusion. **A** — Incorrect reverse mapping. **B** — Time synchronization alone.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Names agree but tokens are prematurely invalid.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Incorrect reverse mapping.
> 2. The inconsistent record maps address to name.
> 3. Query the relevant resolver from the management network.
> 4. Compare clocks and token validity intervals.
>
> [[W05D1 - VVF deployment]] · [[W05D1 - Practice|Return to lab]]

## Ticket 31

The chosen product is VVF. An engineer expects every full VCF automation component to appear.

1. Choose the better conclusion. **A** — Review product-specific component scope. **B** — Assume installer failure.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **An expected Operations endpoint is absent.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Review product-specific component scope.
> 2. The selected offering governs included services.
> 3. Compare the selected product and release documentation.
> 4. Check the deployment tasks and component health.
>
> [[W05D1 - VVF deployment]] · [[W05D1 - Practice|Return to lab]]

## Ticket 32

A user can power off production despite a narrow training role. A second group is granted broader access.

1. Choose the better conclusion. **A** — Additional permission path. **B** — Training role alone.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The user cannot sign in anywhere.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Additional permission path.
> 2. The effective grant can come from another group.
> 3. Review all memberships and inherited permissions.
> 4. Resolve authentication before checking object privileges.
>
> [[W05D2 - Identity and authorization]] · [[W05D2 - Practice|Return to lab]]

## Ticket 33

The management appliance is lost. A recent encrypted backup survives but its recovery secret is unavailable.

1. Choose the better conclusion. **A** — License reassignment restores inventory. **B** — Recovery dependency missing.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A password is recovered but the destination host is unavailable.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Recovery dependency missing.
> 2. The backup must be decryptable.
> 3. Confirm independent access to the approved recovery store.
> 4. Identify a supported reachable restore target.
>
> [[W05D3 - Licensing and appliance protection]] · [[W05D3 - Practice|Return to lab]]

## Ticket 34

An organization has 160 entitled units and 125 assigned. It requests another 40.

1. Choose the better conclusion. **A** — Enough capacity. **B** — Short by five.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Ten existing units are released.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Short by five.
> 2. Thirty-five remain unassigned.
> 3. Confirm product and unit type before adding usage.
> 4. Forty-five are available, leaving five after assignment.
>
> [[W05D3 - Licensing and appliance protection]] · [[W05D3 - Practice|Return to lab]]

## Ticket 35

A collector uses an IP address absent from the renewed certificate. Its FQDN is listed.

1. Choose the better conclusion. **A** — Guaranteed password expiry. **B** — Endpoint identity mismatch.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Both clients use the correct FQDN but one pins the retired key.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Endpoint identity mismatch.
> 2. Trust validation includes the requested address or name.
> 3. Compare the configured endpoint with certificate names.
> 4. Verify and update the approved pin through change control.
>
> [[W05D4 - Certificate trust]] · [[W05D4 - Practice|Return to lab]]

## Ticket 36

The image matches on all hosts. Only one uses an incorrect DNS server.

1. Choose the better conclusion. **A** — Mandatory firmware replacement. **B** — Configuration drift.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **An unapproved driver is installed.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Configuration drift.
> 2. An image scan does not establish every host setting.
> 3. Compare the effective host profile or configuration profile.
> 4. Recheck software image compliance and device support.
>
> [[W05D5 - Host configuration and lifecycle]] · [[W05D5 - Practice|Return to lab]]

## Ticket 37

Both remote accounts go stale simultaneously while the local cluster stays current.

1. Choose the better conclusion. **A** — Conclusive global analytics loss. **B** — Shared remote collector path.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Only one remote account fails.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Shared remote collector path.
> 2. The issue follows one site.
> 3. Inspect proxy heartbeat, transport and freshest samples.
> 4. Check its endpoint trust, credentials and permissions.
>
> [[W06D1 - Analytics architecture]] · [[W06D1 - Practice|Return to lab]]

## Ticket 38

Events reach the receiver but searches for last year return nothing. Retention is 30 days.

1. Choose the better conclusion. **A** — Increase current search window indefinitely. **B** — Search the external archive.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A fresh event is missing too.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Search the external archive.
> 2. Expired events may already have been purged.
> 3. Check retention and the oldest searchable event.
> 4. Investigate forwarding and ingestion separately.
>
> [[W06D2 - Centralized logs]] · [[W06D2 - Practice|Return to lab]]

## Ticket 39

A VM spike is at 13:00 UTC. A backup starts at 15:10 UTC+2.

1. Choose the better conclusion. **A** — Backup begins ten minutes later. **B** — Backup directly precedes the spike.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Backup started at 14:50 UTC+2.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Backup begins ten minutes later.
> 2. Converting to UTC gives 13:10.
> 3. Normalize the timestamps and verify time sources.
> 4. It precedes the spike by ten minutes but causation remains unproven.
>
> [[W06D3 - Correlate metrics and logs]] · [[W06D3 - Practice|Return to lab]]

## Ticket 40

A raw search finds seven failures. A parsed outcome filter finds five.

1. Choose the better conclusion. **A** — Assume two users were deleted. **B** — Inspect extraction of two events.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The missing two belong to an excluded site.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Inspect extraction of two events.
> 2. Field extraction can exclude matching raw text.
> 3. Compare the unmatched raw lines with the parser schema.
> 4. Align the source scope before blaming parsing.
>
> [[W06D4 - Explore Logs]] · [[W06D4 - Practice|Return to lab]]

## Ticket 41

The owner sees all three sites. The reader sees only one. Both use the same dashboard interval.

1. Choose the better conclusion. **A** — Guaranteed receiver outage. **B** — Dataset permissions.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Both see empty widgets but raw events exist.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Dataset permissions.
> 2. The owner demonstrates data exists.
> 3. Compare authorized scope and widget overrides.
> 4. Check extracted fields and saved query conditions.
>
> [[W06D5 - Content packs and dashboards]] · [[W06D5 - Practice|Return to lab]]

## Ticket 42

The cluster selector changes the list but the chart stays fixed on one VM.

1. Choose the better conclusion. **A** — Change the report schedule. **B** — Check the receiving widget.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The chart updates but an export is never generated.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Check the receiving widget.
> 2. Only the second interaction fails.
> 3. Inspect list output and chart input configuration.
> 4. Investigate the report schedule and execution result.
>
> [[W07D1 - Reports and dashboards]] · [[W07D1 - Practice|Return to lab]]

## Ticket 43

Trigger requires three consecutive samples above 80. Values are 82, 80, 83, 85, 84.

1. Choose the better conclusion. **A** — First trigger at three. **B** — First trigger at five.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Operator changes to greater than or equal.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — First trigger at five.
> 2. The value 80 resets a strict-above sequence.
> 3. Inspect threshold operator and collection interval.
> 4. The first three samples qualify.
>
> [[W07D2 - Policies and thresholds]] · [[W07D2 - Practice|Return to lab]]

## Ticket 44

An active alert exists. Its outbound message never arrives.

1. Choose the better conclusion. **A** — Threshold not crossed. **B** — Notification path.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The expected alert is absent instead.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Notification path.
> 2. The alert has already been created.
> 3. Inspect routing criteria and destination health.
> 4. Review effective policy and symptom state.
>
> [[W07D2 - Policies and thresholds]] · [[W07D2 - Practice|Return to lab]]

## Ticket 45

A VM has six allocated vCPUs for three days at two dollars each per day. CPU is 20 percent busy.

1. Choose the better conclusion. **A** — 7.20 dollars. **B** — 36 dollars.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Billing changes to proportional usage at the same rate.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — 36 dollars.
> 2. The contract bills allocation.
> 3. Confirm the rate unit and assignment time.
> 4. With uniform measured use the example charge becomes 7.20 dollars.
>
> [[W07D3 - Cost allocation]] · [[W07D3 - Practice|Return to lab]]

## Ticket 46

Two workloads perform 1000 IOPS each. One sends 8 KiB requests and one sends 32 KiB requests.

1. Choose the better conclusion. **A** — Identical throughput. **B** — Fourfold throughput difference.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The second rate falls to 250 IOPS.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Fourfold throughput difference.
> 2. Transfer rate depends on request size as well as count.
> 3. Compare throughput in matching time intervals.
> 4. Throughputs become equal despite differing IOPS.
>
> [[W07D4 - Storage performance]] · [[W07D4 - Practice|Return to lab]]

## Ticket 47

A database service was discovered yesterday. The agent is offline today.

1. Choose the better conclusion. **A** — Verified current availability. **B** — Current health unknown.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **The agent recovers but queries remain slow.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Current health unknown.
> 2. Discovery is a historical observation.
> 3. Check agent heartbeat and recent transaction samples.
> 4. Inspect application latency and dependencies.
>
> [[W07D5 - Guest visibility and compliance]] · [[W07D5 - Practice|Return to lab]]

## Ticket 48

A host passed compliance, then was reinstalled with a different build.

1. Choose the better conclusion. **A** — Carry forward the previous result. **B** — Reassess the rebuilt system.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **A current exception exists for one control.** What follows now?

> [!success]- Review the four decisions
> 1. **B** — Reassess the rebuilt system.
> 2. The assessed configuration changed.
> 3. Verify benchmark applicability and collect fresh evidence.
> 4. Document the exception scope and expiration separately.
>
> [[W07D5 - Guest visibility and compliance]] · [[W07D5 - Practice|Return to lab]]

## Ticket 49

The target host cannot access the source local datastore but a compatible target datastore exists.

1. Choose the better conclusion. **A** — Move compute and files. **B** — Compute-only migration.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **Both hosts can access the same backing files.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Move compute and files.
> 2. The VM needs accessible disks after the move.
> 3. Review both destination storage and migration compatibility.
> 4. Compute-only migration may suffice if other checks pass.
>
> [[W08D1 - Automation and migration]] · [[W08D1 - Practice|Return to lab]]

## Ticket 50

A workflow lost its connection after provisioning. An object with the same request identity already exists.

1. Choose the better conclusion. **A** — Reconcile existing state. **B** — Start another clone immediately.
2. Which fact supports the decision and weakens the other choice?
3. What evidence would you collect before acting?
4. Reassess the case with one change. **No object exists and a quota denial was recorded.** What follows now?

> [!success]- Review the four decisions
> 1. **A** — Reconcile existing state.
> 2. A timeout does not prove the operation failed.
> 3. Compare the recorded request, inventory identity and required outputs.
> 4. Resolve the denial before retrying the approved request.
>
> [[W08D2 - Tenant and monitoring capstone]] · [[W08D2 - Practice|Return to lab]]
