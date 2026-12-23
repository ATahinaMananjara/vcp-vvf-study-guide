---
course: VCP-VVF
session: 24
hours: 3
week: 5
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]]

# Certificate trust

Week 5 · Day 4 · 3 hours · Objectives 4.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W05D3 - Licensing and appliance protection]], [[W05D1 - VVF deployment]], [[W04D2 - Supervisor network design]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Identify which trust relationship changed after certificate replacement.

**How does a collector know it reached the real server?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W05D2 - Identity and authorization|Identity and authorization]].

## 30 min · Learn

### What the terms mean

A certificate binds a name to a public key. The endpoint proves possession of the corresponding private key during a secure connection. A certificate authority (CA) signs certificates. Public key infrastructure (PKI) organizes issuers, trust and renewal.

### How it works

Transport Layer Security (TLS) protects a connection. A client checks that the requested name matches, the certificate is valid in time and its issuer chain reaches a trusted root. A subordinate CA can issue certificates under a parent authority.

A certificate pin records a specific expected certificate or key. Replacement may change a pinned value even if the hostname stays the same. Trust checks can fail before the service ever receives the username or password.

### Where you use it

After renewal, a browser may trust the new issuer while a collector still expects the old certificate. Compare the name, issuer, dates and fingerprint with a trusted record before updating the collector.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Certificate rotation

A certificate binds identity to a public key. Clients check the issuer chain, validity period and requested hostname against the certificate.

#### Decision guide

- By default VMware Certificate Authority (VMCA) issues certificates for managed ESXi hosts and internal services.

- A subordinate CA design chains VMCA to enterprise PKI while retaining automated issuance.

- Replacing only the machine SSL certificate changes endpoint trust without making VMCA a subordinate CA.

- Treat subordinate mode as a design scenario subject to PKI approval.

## 20 min · Reference diagram

A trust store contains accepted issuers. The server presents its certificate and required intermediates. A client checks the intended identity, validity and trust chain. A pinned endpoint may need explicit reapproval even with an otherwise valid chain.

```mermaid
flowchart TD
    N0["Root CA"] --> N1["Issuer"] --> N2["Machine SSL certificate"]
    N3["Collector"] --> N4["Validated endpoint"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W05D4 - Certificate trust.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Version boundary.** Practice the transferable steps on vSphere 8. Check the linked reading and the VVF 9 workflow before assuming a menu, license or lifecycle path is identical.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [vSphere Security Certificates](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-authentication/vsphere-security-certificates.html) · [Managing Certificates in VMware vSphere Foundation](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/fleet-management/certificate-management-9-0/managing-certificates-in-vmware-vsphere-foundation.html) · [[Blueprint evidence map]]

## Continue

**[[W05D4 - Practice|Open today’s practice →]]** · [[W05D4 - Certificate trust.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
