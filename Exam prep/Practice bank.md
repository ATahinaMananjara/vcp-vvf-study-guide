# Practice bank

[[Practice test coverage|Question index]] · [[Study dashboard]]

These original scenarios are study exercises. Give a decision and a reason before expanding the explanation.

## Q1

A single physical host runs a DNS server and a wiki in separate VMs. Which restart takes both offline, restarting the wiki guest or restarting ESXi?

> [!question]- Reveal the reasoning
> Restarting ESXi interrupts both because both depend on that physical host. A guest restart stays inside one VM.

[[W01D1 - Host and appliance|Return to lesson]]

## Q2

The inventory website is down but an application VM still responds. Which management endpoint could show whether that VM is powered on?

> [!question]- Reveal the reasoning
> Use the ESXi Host Client on its host if direct access is permitted. The host owns the running VM even when vCenter is unreachable.

[[W01D1 - Host and appliance|Return to lesson]]

## Q3

An engineer boots Windows and launches Workstation to try Linux. Which layer makes this a hosted design?

> [!question]- Reveal the reasoning
> Windows lies between the virtualization application and hardware. A bare-metal hypervisor boots on the server itself.

[[W01D1 - Host and appliance|Return to lesson]]

## Q4

Two busy sibling VMs compete for 9 GHz under a shared cap. Their shares are 2 to 1, with no other constraints. Estimate each allocation.

> [!question]- Reveal the reasoning
> About 6 and 3 GHz. Shares weight competing demand and do not guarantee those amounts in every situation.

[[W01D2 - Placement and resource controls|Return to lesson]]

## Q5

A cluster balances load perfectly yet cannot restart all guests after a failure. Which pre-failure check was missing?

> [!question]- Reveal the reasoning
> HA admission capacity. Balancing current demand with DRS does not reserve room for a lost host.

[[W01D2 - Placement and resource controls|Return to lesson]]

## Q6

Two DNS replicas should avoid sharing one host. Would you change CPU shares or placement rules?

> [!question]- Reveal the reasoning
> Use a VM–VM anti-affinity rule. Check that eligible hosts remain available during maintenance.

[[W01D2 - Placement and resource controls|Return to lesson]]

## Q7

A guest installer cannot see a virtual disk attached through PVSCSI. What would you check before increasing disk capacity?

> [!question]- Reveal the reasoning
> Check the guest installer’s controller driver. Extra capacity cannot make an unsupported controller visible.

[[W01D3 - Choose VM hardware|Return to lesson]]

## Q8

A destination host rejects a new VM before boot even though memory is available. What version relationship matters?

> [!question]- Reveal the reasoning
> Compare the VM compatibility level with the destination ESXi release. The host must support the virtual devices it is asked to present.

[[W01D3 - Choose VM hardware|Return to lesson]]

## Q9

A team allocates five 80 GB thin disks on a 300 GB datastore. What risk remains after successful creation?

> [!question]- Reveal the reasoning
> The combined potential growth reaches 400 GB before overhead. Monitor real consumption and plan capacity before all guests grow.

[[W01D3 - Choose VM hardware|Return to lesson]]

## Q10

A patch passed validation. How do you remove its temporary restore point while keeping the updated files?

> [!question]- Reveal the reasoning
> Delete the snapshot and monitor consolidation. Reverting would return to the earlier state.

[[W01D4 - Guest operations and recovery|Return to lesson]]

## Q11

A guest ignores a graceful shutdown request while its web application runs. Which communication channel needs inspection?

> [!question]- Reveal the reasoning
> Check VMware Tools and guest responsiveness. A forced power cut can interrupt writes.

[[W01D4 - Guest operations and recovery|Return to lesson]]

## Q12

A datastore warning appears but nobody receives mail. Which two parts of a vCenter alarm should you distinguish?

> [!question]- Reveal the reasoning
> The trigger determines when the alarm changes state. Its configured action and mail delivery determine whether people receive a message.

[[W01D4 - Guest operations and recovery|Return to lesson]]

## Q13

An offline branch needs to deploy a template tomorrow. What should be synchronized before the link goes down?

