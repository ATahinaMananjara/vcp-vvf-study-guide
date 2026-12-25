---
title: vSphere 8 vs vSphere 9 Differences
tags: [vvf, revision]
---
# vSphere 8 vs vSphere 9 Differences

[[Study dashboard]] · [[Exam Defaults and Limits]] · [[ESXCLI and Troubleshooting Commands]]

## What transfers from the 8 lab?

Start with [[W01D1 - Host and appliance]]. The host runs the VMs. vCenter manages the inventory and coordinates cluster operations. In both versions, a VMkernel adapter carries host services such as vMotion. You can practise tracing these paths on either release.

The table compares **vSphere 8.x training environments** with **VVF 9.0**. VMware vSphere Foundation (VVF) includes management capabilities beyond the hypervisor. A standalone ESX host cannot demonstrate every suite workflow.

| Decision | vSphere 8.x | VVF 9.0 |
|---|---|---|
| Identify a host | Product documentation uses ESXi | Documentation uses ESX. Verify the build on the actual host |
| Assign entitlement | In a traditional key-based deployment, assign product keys through vCenter | Use VCF Operations and the VCF Business Services console for registration and license files |
| Find monitoring tools | Older courses refer to Aria Operations and Aria Operations for Logs | Look for VCF Operations and VCF Operations for Logs |
| Plan host updates | Existing clusters may use baselines or a desired image | Practise the desired image workflow. Check the cluster management mode before planning an upgrade |
| Size a large VM | Up to 768 virtual CPUs per VM | Up to 960 with the required compatibility and hardware |
| Use fast local storage for memory | 8.0 U3 offered NVMe memory tiering as a technical preview | 9.0 introduces production support on eligible configurations. Cold memory pages can move to NVMe |

## Practise the changes

### Licensing without Internet access

In [[W05D3 - Licensing and appliance protection]], draw the boundary between the isolated site and the online portal. In connected mode, VCF Operations exchanges licensing information with the service. In disconnected mode, an administrator transfers usage data out and brings the resulting license file back. Verify the assignment in Operations. A vCenter appliance backup serves a separate recovery purpose.

### Lifecycle management

Use [[W05D5 - Host configuration and lifecycle]]. Inspect the cluster’s Updates view. Record the ESX base version, vendor add-on if applicable and additional components. Compliance compares installed software with the desired image. Remediation applies changes. Before remediation, verify that the other host can carry the running VMs and reach their storage.

### Commands and lab boundaries

Run `esxcli system version get` on each nested host. Record the release and build next to your results. The inspection commands in [[ESXCLI and Troubleshooting Commands]] are shared across both releases. A change in the product name alone does not require different shell syntax.

With two nested hosts and one vCenter you can compare networks, storage visibility and migration readiness. If VCF Operations is absent, rehearse registration on paper and mark it as a walkthrough. Nested results cannot demonstrate physical NVMe tiering performance.

> [!question]- A lab has vCenter 9 and two ESX hosts. Where would you check a disconnected VVF license exchange?
> Inspect VCF Operations registration and the portal file exchange. First establish whether Operations is deployed.

> [!question]- A cluster reports image drift. Has the update already run?
> Drift indicates a difference from desired state. Review compliance details and remediation history before deciding what to do.

## Official reading

- [VVF 9.0 features and scale](https://blogs.vmware.com/cloud-foundation/2025/06/17/now-available-vmware-vsphere-foundation-9-0/)
- [Licensing overview](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/licensing/licensing-overview.html) and [connected and disconnected workflows](https://blogs.vmware.com/cloud-foundation/2025/06/24/licensing-in-vmware-cloud-foundation-9-0/)
- [Baseline to image conversion example](https://knowledge.broadcom.com/external/article/388462)
- [Hardware compatibility](https://compatibilityguide.broadcom.com/)
