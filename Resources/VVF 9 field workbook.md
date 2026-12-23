# VVF 9 field workbook

[[Study dashboard]] · Week 5 · Use these fictional records to plan a new VVF environment. They illustrate dependencies and are not a supported sizing specification.

## Day 1 · Build and validate a deployment specification

| Role | Name | Address | Observed result |
|---|---|---|---|
| Installer | install.lab.example | 192.0.2.10 | Management route reachable |
| vCenter | vc.lab.example | 192.0.2.11 | A and PTR consistent |
| Operations | ops.lab.example | 192.0.2.12 | PTR points to retired.lab.example |
| Hosts | esx01–03.lab.example | 192.0.2.21–23 | esx03 cannot resolve time source |
| Resolver | ns.lab.example | 192.0.2.53 | Available from two hosts |
| Time | time.lab.example | 192.0.2.54 | Responds by address |

Before deployment confirm subscription access, interoperability, CPU and storage eligibility, reserved addresses, DNS, NTP, management network, password handling and appliance footprints. Identify two errors and the minimum evidence for closure.

**VVF 9 workflow.** Obtain compatible software, deploy the VCF Installer appliance on prepared infrastructure, prepare the software source and select the VVF deployment path. Enter the host, vCenter, cluster, networking, storage and Operations inputs exposed by the chosen build. Run validation. Save the sanitized validation summary. Resolve the failing dependency before attempting deployment. Afterward check inventory, services, licensing, collection and workload access. Verify which optional components require separate onboarding.

**vSphere 8 transfer lab.** Inspect an existing ESXi host’s management network and DNS. In an isolated nested lab with authorized media, review the ESXi installer target, management setup and vCenter appliance Stage 1 target. Stage 2 configures the appliance and SSO. In the client create a scratch datacenter and empty cluster if permitted. Review Add Hosts, certificate identity, licensing, HA and DRS settings. Cancel before moving existing hosts. Remove only empty training objects. This exercise does not reproduce the VVF 9 installer.

## Day 2 · Permissions

| Group | Role | Scope | Propagate |
|---|---|---|---|
| Trainers | Power operations | Training folder | Yes |
| Observers | Read only | Lab datacenter | Yes |
| LegacyAdmins | Administrator | Root | Yes |

Mia belongs to Trainers and Observers. Leo belongs to all three. Predict whether each may edit a production VM. Assume no additional assignments. Inspect effective permissions before concluding. Removing Leo from Trainers leaves the broader path. Document how to test a denied operation without editing a production VM.

## Day 3 · Subscription and recovery

**Connected VVF 9** — Identify the correct organization and entitlement in the Business Services Console. Confirm Operations registration, choose the entitled capacity and assign the appropriate solution license through the supported licensing workflow. Recheck assigned capacity, subscription status and reporting health.

**Disconnected VVF 9** — Use the documented offline registration and file exchange for the installed build. Transfer the requested registration or usage artifact to the connected console, obtain the matching license artifact and import it into the correct environment. Record renewal and reporting obligations from the console. Never reuse another environment’s file.

**Exercise.** A site owns 120 eligible capacity units. Seventy are already allocated and a new assignment needs 60. Calculate the gap, then list what a backup restore would and would not change.

> [!success]- Compare
> Ten units are missing. Appliance recovery can restore configuration and history. It cannot increase entitlement. Confirm actual licensing units and eligibility with the subscription.

## Day 4 · Trust worksheet

Inspect three reports. Browser validation for vc.lab.example succeeds. A collector uses an IP address absent from the certificate. A second collector uses the correct name but retains an older fingerprint. A third machine’s clock precedes the validity period. Map each failure to name, pin or time. Verify issuer and fingerprint through a trusted channel before changing a trust relationship.

## Day 5 · Lifecycle board

For each component record present build, approved target, dependency, supported upgrade method, precheck, backup, owner, rollback boundary and first health signal. Review the product interoperability matrix and release-specific upgrade sequence before changing any component. Separate platform lifecycle from host image remediation. Mark the first stop condition on this timeline.

1. Management backups are current. Hardware support is verified.
2. A pilot host cannot evacuate because a required host rule leaves no destination.
3. Remaining hosts are scheduled for the same maintenance window.

Stop at step 2. Resolve placement and capacity, repeat the precheck and verify one complete recovery before proceeding. A backup of one component is not a rollback plan for the whole environment.

[VVF 9 overview](https://blogs.vmware.com/cloud-foundation/2025/06/17/now-available-vmware-vsphere-foundation-9-0/) · [Licensing](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/licensing/licensing-overview.html) · [Compatibility guide](https://compatibilityguide.broadcom.com/) · [Broadcom documentation](https://techdocs.broadcom.com/)