> [!question]- Reveal the reasoning
> Download the template files as well as the catalog entry. Metadata alone cannot supply the virtual disks.

[[W01D5 - Templates and encryption|Return to lesson]]

## Q14

A migration must fail if the destination cannot encrypt the live transfer. Which setting enforces that constraint?

> [!question]- Reveal the reasoning
> Required encrypted vMotion. Opportunistic mode permits an unencrypted fallback.

[[W01D5 - Templates and encryption|Return to lesson]]

## Q15

The backup contains encrypted VM files. Which separate dependency should a recovery exercise prove available?

> [!question]- Reveal the reasoning
> Recover the appropriate key provider and verify access to the keys. A copy of ciphertext alone cannot unlock the VM.

[[W01D5 - Templates and encryption|Return to lesson]]

## Q16

Guests on one host can communicate on VLAN 25. Guests on the next host cannot reach them. Which part did the first test skip?

> [!question]- Reveal the reasoning
> The physical uplinks and upstream VLAN path. Compare tagging and allowed VLANs on both sides.

[[W02D1 - Packet path and security|Return to lesson]]

## Q17

A guest transmits frames with an unexpected source MAC address. Which outbound policy is relevant?

> [!question]- Reveal the reasoning
> Forged Transmits checks outgoing source addresses. MAC Address Changes affects inbound delivery after a guest changes its effective address.

[[W02D1 - Packet path and security|Return to lesson]]

## Q18

A VM is moved to a port group with the same name on another host but gets a different subnet. What should you compare?

> [!question]- Reveal the reasoning
> Check VLAN IDs and the upstream paths behind both port groups. A matching display name does not establish equivalent connectivity.

[[W02D1 - Packet path and security|Return to lesson]]

## Q19

A host has vmk2 and vmnic2. Which one can you assign an IP address for migration traffic?

> [!question]- Reveal the reasoning
> The VMkernel adapter vmk2 owns the IP configuration. The physical uplink vmnic2 carries frames.

[[W02D2 - VMkernel and switching|Return to lesson]]

## Q20

A team wants to change a shared port group once across twelve hosts. Which switch design fits?

> [!question]- Reveal the reasoning
> A vSphere Distributed Switch centralizes management while hosts continue forwarding traffic locally.

[[W02D2 - VMkernel and switching|Return to lesson]]

## Q21

A network engineer enables LACP at only one end of a proposed aggregate. What is missing?

> [!question]- Reveal the reasoning
> Matching aggregation settings on the distributed switch and physical peer. Ordinary NIC teaming does not automatically negotiate LACP.

[[W02D2 - VMkernel and switching|Return to lesson]]

## Q22

The array shows 2 TB after expansion but VMFS still shows 1 TB. What should be checked in order?

> [!question]- Reveal the reasoning
> Rescan the hosts and confirm device size before growing the VMFS datastore into the available space.

[[W02D3 - VMFS and datastore growth|Return to lesson]]

## Q23

A NAS administrator gives you an export path and server address. Should you create VMFS on a new LUN?

> [!question]- Reveal the reasoning
> Mount the NFS export. The NAS already provides a filesystem through the network.

[[W02D3 - VMFS and datastore growth|Return to lesson]]

## Q24

The guest reports 5 GB free while its datastore has 200 GB free. Can the application immediately use all 200 GB?

> [!question]- Reveal the reasoning
> No. Check the virtual disk, partition and guest filesystem sizes. Free space belongs to different layers.

[[W02D3 - VMFS and datastore growth|Return to lesson]]

## Q25

One iSCSI target exposes a disk over two network routes. How can you tell whether you have one disk or two?

> [!question]- Reveal the reasoning
> Compare the persistent device identifier behind the paths. Multiple routes to the same identifier do not multiply capacity.

[[W02D4 - iSCSI and multipathing|Return to lesson]]

## Q26

Both storage paths cross one switch. What failure can defeat the design?

> [!question]- Reveal the reasoning
> Loss of that switch can interrupt both paths. Trace each route through separate physical failure boundaries.

