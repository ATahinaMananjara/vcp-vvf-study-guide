# Retrieval deck

[[Study dashboard]] · Answer before opening the explanation. Return to each topic after one, three and seven study days. Carry final-week misses into the correction block.

## Card 1

Which concept lets you coordinate inventory and operations across six hosts? Distinguish it from ESXi.

> [!success]- Compare
> **vCenter** fits. Use ESXi to schedule two independent guest operating systems directly on a rack server. [[W01D1 - Host and appliance]]

## Card 2

Which concept lets you give a guest an Ethernet endpoint? Distinguish it from Virtual disk.

> [!success]- Compare
> **Virtual NIC** fits. Use Virtual disk to retain a guest filesystem across power cycles. [[W01D1 - Host and appliance]]

## Card 3

Which concept lets you check the membership of several clusters through one console? Distinguish it from VAMI.

> [!success]- Compare
> **vSphere Client** fits. Use VAMI to schedule an external file backup of the management appliance. [[W01D1 - Host and appliance]]

## Card 4

Which concept lets you maintain a synchronized secondary for a supported critical VM? Distinguish it from DRS.

> [!success]- Compare
> **Fault Tolerance** fits. Use DRS to move running guests to relieve a CPU imbalance. [[W01D2 - Placement and resource controls]]

## Card 5

Which concept lets you guarantee a minimum CPU entitlement before accepting a power-on? Distinguish it from Limit.

> [!success]- Compare
> **Reservation** fits. Use Limit to hold a VM below a contracted ceiling on an idle host. [[W01D2 - Placement and resource controls]]

## Card 6

Which concept lets you exclude one guest from automatic load-balancing moves? Distinguish it from VM anti-affinity.

> [!success]- Compare
> **VM automation override** fits. Use VM anti-affinity to separate two replicas across hosts. [[W01D2 - Placement and resource controls]]

## Card 7

Which concept lets you determine which virtual devices an older destination can present? Distinguish it from Hot add.

> [!success]- Compare
> **VM compatibility level** fits. Use Hot add to increase memory while a supported guest remains online. [[W01D3 - Choose VM hardware]]

## Card 8

Which concept lets you allocate and initialize the whole disk during creation? Distinguish it from Snapshot delta.

> [!success]- Compare
> **Eager-zeroed thick** fits. Use Snapshot delta to capture changed blocks after a restore point. [[W01D3 - Choose VM hardware]]

## Card 9

Which concept lets you retain the successful patch while retiring its restore point? Distinguish it from Consolidate disks.

> [!success]- Compare
> **Delete snapshot** fits. Use Consolidate disks to resolve a remaining delta-chain warning after snapshot removal. [[W01D4 - Guest operations and recovery]]

## Card 10

Which concept lets you obtain a separate runnable copy that does not rely on parent disks? Distinguish it from Template.

> [!success]- Compare
> **Full clone** fits. Use Template to maintain a reusable golden VM for new deployments. [[W01D5 - Templates and encryption]]

## Card 11

Which concept lets you recover key material after a management system loss? Distinguish it from Opportunistic encrypted vMotion.

> [!success]- Compare
> **Native Key Provider backup** fits. Use Opportunistic encrypted vMotion to prefer encryption but allow migration when unavailable. [[W01D5 - Templates and encryption]]

## Card 12

Which concept lets you allow an approved analyzer to observe other eligible traffic on the port group? Distinguish it from VLAN assignment.

> [!success]- Compare
> **Promiscuous mode** fits. Use VLAN assignment to separate two broadcast domains using tags. [[W02D1 - Packet path and security]]

## Card 13

Which concept lets you supply the host’s own IP endpoint for a network service? Distinguish it from Default gateway.

> [!success]- Compare
> **VMkernel adapter** fits. Use Default gateway to route a guest packet beyond its IP subnet. [[W02D1 - Packet path and security]]

## Card 14

Which concept lets you negotiate a physical bundle with a supported distributed switch? Distinguish it from Standard switch.

> [!success]- Compare
> **LACP** fits. Use Standard switch to maintain switch configuration independently per host. [[W02D2 - VMkernel and switching]]

## Card 15

