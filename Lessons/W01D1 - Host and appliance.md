---
course: VCP-VVF
session: 1
week: 1
day: 1
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week 1]] · [[W01D2 - Placement and resource controls|Next →]]

# How one server runs two operating systems

Week 1 · Day 1 · 60 minutes · Objectives 2.1, 2.2

> [!info] Lab setup
> Start with a browser and a sheet of paper. You can follow the example even if you haven’t installed anything yet.

## 5 min · Start with a problem

> [!goal] Exam target
> Distinguish the component that runs guests from the one that manages many hosts. Use the failure described in the question to choose between ESXi and vCenter.

A small business has one physical server. It needs a Windows application for payroll and a Linux website. Each needs its own operating system and its own restart schedule.

- [ ] Predict what would happen if payroll needed a restart during business hours. Would the website have to go down too? Save your guess.

## 15 min · Learn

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

## 25 min · Lab

> [!example] [[W01D1 - Host and appliance.excalidraw|Open the W01D1 Excalidraw canvas]]
> Put two guests above ESXi and the physical host. Use a dashed arrow for management from vCenter. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

Use a browser and an account you already have. Leave the machines running.

1. **Find the host · 5 min.** Open the ESXi Host Client at `https://<host-address>/ui`. Replace the placeholder with the host’s address. Select **Host → Summary**. Record the ESXi version, CPU model and physical memory.
2. **Find a guest · 7 min.** Open **Virtual Machines**, select a VM and inspect its summary. Record the guest OS, configured vCPUs, memory and disk capacity. If the host is empty, use a sample Linux VM with 2 vCPUs and 4 GB RAM. Label it simulated.
3. **Compare the two views · 6 min.** If you have vCenter, open `https://<vcenter-address>/ui` and locate the same VM in the vSphere Client. Identify its host. Seeing the VM in two clients does not create a second VM. Without vCenter, draw where the central manager would connect.
4. **Explain the boundaries · 7 min.** Draw a box around the host, a layer for ESXi and two guest boxes above it. Mark what stops for a Windows restart, a vCenter outage and a physical power loss. Compare with your opening prediction.

**Optional ESXi 8 shell check** — If you already have shell access, `esxcli system version get` displays the host software version. Compare it with the Host Client. You can complete the lab entirely in the browser.

> [!info]- Further reading
> [VMware’s acronym table, page 4](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp4442.pdf#page=4) and [IBM’s guide to hypervisor types](https://www.ibm.com/think/topics/hypervisors).

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q1|Q1]], [[Practice bank#Q2|Q2]], [[Practice bank#Q3|Q3]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can two busy guests slow each other down?

> [!success]- Reveal after answering
> They compete for physical resources. Check CPU ready time alongside demand before adding vCPUs.

What survives a vCenter outage?

> [!success]- Reveal after answering
> Running guests generally continue. Central inventory and new vCenter tasks become unavailable.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____


Mark **done** in Properties when finished. Use **revisit** for a retry.