[[W02D4 - iSCSI and multipathing|Return to lesson]]

## Q27

An administrator expects Round Robin to send requests down a failed route. Why is that expectation wrong?

> [!question]- Reveal the reasoning
> The policy selects among eligible paths. A failed path must recover before it can carry I/O again.

[[W02D4 - iSCSI and multipathing|Return to lesson]]

## Q28

A datastore has free space but lacks the encryption capability requested by a disk. What should drive placement?

> [!question]- Reveal the reasoning
> Use a compatible datastore with capacity or resolve the capability gap. Free bytes alone do not satisfy the policy.

[[W02D5 - Policy decisions|Return to lesson]]

## Q29

A VM remains online after losing a redundant component. What does this tell you about compliance?

> [!question]- Reveal the reasoning
> Accessibility is demonstrated. Check the policy separately to determine whether the required protection remains.

[[W02D5 - Policy decisions|Return to lesson]]

## Q30

A claim stays pending after the last compatible datastore fills. Would granting the requester more privileges fix capacity?

> [!question]- Reveal the reasoning
> No. Confirm the claim events and supply capacity that meets the requested storage class.

[[W02D5 - Policy decisions|Return to lesson]]

## Q31

An all-flash server has an unsupported controller. Is flash alone enough to choose ESA?

> [!question]- Reveal the reasoning
> No. Check the complete supported configuration, including controller, devices and software release.

[[W03D1 - Build a vSAN cluster|Return to lesson]]

## Q32

A design diagram shows a cache device paired with several capacity devices per disk group. Which architecture does it describe?

> [!question]- Reveal the reasoning
> Original Storage Architecture. ESA uses a per-host storage pool instead.

[[W03D1 - Build a vSAN cluster|Return to lesson]]

## Q33

A newly added host can reach vCenter but cannot join vSAN traffic. Which network path needs its own check?

> [!question]- Reveal the reasoning
> Inspect the vSAN-enabled VMkernel adapter, VLAN and end-to-end connectivity to peers.

[[W03D1 - Build a vSAN cluster|Return to lesson]]

## Q34

A three-vote mirror has two connected data votes and loses the witness. Can it still form a majority?

> [!question]- Reveal the reasoning
> Yes. Two of three votes remain connected. Another failure could remove that majority.

[[W03D2 - Quorum and rack failures|Return to lesson]]

## Q35

A power outage affects three hosts in one rack. Why might treating each as independent be misleading?

> [!question]- Reveal the reasoning
> They share a power failure boundary. Grouping them into a rack fault domain helps separate redundant components.

[[W03D2 - Quorum and rack failures|Return to lesson]]

## Q36

A lone replica has current data but only one of three votes. Why deny writes?

> [!question]- Reveal the reasoning
> Without a majority it cannot safely establish ownership. Allowing both sides to write could produce conflicting histories.

[[W03D2 - Quorum and rack failures|Return to lesson]]

## Q37

A simple two-copy mirror holds 240 GB of unique data. Estimate raw space before overhead.

> [!question]- Reveal the reasoning
> About 480 GB because both full copies occupy storage.

[[W03D3 - Mirrors and parity|Return to lesson]]

## Q38

Eight hosts occupy four rack fault domains. Can a policy requiring six independent domains be placed as specified?

> [!question]- Reveal the reasoning
> No. Four independent domains remain four regardless of the total number of hosts.

[[W03D3 - Mirrors and parity|Return to lesson]]

## Q39

A team chooses parity to save space. What additional work may appear after a component fails?

> [!question]- Reveal the reasoning
> Reconstruction can require reading surviving pieces and calculating missing data. Evaluate rebuild time and available resources.

[[W03D3 - Mirrors and parity|Return to lesson]]

## Q40

A host will be permanently removed. Why plan full data migration before disconnecting it?

> [!question]- Reveal the reasoning
> Its components must be placed elsewhere. Confirm there is enough free space and protection before removal.

[[W03D4 - Maintenance and resync|Return to lesson]]

## Q41

A host returns and guests respond. What evidence would you want before taking another host down?

