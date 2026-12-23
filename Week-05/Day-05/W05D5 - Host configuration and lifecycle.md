---
course: VCP-VVF
session: 25
hours: 3
week: 5
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]]

# Host configuration and lifecycle

Week 5 · Day 5 · 3 hours · Objectives 4.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W05D4 - Certificate trust]], [[W05D2 - Identity and authorization]], [[W04D3 - Namespace access]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose image remediation, configuration correction or host customization.

**How do you keep ten hosts consistent?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D3 - Choose VM hardware|Choose VM hardware]].

## 30 min · Learn

### What the terms mean

A desired state describes how a host should look. Drift is a difference between that target and the current state. Compliance checking reports differences. Remediation changes the host to correct them.

### How it works

A software image specifies the ESXi release and approved components. A vSphere Installation Bundle (VIB) packages host software such as a driver. Firmware runs on a hardware device. A driver lets ESXi communicate with that device. Versions of both must work together.

Configuration covers settings such as networking and time sources. A profile can share common settings while allowing unique addresses. Preboot Execution Environment (PXE) lets a machine start from network-provided boot files before a local OS loads.

### Where you use it

A host with the right ESXi build can still have a wrong time source. A host with correct networking can still carry an unexpected driver. Decide whether the discrepancy belongs to software, settings or hardware before remediation.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Lifecycle planning

A desired image describes ESX version, vendor add-on and components. Compliance identifies drift. Remediation applies changes and may require evacuation.

#### Decision guide

- vSphere Lifecycle Manager (vLCM) images define desired software.

- A vendor hardware support manager enables supported firmware and driver integration.

- Host Profiles capture reference configuration and check drift.

- Answer files supply unique IPs or adapter selections.

- Auto Deploy can PXE boot a stateless host from a network image.

- Host Profiles are deprecated in vSphere 9.

- Study cluster-level vSphere Configuration Profiles for the newer approach.

## 20 min · Reference diagram

A vLCM desired image combines an ESX base release, applicable vendor add-on, components and optional supported firmware integration. Compatibility checks compare the target with hardware and adjacent products. Configuration profiles address settings separately.

```mermaid
flowchart TD
    N0["Image"] --> N1["Compliance scan"] --> N2["Precheck"] --> N3["Staged remediation"]
    N4["Evacuation"] --> N5["Host return"] --> N6["Health check"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W05D5 - Host configuration and lifecycle.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Version boundary.** Practice the transferable steps on vSphere 8. Check the linked reading and the VVF 9 workflow before assuming a menu, license or lifecycle path is identical.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [How to Use vSphere Lifecycle Manager Images](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/managing-host-and-cluster-lifecycle/using-images-to-install-and-update-esxi-hosts-and-clusters.html) · [[Blueprint evidence map]]

## Continue

**[[W05D5 - Practice|Open today’s practice →]]** · [[W05D5 - Host configuration and lifecycle.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
