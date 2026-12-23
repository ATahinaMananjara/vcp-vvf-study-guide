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
Use [Broadcom TechDocs](https://techdocs.broadcom.com/) for the matching product and release. Study vSphere 8 networking and storage for host practice, then VVF 9 deployment, Supervisor administration and VCF Operations 9 for exam workflows. See [datastore mount checks](https://knowledge.broadcom.com/external/article/417470/how-to-check-datastore-mount-status.html). The guide also recommends VMware Cloud Foundation Build, Manage, and Operate and Automation and Operations.

## Version notes and references

No lesson requires a 9-only command. VVF 9 licensing and installer exercises are conceptual on this lab.

- [Broadcom on Host Profiles](https://knowledge.broadcom.com/external/article/423416/extracting-host-profile-fails-with-error.html) documents deprecation in 9.0.
- [VMCA certificate issuance](https://knowledge.broadcom.com/external/article/340180/virtual-volumes-and-vmware-certificate-a.html) explains default trust.
- [vSAN placement requirements](https://knowledge.broadcom.com/external/article/423188/vsan-object-health-shows-all-objects-in.html) explains fault domain counts.