> [!question]- Reveal the reasoning
> Check outstanding resync work, object health and policy compliance. Guest availability alone cannot prove restored redundancy.

[[W03D4 - Maintenance and resync|Return to lesson]]

## Q42

A maintenance estimate includes VM migration time only. Which second movement could dominate the window?

> [!question]- Reveal the reasoning
> vSAN component evacuation. Compute placement and distributed storage placement are independent.

[[W03D4 - Maintenance and resync|Return to lesson]]

## Q43

A cluster has 72 GB headroom and consumes 6 GB weekly. What happens if growth doubles?

> [!question]- Reveal the reasoning
> The linear estimate falls from twelve weeks to six. Recheck demand and reserves before relying on it.

[[W03D5 - Efficiency and capacity|Return to lesson]]

## Q44

A backup team encrypts archives before storage. Why budget for modest compression savings?

> [!question]- Reveal the reasoning
> Encrypted bytes generally contain little exploitable repetition. Measure the real data instead of promising a ratio.

[[W03D5 - Efficiency and capacity|Return to lesson]]

## Q45

A dashboard projects memory exhaustion while CPU stays low. Where should rightsizing start?

> [!question]- Reveal the reasoning
> Check memory demand, reservations and reclaimable allocations. CPU headroom cannot fulfill memory requests.

[[W03D5 - Efficiency and capacity|Return to lesson]]

## Q46

A developer wants three replicas of a web application in an existing VKS cluster. Which API should receive the Deployment?

> [!question]- Reveal the reasoning
> Use the workload cluster’s Kubernetes API in an authorized namespace. Creating another cluster would solve a different problem.

[[W04D1 - Supervisor and VKS|Return to lesson]]

## Q47

A pod disappears while its Deployment still requests three replicas. What drives recovery?

> [!question]- Reveal the reasoning
> Kubernetes controllers reconcile the observed state with the desired count and arrange a replacement.

[[W04D1 - Supervisor and VKS|Return to lesson]]

## Q48

A team needs another managed Kubernetes cluster. Which service handles its lifecycle?

> [!question]- Reveal the reasoning
> VKS on Supervisor provisions and manages the workload cluster.

[[W04D1 - Supervisor and VKS|Return to lesson]]

## Q49

An API virtual IP accepts connections but all backends show unhealthy. What should you inspect?

> [!question]- Reveal the reasoning
> Check the load balancer health probe, its port and reachability to the control-plane backends.

[[W04D2 - Supervisor network design|Return to lesson]]

## Q50

All nodes have addresses but new frontend services cannot get one. Which resource may be exhausted?

> [!question]- Reveal the reasoning
> Check the pool used for load balancer frontend addresses. Node addresses may come from a separate range.

[[W04D2 - Supervisor network design|Return to lesson]]

## Q51

A client reaches an endpoint by address but its hostname points to an old site. What would you validate first?

> [!question]- Reveal the reasoning
> Check DNS results from that client network and compare them with the intended virtual IP.

[[W04D2 - Supervisor network design|Return to lesson]]

## Q52

A namespace has 12 GB left and a team requests two 8 GB workers. What constraint blocks the full request?

> [!question]- Reveal the reasoning
> The combined 16 GB exceeds remaining quota by 4 GB even though either worker fits individually.

[[W04D3 - Namespace access|Return to lesson]]

## Q53

A user sees one approved image but not the newly published version. What association should you check?

> [!question]- Reveal the reasoning
> Verify the content source is available to that namespace and that the new item has synchronized.

[[W04D3 - Namespace access|Return to lesson]]

## Q54

A tenant can run a VM but cannot create a persistent volume. What namespace setting is specific to the latter?

> [!question]- Reveal the reasoning
> Check the allowed storage policy and corresponding storage class, then check capacity and claim events.

[[W04D3 - Namespace access|Return to lesson]]

## Q55

A Supervisor control plane responds to queries. What else would prove a tenant can consume resources?

> [!question]- Reveal the reasoning
> Use an authorized tenant account to submit a small permitted request and verify that it becomes ready.

[[W04D4 - Supervisor readiness|Return to lesson]]

## Q56

