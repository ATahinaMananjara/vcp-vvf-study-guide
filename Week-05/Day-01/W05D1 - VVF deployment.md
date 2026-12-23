---
course: VCP-VVF
session: 21
hours: 3
week: 5
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]]

# VVF deployment

Week 5 · Day 1 · 3 hours · Objectives 4.1

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W04D5 - VKS and VM Service]], [[W04D3 - Namespace access]], [[W03D4 - Maintenance and resync]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Identify which VVF component fulfills a requirement and which deployment input it needs.

**Why deploy several products for one environment?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D2 - Placement and resource controls|Placement and resource controls]].

## 30 min · Learn

### What the terms mean

VMware vSphere Foundation (VVF) brings together virtualization, storage and operations capabilities. vSphere runs and manages workloads. vSAN supplies shared storage. VMware Cloud Foundation (VCF) Operations analyzes measurements and VCF Operations for Logs collects event messages.

### How it works

Deployment creates working services from installation packages. A deployment specification supplies the host names, addresses, networks and storage choices that connect them. A fully qualified domain name (FQDN) identifies a system within its DNS domain.

The Domain Name System (DNS) translates a name to an address. Reverse lookup associates an address with a name. Network Time Protocol (NTP) keeps clocks aligned. Correct names and clocks help certificates, login tokens and event timelines work across appliances.

### Where you use it

Before deploying a second site, ask which endpoint each appliance contacts. Verify the name from the network that will use it. A successful lookup on your laptop alone leaves the appliance path unproven.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Build the inventory

ESX hosts provide compute, vCenter manages inventory, vSAN provides storage, Supervisor supports Kubernetes, and Operations and Logs provide visibility.

#### Deployment sequence

The VCF Installer supports VVF deployment. A deployment specification ties host inventory to network, storage, appliance and credential requirements.

#### Decision guide

- Use VCF Operations for inventory analytics, capacity and performance dashboards.

- Use VCF Operations for Logs to investigate event text.

- Map these alongside vSphere and vSAN before choosing a deployment workflow.

## 20 min · Reference diagram

A greenfield deployment creates a new environment. An existing estate needs a supported upgrade or convergence path. Selecting the correct product changes which components and inputs apply. Do not transfer every requirement of a full VCF design into a VVF plan.

```mermaid
flowchart TD
    N0["VCF Installer"] --> N1["VVF deployment"] --> N2["vCenter"] --> N3["ESX cluster"]
    N4["VCF Operations"] --> N5["Inventory collection"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W05D1 - VVF deployment.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Version boundary.** Practice the transferable steps on vSphere 8. Check the linked reading and the VVF 9 workflow before assuming a menu, license or lifecycle path is identical.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [What is the VMware Cloud Foundation Installer?](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/deployment/what-is-the-vcf-installer-.html) · [[Blueprint evidence map]]

## Continue

**[[W05D1 - Practice|Open today’s practice →]]** · [[W05D1 - VVF deployment.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