Which concept lets you exchange distributed storage components between hosts? Distinguish it from Management traffic.

> [!success]- Compare
> **vSAN traffic** fits. Use Management traffic to keep the host reachable for administration. [[W02D2 - VMkernel and switching]]

## Card 16

Which concept lets you pool local devices across ESXi hosts into shared storage? Distinguish it from NFS.

> [!success]- Compare
> **vSAN** fits. Use NFS to mount a remote directory supplied by a NAS. [[W02D3 - VMFS and datastore growth]]

## Card 17

Which concept lets you consume adjacent unallocated sectors already visible inside the VM? Distinguish it from Device rescan.

> [!success]- Compare
> **Guest partition growth** fits. Use Device rescan to discover a LUN size change previously invisible to ESXi. [[W02D3 - VMFS and datastore growth]]

## Card 18

Which concept lets you restrict which logical units an initiator can see at the array? Distinguish it from Target portal.

> [!success]- Compare
> **LUN masking** fits. Use Target portal to supply the array address and port for a storage session. [[W02D4 - iSCSI and multipathing]]

## Card 19

Which concept lets you decide whether two discovered paths reach one logical disk? Distinguish it from Path selection policy.

> [!success]- Compare
> **Device identifier** fits. Use Path selection policy to determine how a multipathing plugin chooses among working routes. [[W02D4 - iSCSI and multipathing]]

## Card 20

Which concept lets you check whether an existing object still satisfies assigned requirements? Distinguish it from Compatibility.

> [!success]- Compare
> **Compliance** fits. Use Compatibility to screen datastores against requirements before placement. [[W02D5 - Policy decisions]]

## Card 21

Which concept lets you supply an independent voting component for a two-data-node design? Distinguish it from ESA storage pool.

> [!success]- Compare
> **Witness appliance** fits. Use ESA storage pool to organize supported single-tier devices on one host without OSA disk groups. [[W03D1 - Build a vSAN cluster]]

## Card 22

Which concept lets you bring stale components back up to date after reconnection? Distinguish it from Witness component.

> [!success]- Compare
> **Resynchronization** fits. Use Witness component to contribute a vote without storing another complete data copy. [[W03D2 - Quorum and rack failures]]

## Card 23

Which concept lets you use single-parity protection with suitable placement? Distinguish it from RAID 6.

> [!success]- Compare
> **RAID 5** fits. Use RAID 6 to retain two-failure protection using double parity. [[W03D3 - Mirrors and parity]]

## Card 24

Which concept lets you estimate object impact and required capacity before maintenance? Distinguish it from Full data migration.

> [!success]- Compare
> **Data migration precheck** fits. Use Full data migration to retire a server after moving its storage components away. [[W03D4 - Maintenance and resync]]

## Card 25

Which concept lets you allocate additional backing space only as writes occur? Distinguish it from Operational reserve.

> [!success]- Compare
> **Thin provisioning** fits. Use Operational reserve to retain space for transient storage work. [[W03D5 - Efficiency and capacity]]

## Card 26

Which concept lets you model the effect of onboarding a new department before it arrives? Distinguish it from Reclamation.

> [!success]- Compare
> **Scenario planning** fits. Use Reclamation to recover capacity from abandoned resources. [[W03D5 - Efficiency and capacity]]

## Card 27

Which concept lets you place cooperating containers together in one scheduled unit? Distinguish it from Registry.

> [!success]- Compare
> **Pod** fits. Use Registry to store and distribute versioned images. [[W04D1 - Supervisor and VKS]]

## Card 28

Which concept lets you assign pending pods to eligible nodes? Distinguish it from ReplicaSet.

> [!success]- Compare
> **Scheduler** fits. Use ReplicaSet to maintain a count of matching pods for a Deployment. [[W04D1 - Supervisor and VKS]]

## Card 29

Which concept lets you give clients one stable frontend address? Distinguish it from Zone.

> [!success]- Compare
> **Virtual IP** fits. Use Zone to represent a deployment failure boundary for placement. [[W04D2 - Supervisor network design]]

## Card 30

Which concept lets you bound the combined consumption of the tenant? Distinguish it from Image source.