A new deployment cannot allocate the control-plane address. Is changing a VM class the right first step?

> [!question]- Reveal the reasoning
> No. Inspect the network provider and available address pool before dealing with workload sizing.

[[W04D4 - Supervisor readiness|Return to lesson]]

## Q57

The API authenticates a user but denies listing an assigned namespace. Which layer should you investigate?

> [!question]- Reveal the reasoning
> Check authorization for that identity on the target namespace and confirm the selected API context.

[[W04D4 - Supervisor readiness|Return to lesson]]

## Q58

A supported database is delivered as a single appliance VM. Which Supervisor service can deploy it declaratively?

> [!question]- Reveal the reasoning
> VM Service can use an approved image and class without requiring a separate Kubernetes workload cluster.

[[W04D5 - VKS and VM Service|Return to lesson]]

## Q59

Why can a rolling worker replacement require more quota than the steady-state cluster?

> [!question]- Reveal the reasoning
> A replacement may become ready before the old node is drained and removed, temporarily consuming both allocations.

[[W04D5 - VKS and VM Service|Return to lesson]]

## Q60

A service appears in the catalog but its resources are unavailable on one Supervisor. What status matters?

> [!question]- Reveal the reasoning
> Check installation, version compatibility and readiness on that specific Supervisor.

[[W04D5 - VKS and VM Service|Return to lesson]]

## Q61

A deployment validates names from an engineer’s laptop but fails inside the management network. Where should lookup be repeated?

> [!question]- Reveal the reasoning
> Query the resolvers used by the deploying appliances. The laptop may use different DNS records.

[[W05D1 - VVF deployment|Return to lesson]]

## Q62

A team needs historical capacity trends and individual event messages. Which two services supply them?

> [!question]- Reveal the reasoning
> VCF Operations provides analytics and trends. VCF Operations for Logs provides searchable events.

[[W05D1 - VVF deployment|Return to lesson]]

## Q63

Why verify time synchronization before joining management services?

> [!question]- Reveal the reasoning
> Clock discrepancies can invalidate time-sensitive authentication and make cross-system timelines unreliable.

[[W05D1 - VVF deployment|Return to lesson]]

## Q64

The help desk may restart training VMs only. Where should its power role be bound?

> [!question]- Reveal the reasoning
> Assign the group to the training folder with appropriate propagation and check effective permissions outside the folder.

[[W05D2 - Identity and authorization|Return to lesson]]

## Q65

A user authenticates successfully but cannot edit a VM. Which authorization elements should be traced?

> [!question]- Reveal the reasoning
> Check group membership, role privileges, assigned inventory object and inheritance down to the VM.

[[W05D2 - Identity and authorization|Return to lesson]]

## Q66

A new directory user cannot authenticate anywhere. Why might adding a VM permission be ineffective?

> [!question]- Reveal the reasoning
> The identity source and authentication path must recognize the user before the VM authorization decision can occur.

[[W05D2 - Identity and authorization|Return to lesson]]

## Q67

A vCenter appliance must be rebuilt after storage loss. What should exist outside the failed environment?

> [!question]- Reveal the reasoning
> An accessible file-based backup, restore tooling and credentials, plus a surviving deployment target.

[[W05D3 - Licensing and appliance protection|Return to lesson]]

## Q68

Where would you look for the last successful appliance backup without using inventory management?

> [!question]- Reveal the reasoning
> Open the appliance management interface on port 5480 and inspect backup history.

[[W05D3 - Licensing and appliance protection|Return to lesson]]

## Q69

A team moves from vSphere 8 to VVF 9. What replaces relying on an old product key?

> [!question]- Reveal the reasoning
> Use the VCF Operations and Business Services Console licensing workflow for the subscription entitlement.

[[W05D3 - Licensing and appliance protection|Return to lesson]]

## Q70

A collector fails immediately after certificate renewal while browser access works. Why can both observations be true?

> [!question]- Reveal the reasoning
> The collector may pin the old certificate or use a different trust store. Verify the new chain before updating trust.

[[W05D4 - Certificate trust|Return to lesson]]

## Q71

