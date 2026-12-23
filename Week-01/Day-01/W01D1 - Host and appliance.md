---
course: VCP-VVF
session: 1
hours: 3
week: 1
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]]

# How one server runs two operating systems

Week 1 · Day 1 · 3 hours · Objectives 2.1 2.2

> [!info] Lab setup
> Start with a browser and a sheet of paper. You can follow the example even if you haven’t installed anything yet.

## 10 min · Recall and predict

Start with your own description of a physical host. Then attempt the question below.

> [!goal] Exam target
> Distinguish the component that runs guests from the one that manages many hosts. Use the failure described in the question to choose between ESXi and vCenter.

A small business has one physical server. It needs a Windows application for payroll and a Linux website. Each needs its own operating system and its own restart schedule.

- [ ] Predict what would happen if payroll needed a restart during business hours. Would the website have to go down too? Save your guess.

## 30 min · Learn

### What makes a computer a server?

A **server** provides something other computers use, such as a website. The word can mean the physical computer or the software providing that service. Here the physical server is the machine you could unplug.

Inside it, a **central processing unit (CPU)** executes instructions. **Random access memory (RAM)** holds the code and data currently in use. A **disk** keeps data after power is removed. A **network adapter** sends and receives data.

An **operating system (OS)** such as Windows or Linux manages those resources for applications. When you restart that OS, every application running inside it stops. We want payroll and the website to have separate operating systems.

### How do two operating systems share one machine?

**Virtualization** lets software present the resources of one computer as several separate computers. Each software-defined computer is a **virtual machine (VM)**. Inside one VM, Windows sees processors, memory, a disk and a network adapter. Linux sees its own set inside the other VM.

The physical machine running the VMs is the **host**. The OS inside a VM is the **guest**. A **hypervisor** is the software that creates and controls these virtual machines. It assigns physical resources to them and keeps their memory and execution separate.

### What does ESXi stand for?

**ESXi** expands to **Elastic Sky X Integrated**. ESX was the earlier product name. The words come from VMware’s naming history. What matters for administering your lab is that ESXi is VMware’s software for running VMs directly on a server.

### Why call it Type 1? What is Type 2?

The number describes where the hypervisor runs. Both types can run the same Linux guest. What changes is the software underneath.

| Layer, from top to bottom | Type 1 · bare metal                       | Type 2 · hosted                            |
| ------------------------- | ----------------------------------------- | ------------------------------------------ |
| Guest                     | Linux VM running the website              | Linux VM running a test website            |
| Hypervisor                | VMware ESXi                               | VMware Workstation on Windows              |
| Under the hypervisor      | Physical server                           | Windows on the laptop                      |
| Typical use               | A dedicated server running many workloads | Trying another OS while using your desktop |

**Bare metal** means the hypervisor controls the hardware directly. You boot the server into ESXi. With a **hosted** hypervisor you first boot a general-purpose OS, then launch the virtualization application. If your lab runs ESXi inside another VM, you are using **nested virtualization**. Draw the extra outer layer so you know which hardware each layer sees.

### Follow one request through the server

1. A customer opens the website. A request reaches the Linux VM through its virtual network adapter.
2. Linux gives the web application time on a virtual CPU (**vCPU**). ESXi schedules that work on a physical processor. Two assigned vCPUs do not mean two cores are permanently reserved.
3. The application reads the page from its virtual disk. ESXi maps the virtual disk to underlying storage and returns the data.
4. Linux sends the response. Meanwhile, Windows can restart inside its own VM without rebooting Linux.

This is **consolidation**. Several workloads share hardware, reducing the number of physical servers needed. They also share some risks. Busy VMs can compete for CPU time, and a physical power failure stops both guests on that host.

### Where do vSphere and vCenter fit?

**vSphere** is VMware’s virtualization platform. **ESXi** runs the VMs. **vCenter Server** keeps an inventory of hosts and VMs and coordinates management across them. A **management plane** is the part that accepts administrative decisions, such as a request to power on a VM.

An **appliance** is software delivered with its operating system already configured for a particular job. The **vCenter Server Appliance (VCSA)** is itself a VM running VMware’s Photon OS, a Linux distribution. That explains how you can start with an empty ESXi host and add vCenter later.

- **Stage 1** deploys the appliance VM to a host and sets its network identity.
- **Stage 2** configures services, time and Single Sign-On (SSO), which lets related services trust a shared login.

If vCenter stops, ESXi still runs the guests. Central management is unavailable. If the physical host stops, every VM running there stops, including vCenter if it lives there. Later you’ll learn how another host can restart them.

## 20 min · Reference diagram

An installation target is where software is written. A boot device starts the host. A datastore holds VM files. Confusing these roles can erase a working machine. A management address lets the administrator reach ESXi independently of the guest networks.

```mermaid
flowchart TD
    N0["Hardware"] --> N1["ESXi"] --> N2["VM"] --> N3["Guest OS"] --> N4["Application"]
    N5["vCenter"] --> N1["ESXi"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W01D1 - Host and appliance.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**vSphere 8 lab.** Use a supported training environment. For unavailable features use the case and label the result simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Getting Started with vSphere Foundation](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/overview-of-vmware-cloud-foundation-9/getting-started-with-vsphere-foundation.html) · [vSphere Single Host Management - VMware Host Client](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-single-host-management-vmware-host-client.html) · [[Blueprint evidence map]]

## Continue

**[[W01D1 - Practice|Open today’s practice →]]** · [[W01D1 - Host and appliance.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
