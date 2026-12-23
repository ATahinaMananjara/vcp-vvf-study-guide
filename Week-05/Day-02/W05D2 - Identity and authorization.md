---
course: VCP-VVF
session: 22
hours: 3
week: 5
day: 2
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week 5]]

# Identity and authorization

Week 5 · Day 2 · 3 hours · Objectives 4.2

> [!info] Lab setup
> vSphere 8 • Use your lab inventory or model missing resources.

## 10 min · Recall and predict

From memory, revisit [[W05D1 - VVF deployment]], [[W04D4 - Supervisor readiness]], [[W03D5 - Efficiency and capacity]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Choose the narrowest role assignment that allows the required action.

**Why can someone sign in but still fail to start a VM?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W01D1 - Host and appliance|Host and appliance]].

## 30 min · Learn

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

## 20 min · Reference diagram

Identity providers establish who authenticated. Role assignment specifies allowed operations on a particular object. A group can receive additional access through other assignments. A positive test alone cannot prove a boundary.

```mermaid
flowchart TD
    N0["Identity source"] --> N1["SSO"] --> N2["Principal"]
    N3["Role"] --> N4["Permission"] --> N5["Inventory scope"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W05D2 - Identity and authorization.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**Version boundary.** Practice the transferable steps on vSphere 8. Check the linked reading and the VVF 9 workflow before assuming a menu, license or lifecycle path is identical.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Understanding Authorization in vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-security/vsphere-permissions-and-user-management-tasks/understanding-authorization-in-vsphere.html) · [[Blueprint evidence map]]

## Continue

**[[W05D2 - Practice|Open today’s practice →]]** · [[W05D2 - Identity and authorization.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