A valid certificate covers the server name but users connect by an unlisted address. Which check can fail?

> [!question]- Reveal the reasoning
> Endpoint identity matching can fail when the requested address is absent from the certificate’s subject alternative names.

[[W05D4 - Certificate trust|Return to lesson]]

## Q72

What changes if an enterprise CA signs the VMCA issuing certificate instead of just one machine certificate?

> [!question]- Reveal the reasoning
> The issuing authority can chain its issued certificates to the enterprise root. Replacing one endpoint certificate changes only that endpoint.

[[W05D4 - Certificate trust|Return to lesson]]

## Q73

All hosts match the target ESXi build but one uses a wrong time source. Which kind of drift is this?

> [!question]- Reveal the reasoning
> Configuration drift. Compare the host settings against the intended configuration.

[[W05D5 - Host configuration and lifecycle|Return to lesson]]

## Q74

A driver was added manually after image remediation. What should a fresh image compliance scan investigate?

> [!question]- Reveal the reasoning
> Whether the installed component set differs from the desired image even if the base ESXi version matches.

[[W05D5 - Host configuration and lifecycle|Return to lesson]]

## Q75

How can a common host profile avoid assigning every host the same management address?

> [!question]- Reveal the reasoning
> Supply per-host customization values such as a unique address while retaining the common profile.

[[W05D5 - Host configuration and lifecycle|Return to lesson]]

## Q76

All VMs in one branch stop updating together while headquarters remains current. Which shared component is a useful starting point?

> [!question]- Reveal the reasoning
> Check the branch collector or cloud proxy and its connection to the source and analytics service.

[[W06D1 - Analytics architecture|Return to lesson]]

## Q77

A team deploys another collector to survive loss of the primary analytics node. What role is still missing?

> [!question]- Reveal the reasoning
> The analytics cluster needs an appropriate availability design such as a primary replica. Collectors handle acquisition.

[[W06D1 - Analytics architecture|Return to lesson]]

## Q78

A graph appears constant for two hours. How can you distinguish stability from stale collection?

> [!question]- Reveal the reasoning
> Check the last sample timestamp and expected interval before interpreting the plotted value.

[[W06D1 - Analytics architecture|Return to lesson]]

## Q79

VM events arrive from vCenter but direct host messages are absent. Which configuration is independent?

> [!question]- Reveal the reasoning
> Each ESXi host’s syslog forwarding destination and path must be checked separately.

[[W06D2 - Centralized logs|Return to lesson]]

## Q80

An investigation needs messages older than the configured retention period. Where else might they exist?

> [!question]- Reveal the reasoning
> Check any independently retained archive or secondary destination. A wider search window cannot restore purged events.

[[W06D2 - Centralized logs|Return to lesson]]

## Q81

An error was recorded at 12:01 UTC and a load spike at 12:03 UTC. Which event came first and what remains unknown?

> [!question]- Reveal the reasoning
> The error came first if clocks agree. Ordering by itself cannot establish causation.

[[W06D3 - Correlate metrics and logs|Return to lesson]]

## Q82

An analyst wants to distinguish configured CPU count from current CPU use. Which data types apply?

> [!question]- Reveal the reasoning
> The configured count is an inventory property. Utilization is a sampled metric.

[[W06D3 - Correlate metrics and logs|Return to lesson]]

## Q83

Fifty failed logins appear for one account. Which grouping would show whether the attempts came from many machines?

> [!question]- Reveal the reasoning
> Group by the client source address or originating host, taking care to distinguish a forwarder from the actual client.

[[W06D4 - Explore Logs|Return to lesson]]

## Q84

A known message disappears after adding a field filter. What should you compare?

> [!question]- Reveal the reasoning
> Compare the raw event with the parsed field name and value, then reapply one condition at a time.

[[W06D4 - Explore Logs|Return to lesson]]

## Q85

Raw messages arrive from a new product but its prebuilt charts are empty. Which interpretation layer matters?

> [!question]- Reveal the reasoning
> Check content pack compatibility and extracted fields used by the saved queries.

[[W06D5 - Content packs and dashboards|Return to lesson]]

