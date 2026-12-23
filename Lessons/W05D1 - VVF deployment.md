---
course: VCP-VVF
session: 21
week: 5
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]] · [[W04D5 - VKS and VM Service|← Previous]] · [[W05D2 - Identity and authorization|Next →]]

# VVF deployment

Week 5 · Day 1 · 60 minutes · Objectives 4.1

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Identify which VVF component fulfills a requirement and which deployment input it needs.

**Why deploy several products for one environment?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D2 - Placement and resource controls|Placement and resource controls]].

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W05D1 - VVF deployment.excalidraw|Open the W05D1 Excalidraw canvas]]
> Connect the hosts, vCenter, Operations and Logs. Label each arrow with the traffic it carries. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw the appliances and managed hosts. Mark the direction of management, telemetry and log traffic. Compare the proposed deployment with your current lab.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q61|Q61]], [[Practice bank#Q62|Q62]], [[Practice bank#Q63|Q63]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Which component should you consult for historical utilization across clusters?

> [!success]- Reveal after answering
> VCF Operations with healthy collection from the relevant vCenters.

Why resolve appliance names from the management network before deployment?

> [!success]- Reveal after answering
> Successful address allocation alone cannot guarantee service discovery or certificate name matching.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
