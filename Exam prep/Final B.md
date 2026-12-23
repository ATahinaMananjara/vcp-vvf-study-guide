# Final B · Six minutes

Choose one answer per scenario and explain why the closest alternative fails.

## 1

After a switch change, a VM reaches its gateway and the host remains manageable. Only live compute migration fails. Where should you begin?

A. Guest DNS settings  
B. The vMotion VMkernel service, VLAN and path to the destination  
C. The VM storage policy

## 2

A tenant can deploy a small worker from an approved image. A larger approved class needs 16 GB and only 8 GB remain in the namespace. What should change first?

A. The cluster certificate  
B. The user’s global role  
C. The requested size or available namespace quota

## 3

Supervisor deployment validation fails when a management appliance looks up the proposed endpoint by name. Access by address succeeds. Which check addresses the failure?

A. Query the configured DNS resolver from the management network.  
B. Increase the worker pool size.  
C. Change the vSAN mirror policy.

> [!success]- Reveal after all three decisions
> 2.4 · B. Guest, management and migration traffic can take different paths. The successful checks do not exercise the migration interface.
>
> 2.5 · C. The explicit shortfall is decisive. Login and image access already work.
>
> 4.1 · A. The failure occurs during name resolution. Neither workers nor object placement determine that result.

[[Exam readiness]]
