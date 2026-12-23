# Lab reference
[[Start Here]]

Use the vSphere Client for inventory and the ESXi host shell for these optional read-only commands. None requires vSphere 9. Check local help for build-specific options. A missing feature, license or appliance is a separate issue from command availability.

- `esxcli system version get` — [[W01D1 - Host and appliance]]
- `esxcli network nic list` — [[W02D1 - Packet path and security]]
- `esxcli network ip interface list` — [[W02D2 - VMkernel and switching]]
- `esxcli network vswitch standard list` — [[W02D2 - VMkernel and switching]]
- `esxcli storage filesystem list` — [[W02D3 - VMFS and datastore growth]]
- `esxcli storage core path list` — [[W02D4 - iSCSI and multipathing]]
- `esxcli storage core device list` — [[W03D1 - Build a vSAN cluster]]
- `esxcli system syslog config get` — [[W06D2 - Centralized logs]]

## Version boundaries
- ESXi 8 and vCenter 8 support the core labs. Use an isolated scratch VM. Skip changes if the lab is shared.
- VVF 9 deployment and licensing differ from 8. See [[W05D1 - VVF deployment]] and [[W05D3 - Licensing and appliance protection]].
- Supervisor and vSAN can be studied on supported 8 configurations. Verify the installed service version before using VKS manifests. Older materials may say Tanzu Kubernetes Grid Service.
- Base vCenter charts and events provide sample data only. VCF Operations, Logs and Orchestrator exercises require the corresponding products for live practice.

## Reading
Use [Broadcom TechDocs](https://techdocs.broadcom.com/) for the matching product and release. Study vSphere 8 networking and storage for host practice, then VVF 9 deployment, Supervisor administration and VCF Operations 9 for exam workflows. See [mounting datastores](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/working-with-datastores-in-vsphere-storage-environment/basic-administrative-operations-for-vsphere-datastores/mount-datastores.html). The guide also recommends VMware Cloud Foundation Build, Manage, and Operate and Automation and Operations.

## Version notes and references

No lesson requires a 9-only command. VVF 9 licensing and installer exercises are conceptual on this lab.

- [Broadcom on Host Profiles](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/vmware-cloud-foundation-90-release-notes/platform-product-support-notes/product-support-notes-vsphere.html) documents deprecation in 9.0.
- [VMCA certificate issuance](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-authentication/vsphere-security-certificates.html) explains default trust.
- [vSAN placement requirements](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-planning-and-deployment/designing-and-sizing-a-virtual-san-cluster/designing-and-sizing-virtual-san-fault-domains.html) explains fault domain counts.