## Q86

Two users open the same log dashboard and see different counts. Which settings could explain the difference?

> [!question]- Reveal the reasoning
> Compare data permissions, source scope, time range and any active filters.

[[W06D5 - Content packs and dashboards|Return to lesson]]

## Q87

A manager needs the same utilization summary each Friday. What would you configure?

> [!question]- Reveal the reasoning
> Define a scoped view, place it in a report template and schedule delivery.

[[W07D1 - Reports and dashboards|Return to lesson]]

## Q88

A dashboard chart ignores a newly selected cluster. What connects the selector to the chart?

> [!question]- Reveal the reasoning
> Check the widget interaction and whether the receiving widget has a fixed object overriding the selection.

[[W07D1 - Reports and dashboards|Return to lesson]]

## Q89

A routine two-minute spike triggers needless alerts. How can you target sustained pressure?

> [!question]- Reveal the reasoning
> Require a longer symptom duration or evaluate a suitable dynamic threshold against observed behavior.

[[W07D2 - Policies and thresholds|Return to lesson]]

## Q90

The console shows an active alert but no ticket arrives. Which step comes after detection?

> [!question]- Reveal the reasoning
> Verify the notification filter and outbound integration before changing the alert definition.

[[W07D2 - Policies and thresholds|Return to lesson]]

## Q91

Three allocated vCPUs cost the consumer four dollars each per day. Calculate the seven-day charge.

> [!question]- Reveal the reasoning
> Three times four times seven gives 84 dollars under allocation pricing.

[[W07D3 - Cost allocation|Return to lesson]]

## Q92

A department report omits several machines while the global total looks correct. What metadata could explain it?

> [!question]- Reveal the reasoning
> Missing ownership tags or incomplete group membership can leave charges unassigned.

[[W07D3 - Cost allocation|Return to lesson]]

## Q93

Two workloads issue equal IOPS but one has twice the request size. What happens to throughput?

> [!question]- Reveal the reasoning
> The larger requests transfer twice the bytes per second at the same operation rate.

[[W07D4 - Storage performance|Return to lesson]]

## Q94

A database responds slowly during a resync. Which comparison could challenge that explanation?

> [!question]- Reveal the reasoning
> Compare latency before and during resync and verify that the affected objects share the busy storage path.

[[W07D4 - Storage performance|Return to lesson]]

## Q95

The application process is present yet customers report slow checkout. Which measurement would add useful evidence?

> [!question]- Reveal the reasoning
> Collect request or transaction latency and trace dependencies. Discovery alone establishes presence.

[[W07D5 - Guest visibility and compliance|Return to lesson]]

## Q96

A compliance scan passed last month but a host was rebuilt yesterday. What is needed now?

> [!question]- Reveal the reasoning
> Collect fresh evidence against the applicable baseline because the previous assessment predates the rebuild.

[[W07D5 - Guest visibility and compliance|Return to lesson]]

## Q97

A running VM must leave a host whose only storage is a local disk. What must be relocated?

> [!question]- Reveal the reasoning
> Move both compute state and the VM files to accessible destination storage, subject to compatibility checks.

[[W08D1 - Automation and migration|Return to lesson]]

## Q98

An Orchestrator job times out just after requesting a clone. What should the next run do before cloning again?

> [!question]- Reveal the reasoning
> Look up the request identity and resulting VM. Resume outstanding steps if creation succeeded.

[[W08D1 - Automation and migration|Return to lesson]]

## Q99

A tenant sees no images and central logs went silent after a certificate change. Which two checks separate the problems?

> [!question]- Reveal the reasoning
> Inspect namespace image access directly and independently verify collector trust and recent ingestion.

[[W08D2 - Tenant and monitoring capstone|Return to lesson]]

## Q100

A tenant can create a small VM but a larger one remains pending. What evidence distinguishes a quota failure from placement trouble?

> [!question]- Reveal the reasoning
> Read the admission response and placement events. Compare quota remaining with the requested class and compatible host capacity.

[[W08D2 - Tenant and monitoring capstone|Return to lesson]]
