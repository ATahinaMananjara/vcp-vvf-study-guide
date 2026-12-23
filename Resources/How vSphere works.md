# How vSphere works

[[Start Here]] · [[Study dashboard]]

Pick a question to revisit its explanation. Follow the weeks in order for a first pass.

## Week 1 · Virtual machines

- [[W01D1 - Host and appliance|What is a hypervisor and how does ESXi run two operating systems?]]

- [[W01D2 - Placement and resource controls|Payroll and the website both get busy at noon. Who gets the CPU?]]

- [[W01D3 - Choose VM hardware|What hardware does a VM actually need?]]

- [[W01D4 - Guest operations and recovery|What happens when you press Shut Down or take a snapshot?]]

- [[W01D5 - Templates and encryption|How can two offices deploy the same trusted server?]]

## Week 2 · Networks and storage

- [[W02D1 - Packet path and security|How does a request leave the website VM?]]

- [[W02D2 - VMkernel and switching|Why can a VM reach the network while migration fails?]]

- [[W02D3 - VMFS and datastore growth|Where does a virtual disk live?]]

- [[W02D4 - iSCSI and multipathing|Why does one disk appear on several paths?]]

- [[W02D5 - Policy decisions|How do you choose storage for a critical database?]]

## Week 3 · Shared storage and resilience

- [[W03D1 - Build a vSAN cluster|How can local disks become shared storage?]]

- [[W03D2 - Quorum and rack failures|Why would a healthy disk refuse a write?]]

- [[W03D3 - Mirrors and parity|How much capacity does resilience cost?]]

- [[W03D4 - Maintenance and resync|How can you take a storage host offline safely?]]

- [[W03D5 - Efficiency and capacity|How long until the cluster fills up?]]

## Week 4 · Kubernetes

- [[W04D1 - Supervisor and VKS|Why would a team need Kubernetes if it already has VMs?]]

- [[W04D2 - Supervisor network design|Why can the nodes respond while the API is unreachable?]]

- [[W04D3 - Namespace access|How do two teams share infrastructure without sharing everything?]]

- [[W04D4 - Supervisor readiness|What does enabling Supervisor actually create?]]

- [[W04D5 - VKS and VM Service|Should the team request a VM or an entire cluster?]]

## Week 5 · Managing the platform

- [[W05D1 - VVF deployment|Why deploy several products for one environment?]]

- [[W05D2 - Identity and authorization|Why can someone sign in but still fail to start a VM?]]

- [[W05D3 - Licensing and appliance protection|How do you restore the system that manages the other systems?]]

- [[W05D4 - Certificate trust|How does a collector know it reached the real server?]]

- [[W05D5 - Host configuration and lifecycle|How do you keep ten hosts consistent?]]

## Week 6 · Monitoring and logs

- [[W06D1 - Analytics architecture|How does a dashboard know what happened at another site?]]

- [[W06D2 - Centralized logs|What is a log and why send it elsewhere?]]

- [[W06D3 - Correlate metrics and logs|What evidence explains a slow website?]]

- [[W06D4 - Explore Logs|How do you find a handful of events in thousands of messages?]]

- [[W06D5 - Content packs and dashboards|How do you turn a useful search into a shared tool?]]

## Week 7 · Operations decisions

- [[W07D1 - Reports and dashboards|When should you build a report instead of a dashboard?]]

- [[W07D2 - Policies and thresholds|How does a measurement turn into an alert?]]

- [[W07D3 - Cost allocation|Who pays for a VM that sits idle?]]

- [[W07D4 - Storage performance|Why can storage feel slow while moving lots of data?]]

- [[W07D5 - Guest visibility and compliance|Can a healthy VM still host a broken service?]]

## Week 8 · Putting it together

- [[W08D1 - Automation and migration|How do you move a running workload without losing its state?]]

- [[W08D2 - Tenant and monitoring capstone|Why can a provisioning request fail while monitoring shows nothing?]]
