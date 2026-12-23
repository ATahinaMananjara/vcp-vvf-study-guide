# Key A

Count one point only for the exact selection. Record incorrect and uncertain choices by objective.

## 1 · B

Objective 2.5 · [[W04D5 - VKS and VM Service]] · [Technical reading](https://blogs.vmware.com/cloud-foundation/2025/06/17/kubernetes-on-vmware-cloud-foundation-9-0-a-single-platform-for-all-workloads/)

- **A · Release compatibility check** — Use this to verify an intended Kubernetes version is supported before starting.
- **B · Pod disruption budget** — Use this to constrain how many replicas may become unavailable during voluntary eviction.
- **C · Node replacement** — Use this to bring up an updated worker before removing an older one.
- **D · Node pool scaling** — Use this to increase the number of workers of an existing shape.

## 2 · B

Objective 4.1 · [[W05D1 - VVF deployment]] · [Technical reading](https://knowledge.broadcom.com/external/article/414456/vcf-900-deployment-fails-with-vcf-instal.html)

- **A · vCenter** — Use this to administer inventory and coordinated host operations.
- **B · VCF Installer** — Use this to validate infrastructure inputs for a new VVF 9 environment.
- **C · VCF Operations for Logs** — Use this to search raw infrastructure events across hosts.
- **D · VCF Operations** — Use this to forecast exhaustion across several managed clusters.

## 3 · A

Objective 4.3 · [[W07D2 - Policies and thresholds]] · [Technical reading](https://knowledge.broadcom.com/external/article/463241/vcf-operations-triggers-recurring-esxi-h.html)

- **A · Persistence setting** — Use this to ignore an isolated sample by waiting for repeated violations.
- **B · Dynamic threshold** — Use this to adapt to learned daily changes in normal load.
- **C · Static threshold** — Use this to enforce an absolute maximum regardless of history.
- **D · Policy assignment** — Use this to apply a monitoring configuration to one business group.

## 4 · B, D

Objective 2.1 · [[W01D1 - Host and appliance]] · [Technical reading](https://blogs.vmware.com/cloud-foundation/2025/06/17/now-available-vmware-vsphere-foundation-9-0/)

- **A · VMware Tools** — Use this to provide a guest communication channel for orderly shutdown.
- **B · ESXi** — Use this to schedule two independent guest operating systems directly on a rack server.
- **C · Workstation** — Use this to start a Linux guest from a Windows desktop application.
- **D · vCenter** — Use this to coordinate inventory and operations across six hosts.

## 5 · C, D

Objective 2.2 · [[W01D2 - Placement and resource controls]] · [Technical reading](https://knowledge.broadcom.com/external/article/427723/how-vsphere-ha-respects-affinity-rules-w.html)

- **A · VM affinity** — Use this to favor co-location of two tightly coupled VMs.
- **B · VM–host rule** — Use this to constrain a licensed workload to a specific server group.
- **C · VM anti-affinity** — Use this to separate two replicas across hosts.
- **D · VM automation override** — Use this to exclude one guest from automatic load-balancing moves.

## 6 · B, D

Objective 2.5 · [[W04D3 - Namespace access]] · [Technical reading](https://knowledge.broadcom.com/external/article/424898/how-to-configure-kubernetes-rbac-for-vks.html)

- **A · StorageClass** — Use this to select provisioning behavior for a Kubernetes storage request.
- **B · PersistentVolume** — Use this to represent the cluster storage resource bound to the request.
- **C · PersistentVolumeClaim** — Use this to request 20 GiB of durable storage from a workload namespace.
- **D · vSphere storage policy** — Use this to express infrastructure requirements for the backing disk.

## 7 · C

Objective 4.2 · [[W05D4 - Certificate trust]] · [Technical reading](https://knowledge.broadcom.com/external/article/340180/virtual-volumes-and-vmware-certificate-a.html)

- **A · Certificate pin** — Use this to explain why one integration expects the previous certificate after renewal.
- **B · Trust anchor** — Use this to identify the trusted root where certificate validation terminates.
- **C · Subject alternative name** — Use this to check whether the certificate covers the configured endpoint name.
- **D · Validity interval** — Use this to determine whether a certificate is premature or expired.

## 8 · A

Objective 4.3 · [[W07D4 - Storage performance]] · [Technical reading](https://knowledge.broadcom.com/external/article/420266/resync-is-not-progressing-on-vsan-cluste.html)

- **A · Resync backlog** — Use this to estimate the volume still to be rebuilt.
- **B · Control VM comparison** — Use this to test whether a slowdown affects other guests sharing the datastore.
- **C · Object placement** — Use this to map one virtual disk to its backing components.
- **D · Guest workload history** — Use this to check when an application began issuing larger reads.

## 9 · A

Objective 2.5 · [[W04D1 - Supervisor and VKS]] · [Technical reading](https://blogs.vmware.com/cloud-foundation/2025/06/17/kubernetes-on-vmware-cloud-foundation-9-0-a-single-platform-for-all-workloads/)

- **A · ReplicaSet** — Use this to maintain a count of matching pods for a Deployment.
- **B · Scheduler** — Use this to assign pending pods to eligible nodes.
- **C · Deployment** — Use this to declare a rolling update of stateless application replicas.
- **D · Service** — Use this to provide a stable access point to changing pod addresses.

## 10 · C

Objective 2.2 · [[W01D3 - Choose VM hardware]] · [Technical reading](https://knowledge.broadcom.com/external/article?legacyId=1031280)

- **A · VMXNET3** — Use this to reduce guest networking overhead with a virtualization-aware driver.
- **B · VM compatibility level** — Use this to determine which virtual devices an older destination can present.
- **C · Hot add** — Use this to increase memory while a supported guest remains online.
- **D · PVSCSI** — Use this to provide an optimized disk controller for a guest with the required driver.

## 11 · A, B

Objective 4.3 · [[W07D2 - Policies and thresholds]] · [Technical reading](https://knowledge.broadcom.com/external/article/463241/vcf-operations-triggers-recurring-esxi-h.html)

- **A · Notification rule** — Use this to route matching alerts to an outbound destination.
- **B · Recommendation** — Use this to suggest an operator response to a detected issue.
- **C · Symptom** — Use this to express a threshold violation maintained across samples.
- **D · Alert definition** — Use this to combine observed conditions into a classified problem.

## 12 · C

Objective 2.3 · [[W03D2 - Quorum and rack failures]] · [Technical reading](https://knowledge.broadcom.com/external/article/423188/vsan-object-health-shows-all-objects-in.html)

- **A · Resynchronization** — Use this to bring stale components back up to date after reconnection.
- **B · Quorum** — Use this to determine which partition holds the majority needed to proceed.
- **C · Witness component** — Use this to contribute a vote without storing another complete data copy.
- **D · Fault domain** — Use this to represent hosts sharing a rack power supply.

## 13 · C

Objective 2.3 · [[W02D3 - VMFS and datastore growth]] · [Technical reading](https://knowledge.broadcom.com/external/article/400844/the-reported-capacity-of-a-vmfs-datastor.html)

- **A · Guest partition growth** — Use this to consume adjacent unallocated sectors already visible inside the VM.
- **B · VMFS expansion** — Use this to claim available space after the device already reports its larger size.
- **C · Device rescan** — Use this to discover a LUN size change previously invisible to ESXi.
- **D · Virtual disk expansion** — Use this to increase a guest disk’s advertised size using free datastore capacity.

## 14 · D

Objective 2.2 · [[W01D2 - Placement and resource controls]] · [Technical reading](https://knowledge.broadcom.com/external/article/427723/how-vsphere-ha-respects-affinity-rules-w.html)

- **A · Fault Tolerance** — Use this to maintain a synchronized secondary for a supported critical VM.
- **B · Proactive HA** — Use this to act on a hardware provider warning before failure.
- **C · vSphere HA** — Use this to restart guests after an unexpected server outage.
- **D · DRS** — Use this to move running guests to relieve a CPU imbalance.

## 15 · C

Objective 4.2 · [[W05D5 - Host configuration and lifecycle]] · [Technical reading](https://knowledge.broadcom.com/external/article/379388/managing-esx-host-lifecycle-operations-w.html)

- **A · Hardware support manager** — Use this to integrate supported firmware updates with lifecycle operations.
- **B · Configuration profile** — Use this to standardize cluster host settings such as time sources.
- **C · Desired image** — Use this to specify the host base build and supported software components.
- **D · Auto Deploy** — Use this to provision a stateless host through network boot.

## 16 · B

Objective 2.2 · [[W01D2 - Placement and resource controls]] · [Technical reading](https://knowledge.broadcom.com/external/article/427723/how-vsphere-ha-respects-affinity-rules-w.html)

- **A · Reservation** — Use this to guarantee a minimum CPU entitlement before accepting a power-on.
- **B · Limit** — Use this to hold a VM below a contracted ceiling on an idle host.
- **C · Shares** — Use this to give a busy sibling twice the relative priority during contention.
- **D · Admission control** — Use this to retain restart headroom before admitting more workloads.

## 17 · A, B

Objective 4.2 · [[W05D4 - Certificate trust]] · [Technical reading](https://knowledge.broadcom.com/external/article/340180/virtual-volumes-and-vmware-certificate-a.html)

- **A · Trust store update** — Use this to allow a client to validate an approved new issuer.
- **B · Subordinate VMCA** — Use this to retain automated issuance under a parent enterprise authority.
- **C · VMCA default issuance** — Use this to automate managed host certificates using the built-in issuing authority.
- **D · Machine SSL replacement** — Use this to change the certificate presented by the vCenter endpoint alone.

## 18 · B

Objective 4.2 · [[W05D5 - Host configuration and lifecycle]] · [Technical reading](https://knowledge.broadcom.com/external/article/379388/managing-esx-host-lifecycle-operations-w.html)

- **A · Remediation** — Use this to bring a host to the approved target state.
- **B · Compliance scan** — Use this to identify installed packages that differ from the chosen target.
- **C · Remediation precheck** — Use this to identify evacuation or readiness blockers before host changes.
- **D · Interoperability review** — Use this to check that an intended product combination is supported.

## 19 · C

Objective 4.1 · [[W08D2 - Tenant and monitoring capstone]] · [Technical reading](https://knowledge.broadcom.com/external/article/435635)

- **A · Fresh event search** — Use this to demonstrate renewed ingestion after the repair.
- **B · Namespace inventory** — Use this to compare visible VM images across two tenants.
- **C · Admission event** — Use this to identify the precise quota that rejected a request.
- **D · Collector trust check** — Use this to diagnose missing telemetry after endpoint certificate rotation.

## 20 · A

Objective 2.3 · [[W03D5 - Efficiency and capacity]] · [Technical reading](https://knowledge.broadcom.com/external/article/437250/upgrade-path-from-vsphere-8x-to-vmware.html)

- **A · Operational reserve** — Use this to retain space for transient storage work.
- **B · Compression** — Use this to encode repetitive content in fewer bytes.
- **C · Thin provisioning** — Use this to allocate additional backing space only as writes occur.
- **D · Deduplication** — Use this to avoid storing identical blocks repeatedly where supported.

## 21 · D

Objective 4.2 · [[W05D2 - Identity and authorization]] · [Technical reading](https://knowledge.broadcom.com/external/article/379446/failure-to-create-new-vapp-on-vcenter-or.html)

- **A · Permission** — Use this to bind a principal and a set of rights to a specific inventory object.
- **B · Role** — Use this to bundle the permitted inventory operations into a reusable definition.
- **C · Security Token Service** — Use this to issue signed evidence of a successful sign-in.
- **D · Identity source** — Use this to make a supported corporate directory available for authentication.

## 22 · D

Objective 4.3 · [[W07D1 - Reports and dashboards]] · [Technical reading](https://knowledge.broadcom.com/external/article/391338/pdf-reports-from-vcf-operations-shows-in.html)

- **A · Report template** — Use this to combine several views in a printable output.
- **B · Widget interaction** — Use this to pass the current selection into a dependent chart.
- **C · Report schedule** — Use this to generate a fresh summary every Monday.
- **D · View** — Use this to define object columns and transformations for a reusable list.

## 23 · C

Objective 4.3 · [[W06D4 - Explore Logs]] · [Technical reading](https://knowledge.broadcom.com/external/article/433041/partition-index-text-match-filter-is-not.html)

- **A · Source filter** — Use this to restrict an investigation to one origin.
- **B · Group by** — Use this to organize matching failures into separate client buckets.
- **C · Time filter** — Use this to exclude events outside an incident interval.
- **D · Distinct count** — Use this to measure the number of unique accounts involved despite retries.

## 24 · A, C

Objective 2.2 · [[W01D5 - Templates and encryption]] · [Technical reading](https://knowledge.broadcom.com/external/article/386700/error-on-trying-to-addreplicate-an-encry.html)

- **A · Native Key Provider backup** — Use this to recover key material after a management system loss.
- **B · Required encrypted vMotion** — Use this to prevent migration over an unencrypted channel.
- **C · Opportunistic encrypted vMotion** — Use this to prefer encryption but allow migration when unavailable.
- **D · VM encryption** — Use this to protect a VM’s stored files using keys.

## 25 · B

Objective 2.2 · [[W08D1 - Automation and migration]] · [Technical reading](https://knowledge.broadcom.com/external/article/345984/aria-automation-orchestrator-8x-workflow.html)

- **A · Storage vMotion** — Use this to relocate virtual disks while keeping execution on the same host.
- **B · Compute vMotion** — Use this to move a running guest to a compatible host while retaining shared storage.
- **C · Combined migration** — Use this to move both execution and local disks to another host and datastore.
- **D · EVC** — Use this to offer compatible CPU features across supported generations of one vendor.

## 26 · D

Objective 2.5 · [[W08D2 - Tenant and monitoring capstone]] · [Technical reading](https://knowledge.broadcom.com/external/article/435635)

- **A · Source-side log** — Use this to confirm an application emitted an event before collection.
- **B · Collector status** — Use this to inspect the integration path from source to analytics.
- **C · Storage compatibility** — Use this to determine which datastore meets a requested policy.
- **D · VM class binding** — Use this to establish that a requested worker shape is available to the tenant.

## 27 · A

Objective 4.2 · [[W05D3 - Licensing and appliance protection]] · [Technical reading](https://knowledge.broadcom.com/external/article/437250/upgrade-path-from-vsphere-8x-to-vmware.html)

- **A · VAMI backup** — Use this to schedule an independent copy of appliance configuration and data.
- **B · Business Services Console** — Use this to access the organization’s subscription entitlement for the license workflow.
- **C · VCF Operations licensing** — Use this to manage the subscription license assignment for a VVF 9 environment.
- **D · Appliance installer restore** — Use this to reconstruct a lost management appliance from a supported backup.

## 28 · A

Objective 2.3 · [[W03D3 - Mirrors and parity]] · [Technical reading](https://knowledge.broadcom.com/external/article/423188/vsan-object-health-shows-all-objects-in.html)

- **A · RAID 6** — Use this to retain two-failure protection using double parity.
- **B · RAID 5** — Use this to use single-parity protection with suitable placement.
- **C · FTT 0** — Use this to accept loss of the sole component for disposable scratch data.
- **D · RAID 1 mirror** — Use this to store two complete copies for single-failure protection.

## 29 · A, B

Objective 2.3 · [[W03D1 - Build a vSAN cluster]] · [Technical reading](https://knowledge.broadcom.com/external/article/405876/raid5-objects-not-immediately-converted.html)

- **A · ESA storage pool** — Use this to organize supported single-tier devices on one host without OSA disk groups.
- **B · Witness appliance** — Use this to supply an independent voting component for a two-data-node design.
- **C · vSAN VMkernel interface** — Use this to connect cluster peers for storage traffic.
- **D · OSA cache device** — Use this to identify the device serving the cache role in a traditional disk group.

## 30 · B

Objective 2.3 · [[W02D4 - iSCSI and multipathing]] · [Technical reading](https://knowledge.broadcom.com/external/article/311035/iscsi-connection-flapping-between-offlin.html)

- **A · LUN masking** — Use this to restrict which logical units an initiator can see at the array.
- **B · Target portal** — Use this to supply the array address and port for a storage session.
- **C · Initiator** — Use this to originate SCSI requests on the ESXi side.
- **D · Round Robin** — Use this to rotate I/O through eligible device paths.

## 31 · A

Objective 2.4 · [[W02D2 - VMkernel and switching]] · [Technical reading](https://knowledge.broadcom.com/external/article/410376/creating-a-new-vmkernel-adapter-on-a-sta.html)

- **A · Standard switch** — Use this to maintain switch configuration independently per host.
- **B · Distributed switch** — Use this to manage common port policy across a cluster through vCenter.
- **C · LACP** — Use this to negotiate a physical bundle with a supported distributed switch.
- **D · Originating virtual port** — Use this to choose an uplink by virtual port without a negotiated channel.

## 32 · C

Objective 2.2 · [[W01D4 - Guest operations and recovery]] · [Technical reading](https://knowledge.broadcom.com/external/article?legacyId=1031280)

- **A · Revert** — Use this to discard changes from a failed update using an existing restore point.
- **B · Delete snapshot** — Use this to retain the successful patch while retiring its restore point.
- **C · Consolidate disks** — Use this to resolve a remaining delta-chain warning after snapshot removal.
- **D · Restore backup** — Use this to recover after the entire source datastore is destroyed.

## 33 · D

Objective 2.2 · [[W01D1 - Host and appliance]] · [Technical reading](https://blogs.vmware.com/cloud-foundation/2025/06/17/now-available-vmware-vsphere-foundation-9-0/)

- **A · Direct Console User Interface** — Use this to review host management addressing at the physical console.
- **B · Host Client** — Use this to inspect the running VM list directly when central management is offline.
- **C · vSphere Client** — Use this to check the membership of several clusters through one console.
- **D · VAMI** — Use this to schedule an external file backup of the management appliance.

## 34 · D

Objective 2.4 · [[W02D1 - Packet path and security]] · [Technical reading](https://knowledge.broadcom.com/external/article/311724)

- **A · Forged Transmits** — Use this to reject outgoing frames whose source differs from the effective MAC.
- **B · Promiscuous mode** — Use this to allow an approved analyzer to observe other eligible traffic on the port group.
- **C · MAC Address Changes** — Use this to block inbound delivery after an unauthorized effective address change.
- **D · VLAN assignment** — Use this to separate two broadcast domains using tags.

## 35 · D

Objective 2.2 · [[W01D5 - Templates and encryption]] · [Technical reading](https://knowledge.broadcom.com/external/article/386700/error-on-trying-to-addreplicate-an-encry.html)

- **A · Full clone** — Use this to obtain a separate runnable copy that does not rely on parent disks.
- **B · Linked clone** — Use this to save space by retaining a dependency on base disks.
- **C · Subscribed library** — Use this to synchronize a catalog maintained by a remote publisher.
- **D · Template** — Use this to maintain a reusable golden VM for new deployments.

## 36 · B

Objective 2.1 · [[W01D1 - Host and appliance]] · [Technical reading](https://blogs.vmware.com/cloud-foundation/2025/06/17/now-available-vmware-vsphere-foundation-9-0/)

- **A · Virtual NIC** — Use this to give a guest an Ethernet endpoint.
- **B · Virtual disk** — Use this to retain a guest filesystem across power cycles.
- **C · Physical uplink** — Use this to carry virtual switch traffic to a physical network.
- **D · Virtual CPU** — Use this to present a schedulable processor to a guest.

## 37 · A

Objective 2.3 · [[W02D5 - Policy decisions]] · [Technical reading](https://knowledge.broadcom.com/external/article/405876/raid5-objects-not-immediately-converted.html)

- **A · Compatibility** — Use this to screen datastores against requirements before placement.
- **B · Free capacity** — Use this to determine whether a compatible target has room for another disk.
- **C · Compliance** — Use this to check whether an existing object still satisfies assigned requirements.
- **D · Accessibility** — Use this to determine whether the existing object can still answer reads.

## 38 · C, D

Objective 4.3 · [[W06D2 - Centralized logs]] · [Technical reading](https://knowledge.broadcom.com/external/article/463824/slowness-while-accessing-logs-dashboard.html)

- **A · Syslog forwarding** — Use this to send host messages to a remote destination.
- **B · Ingestion load balancer** — Use this to distribute incoming log connections across healthy receivers.
- **C · Field extraction** — Use this to turn a value embedded in message text into a searchable attribute.
- **D · Event retention** — Use this to determine how long older indexed messages remain available.

## 39 · B

Objective 4.3 · [[W07D3 - Cost allocation]] · [Technical reading](https://knowledge.broadcom.com/external/article/416064/how-to-enable-cost-drivers-allocation-mo.html)

- **A · Cost driver** — Use this to represent an underlying infrastructure expense.
- **B · Allocation rate** — Use this to price contracted CPU capacity independent of actual use.
- **C · Consumption rate** — Use this to price the measured resource units actually used.
- **D · Ownership tag** — Use this to attribute a VM’s charge to its department.

## 40 · A

Objective 2.5 · [[W04D5 - VKS and VM Service]] · [Technical reading](https://blogs.vmware.com/cloud-foundation/2025/06/17/kubernetes-on-vmware-cloud-foundation-9-0-a-single-platform-for-all-workloads/)

- **A · Workload Deployment** — Use this to run three replicas of a containerized API inside an existing cluster.
- **B · Supervisor service installation** — Use this to make a registered extension operational on a selected Supervisor.
- **C · VM Service** — Use this to provision a single declarative virtual appliance through Supervisor.
- **D · VKS** — Use this to manage a tenant Kubernetes cluster and worker lifecycle.

## 41 · B

Objective 4.4 · [[W08D1 - Automation and migration]] · [Technical reading](https://knowledge.broadcom.com/external/article/345984/aria-automation-orchestrator-8x-workflow.html)

- **A · Decision element** — Use this to choose a branch based on validation outcome.
- **B · Postcondition** — Use this to verify that the expected machine and tags exist after execution.
- **C · Request identifier** — Use this to correlate retries with the original provisioning operation.
- **D · Workflow input** — Use this to supply a deployment target at invocation.

## 42 · B

Objective 2.4 · [[W02D1 - Packet path and security]] · [Technical reading](https://knowledge.broadcom.com/external/article/311724)

- **A · Port group** — Use this to apply a common network policy to several guest ports.
- **B · Default gateway** — Use this to route a guest packet beyond its IP subnet.
- **C · Uplink** — Use this to carry frames from the host to the upstream switch.
- **D · VMkernel adapter** — Use this to supply the host’s own IP endpoint for a network service.

## 43 · A, C

Objective 2.3 · [[W02D3 - VMFS and datastore growth]] · [Technical reading](https://knowledge.broadcom.com/external/article/400844/the-reported-capacity-of-a-vmfs-datastor.html)

- **A · NFS** — Use this to mount a remote directory supplied by a NAS.
- **B · VMDK** — Use this to represent the blocks of one ordinary VM disk.
- **C · vSAN** — Use this to pool local devices across ESXi hosts into shared storage.
- **D · VMFS** — Use this to format a new shared block device with a cluster-aware filesystem.

## 44 · C

Objective 4.2 · [[W05D2 - Identity and authorization]] · [Technical reading](https://knowledge.broadcom.com/external/article/379446/failure-to-create-new-vapp-on-vcenter-or.html)

- **A · Propagation** — Use this to extend an existing assignment down an inventory branch.
- **B · Least privilege** — Use this to choose the narrowest rights and scope that allow a task.
- **C · Group membership review** — Use this to explain rights inherited from a second directory group.
- **D · Negative access check** — Use this to demonstrate that a training operator cannot alter a production VM.

## 45 · B

Objective 2.5 · [[W04D2 - Supervisor network design]] · [Technical reading](https://knowledge.broadcom.com/external/article/444814/supervisor-activation-fails-due-to-ip-ra.html)

- **A · Health probe** — Use this to decide whether a backend should receive a new request.
- **B · Zone** — Use this to represent a deployment failure boundary for placement.
- **C · Address pool** — Use this to reserve a range for automated endpoint allocation.
- **D · Virtual IP** — Use this to give clients one stable frontend address.

## 46 · A, B

Objective 2.3 · [[W03D5 - Efficiency and capacity]] · [Technical reading](https://knowledge.broadcom.com/external/article/437250/upgrade-path-from-vsphere-8x-to-vmware.html)

- **A · Scenario planning** — Use this to model the effect of onboarding a new department before it arrives.
- **B · Reclamation** — Use this to recover capacity from abandoned resources.
- **C · Rightsizing** — Use this to adjust oversized VMs based on measured demand.
- **D · Forecasting** — Use this to estimate when a growing cluster will exhaust its headroom.

## 47 · C, D

Objective 4.3 · [[W07D5 - Guest visibility and compliance]] · [Technical reading](https://knowledge.broadcom.com/external/article/453997/service-discovery-failing-for-builtin-an.html)

- **A · Service discovery** — Use this to identify running services and their relationships.
- **B · Hardening benchmark** — Use this to define a set of expected security controls.
- **C · Application metric** — Use this to observe customer transaction response time.
- **D · Compliance reassessment** — Use this to collect new control evidence after the host configuration changes.

## 48 · C

Objective 4.3 · [[W06D3 - Correlate metrics and logs]] · [Technical reading](https://knowledge.broadcom.com/external/article/391338/pdf-reports-from-vcf-operations-shows-in.html)

- **A · Metric** — Use this to represent CPU utilization sampled every five minutes.
- **B · Property** — Use this to record an object’s configured processor count.
- **C · Object identifier** — Use this to correlate a renamed VM with earlier observations.
- **D · Log entry** — Use this to capture the exact text emitted by a failed application request.

## 49 · B

Objective 4.3 · [[W06D5 - Content packs and dashboards]] · [Technical reading](https://knowledge.broadcom.com/external/article/463824/slowness-while-accessing-logs-dashboard.html)

- **A · Content pack** — Use this to install reusable product-specific parsing and visualizations.
- **B · Log dashboard widget** — Use this to display a time trend from a saved log search.
- **C · Dataset permissions** — Use this to control which underlying messages a viewer may inspect.
- **D · Saved query** — Use this to reuse an investigation’s criteria against fresh messages.

## 50 · D

Objective 2.5 · [[W04D1 - Supervisor and VKS]] · [Technical reading](https://blogs.vmware.com/cloud-foundation/2025/06/17/kubernetes-on-vmware-cloud-foundation-9-0-a-single-platform-for-all-workloads/)

- **A · Pod** — Use this to place cooperating containers together in one scheduled unit.
- **B · Container image** — Use this to package application code and dependencies into a versioned artifact.
- **C · Container runtime** — Use this to start a container from an image on the selected worker.
- **D · Registry** — Use this to store and distribute versioned images.

## 51 · D

Objective 4.1 · [[W04D4 - Supervisor readiness]] · [Technical reading](https://knowledge.broadcom.com/external/article/444814/supervisor-activation-fails-due-to-ip-ra.html)

- **A · API authorization** — Use this to decide whether an identified caller may create a resource.
- **B · API authentication** — Use this to establish the identity presented by a caller.
- **C · DNS resolution** — Use this to translate the API name to the expected frontend address.
- **D · Routing** — Use this to deliver packets between the client and a nonlocal endpoint subnet.

## 52 · C

Objective 4.3 · [[W06D1 - Analytics architecture]] · [Technical reading](https://knowledge.broadcom.com/external/article/420386)

- **A · Collection interval** — Use this to determine how often samples should arrive.
- **B · Credential validation** — Use this to check whether the integration can authenticate to its endpoint.
- **C · Collector group** — Use this to identify the set of eligible collection endpoints assigned to a source.
- **D · Last sample timestamp** — Use this to identify the age of the newest observation.

## 53 · C

Objective 4.3 · [[W06D1 - Analytics architecture]] · [Technical reading](https://knowledge.broadcom.com/external/article/420386)

- **A · Analytics data node** — Use this to expand processing and storage capacity of the analytics cluster.
- **B · Primary replica** — Use this to provide availability for the primary role in an HA configuration.
- **C · Adapter instance** — Use this to define how an integration connects to one managed source.
- **D · Cloud proxy** — Use this to collect data near remote endpoints across a site boundary.

## 54 · B

Objective 2.5 · [[W04D3 - Namespace access]] · [Technical reading](https://knowledge.broadcom.com/external/article/424898/how-to-configure-kubernetes-rbac-for-vks.html)

- **A · Resource quota** — Use this to bound the combined consumption of the tenant.
- **B · Image source** — Use this to offer an approved operating-system artifact to that tenant.
- **C · VM class** — Use this to define an approved CPU and memory shape.
- **D · Namespace role** — Use this to allow a group to edit objects only in its assigned tenant area.

## 55 · B

Objective 2.4 · [[W02D2 - VMkernel and switching]] · [Technical reading](https://knowledge.broadcom.com/external/article/410376/creating-a-new-vmkernel-adapter-on-a-sta.html)

- **A · vMotion** — Use this to transfer active guest execution between compatible hosts.
- **B · Management traffic** — Use this to keep the host reachable for administration.
- **C · FT logging** — Use this to carry synchronization traffic to a secondary VM.
- **D · vSAN traffic** — Use this to exchange distributed storage components between hosts.

## 56 · B

Objective 2.3 · [[W02D4 - iSCSI and multipathing]] · [Technical reading](https://knowledge.broadcom.com/external/article/311035/iscsi-connection-flapping-between-offlin.html)

- **A · Device identifier** — Use this to decide whether two discovered paths reach one logical disk.
- **B · Path selection policy** — Use this to determine how a multipathing plugin chooses among working routes.
- **C · Fabric topology** — Use this to find a switch whose failure would interrupt every path.
- **D · Path state** — Use this to identify a route currently unavailable for I/O.

## 57 · C

Objective 2.2 · [[W01D3 - Choose VM hardware]] · [Technical reading](https://knowledge.broadcom.com/external/article?legacyId=1031280)

- **A · Thin** — Use this to defer allocation of unwritten disk space.
- **B · Lazy-zeroed thick** — Use this to reserve full capacity now and initialize blocks on their first write.
- **C · Snapshot delta** — Use this to capture changed blocks after a restore point.
- **D · Eager-zeroed thick** — Use this to allocate and initialize the whole disk during creation.

## 58 · A

Objective 4.3 · [[W07D4 - Storage performance]] · [Technical reading](https://knowledge.broadcom.com/external/article/420266/resync-is-not-progressing-on-vsan-cluste.html)

- **A · IOPS** — Use this to count completed storage requests each second.
- **B · Queue depth** — Use this to track the number of outstanding requests.
- **C · Latency** — Use this to measure how long an individual disk operation takes.
- **D · Throughput** — Use this to measure transferred data volume per second.

## 59 · A, D

Objective 4.1 · [[W05D1 - VVF deployment]] · [Technical reading](https://knowledge.broadcom.com/external/article/414456/vcf-900-deployment-fails-with-vcf-instal.html)

- **A · NTP** — Use this to align clocks across hosts and appliances.
- **B · Forward DNS** — Use this to find the appliance address using its full name.
- **C · Reverse DNS** — Use this to confirm which name an address maps back to.
- **D · Default gateway** — Use this to reach a management service outside the local subnet.

## 60 · D

Objective 2.3 · [[W03D4 - Maintenance and resync]] · [Technical reading](https://knowledge.broadcom.com/external/article/420266/resync-is-not-progressing-on-vsan-cluste.html)

- **A · No data migration** — Use this to select the option that explicitly requests no component evacuation.
- **B · Data migration precheck** — Use this to estimate object impact and required capacity before maintenance.
- **C · Ensure accessibility** — Use this to keep objects reachable for a short outage while accepting temporary reduced protection.
- **D · Full data migration** — Use this to retire a server after moving its storage components away.
