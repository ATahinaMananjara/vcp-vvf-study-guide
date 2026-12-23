---
course: VCP-VVF
session: 23
hours: 3
week: 5
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]]

# Licensing and appliance protection

Week 5 · Day 3 · 3 hours · Objectives 4.2

> [!info] Lab setup
> Use VAMI on vCenter 8. Compare with VVF 9 licensing on paper.

## 10 min · Recall and predict

From memory, revisit [[W05D2 - Identity and authorization]], [[W04D5 - VKS and VM Service]], [[W04D1 - Supervisor and VKS]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Distinguish VVF 9 license management from appliance backup and restoration.

**How do you restore the system that manages the other systems?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D2 - Placement and resource controls|Placement and resource controls]].

## 30 min · Learn

### What the terms mean

A license represents an entitlement to use product capabilities. A backup protects recoverable state. An organization can have a valid subscription while losing its management inventory. Plan for both needs independently.

### How it works

The vSphere Client manages the inventory. The vCenter Server Appliance Management Interface (VAMI) manages the appliance itself. Its separate web service on port 5480 exposes appliance health, update and backup tasks.

A file-based backup saves appliance configuration and selected data to an external destination. Restoration uses the installer to deploy a replacement appliance and import the saved data. HA can restart an intact VM elsewhere but cannot reconstruct a lost inventory database by itself.

### Where you use it

If the vCenter VM is lost, identify a surviving host, installer, backup location and credentials that remain accessible without vCenter. Then identify where the version 9 subscription is managed.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### License assignment

VVF 9 uses subscription license files through VCF Operations and the Business Services Console. An 8.x key cannot be converted into a 9.x key.

#### Decision guide

- Run VCSA as a managed appliance VM and plan HA restart on surviving hosts, independent host access and recovery from backup.

- Use the appliance management interface (VAMI) at https://<vcenter-fqdn>:5480 for networking, time, services, updates and scheduled file-based backups to external storage.

- Keep the restore target reachable without vCenter.

## 20 min · Reference diagram

A valid entitlement permits product use. Appliance recovery restores system state. VVF 9 uses subscription license files and Operations registration. vSphere 8 key assignment remains useful for comparison but cannot reproduce that process.

```mermaid
flowchart TD
    N0["Entitlement"] --> N1["Business Services Console"] --> N2["VCF Operations"] --> N3["License assignment"]
    N4["VAMI"] --> N5["External backup"] --> N6["Restore installer"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W05D3 - Licensing and appliance protection.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Version boundary.** Practice the transferable steps on vSphere 8. Check the linked reading and the VVF 9 workflow before assuming a menu, license or lifecycle path is identical.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Licensing Overview](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/licensing/licensing-overview.html) · [File-Based Backup and Restore of vCenter](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vcenter-installation-and-setup/file-based-backup-and-restore-of-a-vcenter-server-environment.html) · [[Blueprint evidence map]]

## Continue

**[[W05D3 - Practice|Open today’s practice →]]** · [[W05D3 - Licensing and appliance protection.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
