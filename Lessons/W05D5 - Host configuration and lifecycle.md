---
course: VCP-VVF
session: 25
week: 5
day: 5
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]] · [[W05D4 - Certificate trust|← Previous]] · [[W06D1 - Analytics architecture|Next →]]

# Host configuration and lifecycle

Week 5 · Day 5 · 60 minutes · Objectives 4.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose image remediation, configuration correction or host customization.

**How do you keep ten hosts consistent?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D3 - Choose VM hardware|Choose VM hardware]].

## 15 min · Learn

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

## 25 min · Lab

- [ ] Classify a changed VIB, a wrong NTP server and a host IP as image drift, configuration drift or host customization. Inspect the cluster image without remediation.

- [ ] Review cluster Updates. Draft an ordered change with interoperability checks, backups, image compliance, prechecks, staged remediation and postchecks. Do not apply it.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q73|Q73]], [[Practice bank#Q74|Q74]], [[Practice bank#Q75|Q75]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why check HA capacity first?

> [!success]- Reveal after answering
> Taking a host offline can leave too few resources for workloads and failover.


## 5 min · Weekly review

- [ ] Record your result. Update [[Objective tracker]] with your strongest artifact and weakest decision.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
