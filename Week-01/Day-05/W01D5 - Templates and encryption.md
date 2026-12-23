---
course: VCP-VVF
session: 5
hours: 3
week: 1
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]]

# Templates and encryption

Week 1 · Day 5 · 3 hours · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W01D4 - Guest operations and recovery]], [[W01D2 - Placement and resource controls]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Distinguish template distribution, encryption at rest and encryption during migration.

**How can two offices deploy the same trusted server?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D4 - Guest operations and recovery|Guest operations and recovery]].

## 30 min · Learn

### What the terms mean

A template is a prepared VM used as a starting point. A clone is a copy you can run. A content library stores reusable items such as templates and installation images. A publisher exposes the catalog and a subscriber synchronizes it.

### How it works

An ISO file represents installation media. Open Virtualization Format (OVF) describes a packaged appliance and its configurable properties. An Open Virtual Appliance (OVA) bundles the description and related files in one archive. During deployment, values such as the new address personalize the copy.

Encryption at rest protects stored data. Encryption in transit protects bytes crossing a network. A key provider supplies the key material needed to unlock protected data. A migration may need both forms of protection.

### Where you use it

A branch office can see a template name while the publisher is offline. If only the catalog was synchronized, deployment still needs the missing files. If the files are cached but encrypted, separately check access to the keys.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Libraries and encryption

A local library owns content. Publishing lets subscribed libraries synchronize. Encryption relies on a key provider whose recovery must be planned separately.

#### Decision guide

- OVF properties defined in an OVF or OVA package can prompt for IP, gateway and credentials during deployment.

- Convert a prepared VM to a template to deploy consistent independent VMs.

- A subscriber downloading on demand saves local capacity but needs the publisher when an uncached item is requested.

- VM encryption protects VM files and selected disks at rest through a configured key provider.

- Back up the Native Key Provider securely outside vCenter.

- For mandatory in-transit protection choose Required under encrypted vMotion.

- Opportunistic permits fallback.

## 20 min · Reference diagram

A subscribed library can fetch item metadata before the actual files. Deployment may depend on publisher connectivity. Encryption introduces a separate dependency on keys, including after a disaster. VM disk encryption and encrypted migration protect different stages.

```mermaid
flowchart TD
    N0["Published library"] --> N1["Subscriber"] --> N2["Deployment"] --> N3["VM"]
    N4["Key provider"] --> N3["VM"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W01D5 - Templates and encryption.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Virtual Machine Encryption](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-security/virtual-machine-encryption.html) · [Using Content Libraries](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-virtual-machine-administration/using-content-libraries.html) · [[Blueprint evidence map]]

## Continue

**[[W01D5 - Practice|Open today’s practice →]]** · [[W01D5 - Templates and encryption.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
