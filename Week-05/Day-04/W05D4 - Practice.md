[[W05D4 - Certificate trust|← Lesson]] · [[W05D4 - Certificate trust.excalidraw|Open canvas]] · [[Study dashboard|Dashboard]] · [[Week 05 - VVF deployment and management|Week plan]]

# Practice · Certificate trust

Week 5 · Day 4 · 40 minutes

## 25 min · Lab

> [!example] [[W05D4 - Certificate trust.excalidraw|Open the W05D4 Excalidraw canvas]]
> Trace each certificate chain to its root and label the issuer of the host certificate. Use this drawing for the lab below. [[Drawing notebook|All drawings]]

- [ ] Draw both chains. Identify which issuer signs a host certificate in each design. Inspect the browser certificate and list collectors that may need trust updated.

- [ ] Inspect the vCenter machine SSL certificate. Record expiry and matching DNS name. Plan replacement, trust distribution and adapter reconnection checks.

## 10 min · Check yourself

- [ ] Spend up to seven minutes on [[Practice bank#Q70|Q70]], [[Practice bank#Q71|Q71]], [[Practice bank#Q72|Q72]]. Explain each answer before revealing it.

- [ ] Use the remaining time for one check below. Additional checks are optional.

Why might a collector fail after renewal even with correct credentials?

> [!success]- Reveal after answering
> The issuer or pinned certificate may have changed. Verify the new chain before accepting trust.


## 5 min · Evidence

- [ ] Record your result. Mark anything you could only simulate.

Date ____ · Live / simulated ____ · Artifact ____ · Correction ____

## Finish

Return to [[W05D4 - Certificate trust|the lesson]] to update **done** and **revisit**. [[W05D5 - Host configuration and lifecycle|Next session →]]
