---
course: VCP-VVF
session: 37
hours: 3
week: 8
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 08 - Integration and exam practice|Week 8]]

# Tenant and monitoring capstone

Week 8 · Day 2 · 3 hours · Objectives 2.5 4.1 4.2 4.3 4.4

> [!info] Lab setup
> Supervisor and Operations scenario. Simulate missing components.

## 10 min · Recall and predict

From memory, revisit [[W08D1 - Automation and migration]], [[W07D4 - Storage performance]], [[W06D5 - Content packs and dashboards]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Separate a provisioning failure from a gap in monitoring evidence.

**Why can a provisioning request fail while monitoring shows nothing?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W04D3 - Namespace access|Namespace access]].

## 30 min · Learn

### What the terms mean

A tenant is a team that consumes shared infrastructure within assigned boundaries. A provisioning request asks the platform to create something. An observation describes what a monitoring system has actually collected. These travel through different paths.

### How it works

Follow the request from user identity to namespace access, image and class availability, storage and capacity. A denial at one step can prevent later steps from occurring. Record the first failed condition rather than guessing from the final symptom.

Follow the evidence independently from source event through forwarding, collector trust and search. A broken collector can hide evidence without causing the provisioning failure. Use the source system’s own event time to compare paths.

### Where you use it

A developer cannot see an image, and the log search is empty after certificate renewal. Check image assignment directly in the namespace. Then verify collector trust and look for a new event. State what each successful check actually proves.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Tenant rehearsal

Trace dependencies from Supervisor readiness through namespace entitlement to cluster reconciliation.

#### Operations rehearsal

Certificate rotation can break trust independently on each collection path.

#### Decision guide

- Separate a failed workload request from a failed monitoring path.

- Check the tenant’s image, class, quota and storage first.

- Then verify the collector trust chain and timestamp of the last event before relying on an empty log search.

## 20 min · Reference diagram

A deployment failure and a monitoring gap may coincide. Keep separate hypotheses until the evidence connects them. A useful incident report includes time, observed scope, decision, expected recovery signal and a check that unrelated access remains restricted.

```mermaid
flowchart TD
    N0["Tenant"] --> N1["Namespace"] --> N2["Image and class"] --> N3["Workload"]
    N4["Source"] --> N5["Collector trust"] --> N6["Search"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W08D2 - Tenant and monitoring capstone.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Mixed lab.** vSphere 8 supports the inventory checks. Use the workbook for missing Supervisor, monitoring or Orchestrator infrastructure.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Troubleshooting Networking](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsphere-supervisor-installation-and-configuration/troubleshooting-vsphere-with-kubernetes/troubleshooting-networking.html) · [Cloud Proxy Troubleshooting](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/fleet-management/collecting-data-with-cloud-proxies-in-vrealize-operations-cloud/cloud-proxy-troubleshooting.html) · [[Blueprint evidence map]]

## Continue

**[[W08D2 - Practice|Open today’s practice →]]** · [[W08D2 - Tenant and monitoring capstone.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
