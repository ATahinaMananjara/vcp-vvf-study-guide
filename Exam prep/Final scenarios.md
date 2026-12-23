# Final C · Six minutes

Choose one answer per scenario and explain why the closest alternative fails.

## 1

An administrator is preparing a VVF 9 deployment and has a working vSphere 8 license key. Which licensing path should the plan use?

A. Paste the existing key into the new host.  
B. Restore the old appliance’s license inventory to convert the key.  
C. Use VCF Operations and the Business Services Console subscription workflow.

## 2

An alert is visible in Operations and its symptoms are active. Only the email is missing. Which check comes first?

A. Inspect the notification rule and outbound connection.  
B. Lower the symptom threshold.  
C. Reinstall the vCenter adapter.

## 3

An automated workflow created a VM, then timed out before confirming its owner tag. The requester retries. Which action minimizes duplicate resources?

A. Run the full clone workflow again immediately.  
B. Look up the original request and VM, then apply only missing steps.  
C. Increase the namespace quota.

> [!success]- Reveal after all three decisions
> 4.2 · C. VVF 9 uses subscription license files. Restoring configuration cannot convert an older key.
>
> 4.3 · A. Detection already succeeded. Check whether the alert matches the routing rule and whether delivery works.
>
> 4.4 · B. A timeout leaves the outcome uncertain. Verify what exists before repeating a creation step.

[[Exam readiness]]
