---
course: VCP-VVF
session: 5
week: 1
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]] · [[W01D4 - Guest operations and recovery|← Previous]] · [[W02D1 - Packet path and security|Next →]]

# Templates and encryption

Week 1 · Day 5 · 60 minutes · Objectives 2.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Distinguish template distribution, encryption at rest and encryption during migration.

**How can two offices deploy the same trusted server?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D4 - Guest operations and recovery|Guest operations and recovery]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W01D5 - Templates and encryption.excalidraw|Open the W01D5 Excalidraw canvas]]
> Connect the publisher, subscriber and branch VM. Mark which files must arrive before a network outage. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] In a template deployment wizard locate storage and network mapping, then cancel. Compare an uncached template during a publisher outage with an encrypted VM whose keys are unavailable. Record the separate recovery dependency for each.

- [ ] Diagram template distribution to a second site. Inspect key provider status and list the backup and restore dependencies before proposing an encrypted clone.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q13|Q13]], [[Practice bank#Q14|Q14]], [[Practice bank#Q15|Q15]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Will a copied encrypted disk alone recover the guest?

> [!success]- Reveal after answering
> No. Recovery also requires access to the appropriate keys and compatible infrastructure.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
