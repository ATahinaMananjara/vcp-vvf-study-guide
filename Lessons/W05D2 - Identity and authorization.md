---
course: VCP-VVF
session: 22
week: 5
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]] · [[W05D1 - VVF deployment|← Previous]] · [[W05D3 - Licensing and appliance protection|Next →]]

# Identity and authorization

Week 5 · Day 2 · 60 minutes · Objectives 4.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 5 min · Start with a problem

> [!goal] Exam target
> Choose the narrowest role assignment that allows the required action.

**Why can someone sign in but still fail to start a VM?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 15 min · Learn

### What the terms mean

Authentication establishes who the caller is. Authorization decides what that identity can do. An identity source is a directory of users and groups, such as Active Directory (AD). Lightweight Directory Access Protocol (LDAP) is one way to query it.

### How it works

Single Sign-On (SSO) lets services rely on a shared authentication system. A Security Token Service issues signed evidence of a successful login. The receiving service validates that token before evaluating access.

Role-based access control (RBAC) groups individual actions called privileges into roles. A permission connects a user or group to a role on an inventory object. Inheritance can extend that assignment to children of the object.

### Where you use it

A help desk employee needs to restart training VMs. Grant the necessary actions on the training folder, then compare access to one VM inside and one outside. Also check other memberships that could broaden access.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Least privilege

A role groups privileges. A permission binds a principal to a role at an inventory object. Propagation determines descendant coverage.

#### Decision guide

- The SSO domain centralizes authentication and token issuance through the Security Token Service.

- A supported directory identity source such as AD over LDAP with TLS can expose corporate accounts.

- Authentication establishes identity.

- A role grants privileges through a permission assigned to a principal on an object.

- Propagate to children extends its scope.

## 25 min · Lab

> [!example] [[W05D2 - Identity and authorization.excalidraw|Open the W05D2 Excalidraw canvas]]
> Draw permission inheritance from the folder down to the training VM. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Create a paper role allowing power on and off but no hardware changes. Trace inherited rights to a VM and check what changes when propagation is disabled.

- [ ] Inspect effective access on a scratch folder. Design a group allowed to power on test VMs only. Specify one allowed and one denied action.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q64|Q64]], [[Practice bank#Q65|Q65]], [[Practice bank#Q66|Q66]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why avoid assigning the role at the root with propagation?

> [!success]- Reveal after answering
> It could extend power control to unrelated workloads.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