> [!success]- Compare
> **Resource quota** fits. Use Image source to offer an approved operating-system artifact to that tenant. [[W04D3 - Namespace access]]

## Card 31

Which concept lets you represent the cluster storage resource bound to the request? Distinguish it from vSphere storage policy.

> [!success]- Compare
> **PersistentVolume** fits. Use vSphere storage policy to express infrastructure requirements for the backing disk. [[W04D3 - Namespace access]]

## Card 32

Which concept lets you translate the API name to the expected frontend address? Distinguish it from Routing.

> [!success]- Compare
> **DNS resolution** fits. Use Routing to deliver packets between the client and a nonlocal endpoint subnet. [[W04D4 - Supervisor readiness]]

## Card 33

Which concept lets you provision a single declarative virtual appliance through Supervisor? Distinguish it from Workload Deployment.

> [!success]- Compare
> **VM Service** fits. Use Workload Deployment to run three replicas of a containerized API inside an existing cluster. [[W04D5 - VKS and VM Service]]

## Card 34

Which concept lets you verify an intended Kubernetes version is supported before starting? Distinguish it from Pod disruption budget.

> [!success]- Compare
> **Release compatibility check** fits. Use Pod disruption budget to constrain how many replicas may become unavailable during voluntary eviction. [[W04D5 - VKS and VM Service]]

## Card 35

Which concept lets you search raw infrastructure events across hosts? Distinguish it from VCF Installer.

> [!success]- Compare
> **VCF Operations for Logs** fits. Use VCF Installer to validate infrastructure inputs for a new VVF 9 environment. [[W05D1 - VVF deployment]]

## Card 36

Which concept lets you reach a management service outside the local subnet? Distinguish it from NTP.

> [!success]- Compare
> **Default gateway** fits. Use NTP to align clocks across hosts and appliances. [[W05D1 - VVF deployment]]

## Card 37

Which concept lets you bundle the permitted inventory operations into a reusable definition? Distinguish it from Identity source.

> [!success]- Compare
> **Role** fits. Use Identity source to make a supported corporate directory available for authentication. [[W05D2 - Identity and authorization]]

## Card 38

Which concept lets you extend an existing assignment down an inventory branch? Distinguish it from Group membership review.

> [!success]- Compare
> **Propagation** fits. Use Group membership review to explain rights inherited from a second directory group. [[W05D2 - Identity and authorization]]

## Card 39

Which concept lets you access the organization’s subscription entitlement for the license workflow? Distinguish it from VAMI backup.

> [!success]- Compare
> **Business Services Console** fits. Use VAMI backup to schedule an independent copy of appliance configuration and data. [[W05D3 - Licensing and appliance protection]]

## Card 40

Which concept lets you identify the trusted root where certificate validation terminates? Distinguish it from Subject alternative name.

> [!success]- Compare
> **Trust anchor** fits. Use Subject alternative name to check whether the certificate covers the configured endpoint name. [[W05D4 - Certificate trust]]

## Card 41

Which concept lets you allow a client to validate an approved new issuer? Distinguish it from Subordinate VMCA.

> [!success]- Compare
> **Trust store update** fits. Use Subordinate VMCA to retain automated issuance under a parent enterprise authority. [[W05D4 - Certificate trust]]

## Card 42

Which concept lets you integrate supported firmware updates with lifecycle operations? Distinguish it from Desired image.

> [!success]- Compare
> **Hardware support manager** fits. Use Desired image to specify the host base build and supported software components. [[W05D5 - Host configuration and lifecycle]]

## Card 43

Which concept lets you check that an intended product combination is supported? Distinguish it from Compliance scan.

> [!success]- Compare
> **Interoperability review** fits. Use Compliance scan to identify installed packages that differ from the chosen target. [[W05D5 - Host configuration and lifecycle]]

## Card 44

Which concept lets you provide availability for the primary role in an HA configuration? Distinguish it from Adapter instance.

> [!success]- Compare
> **Primary replica** fits. Use Adapter instance to define how an integration connects to one managed source. [[W06D1 - Analytics architecture]]

## Card 45

Which concept lets you identify the age of the newest observation? Distinguish it from Collector group.

