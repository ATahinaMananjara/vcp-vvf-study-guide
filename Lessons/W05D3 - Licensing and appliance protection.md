---
course: VCP-VVF
session: 23
week: 5
day: 3
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]] · [[W05D2 - Identity and authorization|← Previous]] · [[W05D4 - Certificate trust|Next →]]

# Licensing and appliance protection

Week 5 · Day 3 · 60 minutes · Objectives 4.2

> [!info] Lab setup
> Use VAMI on vCenter 8. Compare with VVF 9 licensing on paper.

## 5 min · Start with a problem

> [!goal] Exam target
> Distinguish VVF 9 license management from appliance backup and restoration.

**How do you restore the system that manages the other systems?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D2 - Placement and resource controls|Placement and resource controls]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W05D3 - Licensing and appliance protection.excalidraw|Open the W05D3 Excalidraw canvas]]
> Compare connected registration with disconnected license file exchange. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Inspect the Backup page and record the last successful job if available. Draft a recovery sequence using the appliance installer and an external backup. Record no secrets.

- [ ] Inspect the assigned product and expiration in vCenter 8 without recording keys. Diagram connected registration and disconnected file exchange using [Broadcom guidance](https://knowledge.broadcom.com/external/article/437250/upgrade-path-from-vsphere-8x-to-vmware.html).

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q67|Q67]], [[Practice bank#Q68|Q68]], [[Practice bank#Q69|Q69]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Can you paste a vSphere 8 key into the 9 workflow?

> [!success]- Reveal after answering
> No. Use the entitlement and license file workflow for version 9.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
