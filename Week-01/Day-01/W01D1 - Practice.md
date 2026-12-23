[[W01D1 - Host and appliance|← Lesson]] · [[W01D1 - Host and appliance.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Host and appliance

Week 1 · Day 1 · 40 minutes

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

## Finish

Return to [[W01D1 - Host and appliance|the lesson]] to update **done** and **revisit**. [[W01D2 - Placement and resource controls|Next session →]]
