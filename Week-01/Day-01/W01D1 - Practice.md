[[W01D1 - Host and appliance|← Lesson]] · [[W01D1 - Host and appliance.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 01 - Virtualization and compute|Week plan]]

# Practice · Host and appliance

Week 1 · Day 1 · 120 minutes of practice

## 60 min · Build an inventory before installation

**Setup · 10 min.** Use [[Infrastructure fieldwork]] and the sample below. Record product build, scope, baseline and whether you can run the task live. Use isolated training objects. Preserve management connectivity. If a tool is absent, complete the same decision using the case data.

**Guided run · 35 min**

1. On an empty nested server only, identify the boot disk by size. Review the installer up to disk selection and cancel unless the target is disposable. On an existing host use Host Client → Storage → Devices instead.
2. Read the management IP, subnet, gateway, DNS and time configuration. In the direct console, identify Configure Management Network and Test Management Network. Do not change uplinks.
3. Compare Host Client → Virtual Machines with the same VM in vCenter. Sketch a recovery access path when vCenter is unavailable.

**Verify · 15 min.** Use this independent example. Write your prediction and name the observation that would disprove it.

> [!example] Case data
> Host A has 32 GB RAM, eight cores and two guests with 8 GB and four vCPUs each. The inventory portal fails but both guests answer.

> [!success]- Expected result and reasoning
> A central management outage is consistent with both guests running. Direct access to A should show their state. The assigned vCPU count alone says nothing about contention.

## 30 min · Independent challenge

Spend 10 minutes per case on [[Incident workshop#Ticket 1|Ticket 1]], [[Incident workshop#Ticket 2|Ticket 2]]. Use the balance for the task below.

Mark the boot device and management endpoint on the diagram. Repeat with physical host power loss and identify every affected guest.

Choose a supporting check below if time permits. Save one artifact and the before/after observation. If you made temporary changes restore your sandbox after collecting evidence.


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

## 20 min · Check yourself

Revisit [[Retrieval deck#Card 1|card 1]], [[Retrieval deck#Card 2|card 2]], [[Retrieval deck#Card 3|card 3]]. For each, explain why a nearby alternative would fail.

- [ ] Spend up to seven minutes on [[Practice bank#Q1|Q1]], [[Practice bank#Q2|Q2]], [[Practice bank#Q3|Q3]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why can two busy guests slow each other down?

> [!success]- Reveal after answering
> They compete for physical resources. Check CPU ready time alongside demand before adding vCPUs.

What survives a vCenter outage?

> [!success]- Reveal after answering
> Running guests generally continue. Central inventory and new vCenter tasks become unavailable.


## 10 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

- [ ] Update [[Blueprint evidence map]] with the observed result, remaining gap and retest day.

## Finish

Return to [[W01D1 - Host and appliance|the lesson]] to update **done** and **revisit**. [[W01D2 - Placement and resource controls|Next session →]]