> [!success]- Compare
> **Last sample timestamp** fits. Use Collector group to identify the set of eligible collection endpoints assigned to a source. [[W06D1 - Analytics architecture]]

## Card 46

Which concept lets you determine how long older indexed messages remain available? Distinguish it from Field extraction.

> [!success]- Compare
> **Event retention** fits. Use Field extraction to turn a value embedded in message text into a searchable attribute. [[W06D2 - Centralized logs]]

## Card 47

Which concept lets you record an object’s configured processor count? Distinguish it from Object identifier.

> [!success]- Compare
> **Property** fits. Use Object identifier to correlate a renamed VM with earlier observations. [[W06D3 - Correlate metrics and logs]]

## Card 48

Which concept lets you restrict an investigation to one origin? Distinguish it from Time filter.

> [!success]- Compare
> **Source filter** fits. Use Time filter to exclude events outside an incident interval. [[W06D4 - Explore Logs]]

## Card 49

Which concept lets you install reusable product-specific parsing and visualizations? Distinguish it from Log dashboard widget.

> [!success]- Compare
> **Content pack** fits. Use Log dashboard widget to display a time trend from a saved log search. [[W06D5 - Content packs and dashboards]]

## Card 50

Which concept lets you combine several views in a printable output? Distinguish it from View.

> [!success]- Compare
> **Report template** fits. Use View to define object columns and transformations for a reusable list. [[W07D1 - Reports and dashboards]]

## Card 51

Which concept lets you route matching alerts to an outbound destination? Distinguish it from Recommendation.

> [!success]- Compare
> **Notification rule** fits. Use Recommendation to suggest an operator response to a detected issue. [[W07D2 - Policies and thresholds]]

## Card 52

Which concept lets you apply a monitoring configuration to one business group? Distinguish it from Persistence setting.

> [!success]- Compare
> **Policy assignment** fits. Use Persistence setting to ignore an isolated sample by waiting for repeated violations. [[W07D2 - Policies and thresholds]]

## Card 53

Which concept lets you price the measured resource units actually used? Distinguish it from Allocation rate.

> [!success]- Compare
> **Consumption rate** fits. Use Allocation rate to price contracted CPU capacity independent of actual use. [[W07D3 - Cost allocation]]

## Card 54

Which concept lets you track the number of outstanding requests? Distinguish it from IOPS.

> [!success]- Compare
> **Queue depth** fits. Use IOPS to count completed storage requests each second. [[W07D4 - Storage performance]]

## Card 55

Which concept lets you test whether a slowdown affects other guests sharing the datastore? Distinguish it from Resync backlog.

> [!success]- Compare
> **Control VM comparison** fits. Use Resync backlog to estimate the volume still to be rebuilt. [[W07D4 - Storage performance]]

## Card 56

Which concept lets you collect new control evidence after the host configuration changes? Distinguish it from Application metric.

> [!success]- Compare
> **Compliance reassessment** fits. Use Application metric to observe customer transaction response time. [[W07D5 - Guest visibility and compliance]]

## Card 57

Which concept lets you offer compatible CPU features across supported generations of one vendor? Distinguish it from Compute vMotion.

> [!success]- Compare
> **EVC** fits. Use Compute vMotion to move a running guest to a compatible host while retaining shared storage. [[W08D1 - Automation and migration]]

## Card 58

Which concept lets you choose a branch based on validation outcome? Distinguish it from Postcondition.

> [!success]- Compare
> **Decision element** fits. Use Postcondition to verify that the expected machine and tags exist after execution. [[W08D1 - Automation and migration]]

## Card 59

Which concept lets you compare visible VM images across two tenants? Distinguish it from Admission event.

> [!success]- Compare
> **Namespace inventory** fits. Use Admission event to identify the precise quota that rejected a request. [[W08D2 - Tenant and monitoring capstone]]

## Card 60

Which concept lets you confirm an application emitted an event before collection? Distinguish it from VM class binding.

> [!success]- Compare
> **Source-side log** fits. Use VM class binding to establish that a requested worker shape is available to the tenant. [[W08D2 - Tenant and monitoring capstone]]
