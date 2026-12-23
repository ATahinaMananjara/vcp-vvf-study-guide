# Final A · Six minutes

Choose one answer per scenario and explain why the closest alternative fails.

## 1

A company moves six lightly used physical servers onto one ESXi host. Each application can still restart independently. Which risk has increased?

A. All guests must now use the same operating system.  
B. One physical failure can interrupt all six workloads.  
C. Each VM must now have a dedicated processor.

## 2

A VM hits exactly 2 GHz during each busy period. Its parent pool is unrestricted, the host has spare CPU and raising shares had no effect. Which setting should you inspect first?

A. VM CPU limit  
B. HA admission control  
C. VM anti-affinity

## 3

Six eligible hosts are grouped into three rack fault domains. The proposed RAID 6 policy needs six independent domains. What prevents placement even though space is plentiful?

A. Too few paths to each disk  
B. Insufficient compression  
C. Too few independent failure boundaries

> [!success]- Reveal after all three decisions
> 2.1 · B. Guest isolation preserves independent restarts but the hardware is shared. The guests can still choose different operating systems and share CPU time.
>
> 2.2 · A. A cap can bind even with idle capacity. Shares affect contention, HA protects failover capacity and anti-affinity governs placement.
>
> 2.3 · C. The three rack domains determine placement. Extra paths and compression cannot create independent locations.

[[Exam readiness]]
