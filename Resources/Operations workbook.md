# Operations workbook

[[Study dashboard]] · Weeks 6–7 · All data is fictional. Use these records as a paper lab or import the CSV copies into a local analysis tool. Times are UTC. Treat the interval as inclusive.

## Inventory and collection

East uses P1. West uses P2. Both report to the same analytics cluster. At 10:20 the last successful sample from East was 10:00. West is current. Polling is every five minutes. Investigate P1, its group, certificate and site reachability. Document why four expected samples are absent. For the following independent exercise use the recovered historical export.

## Measurements

![[Measurements table]]

## Events

![[Events table]]

## Week 6 · Investigation sequence

1. Compare a single-node lab with an analytics primary, replica and data nodes. Mark collector placement and decide what survives a proxy outage versus a primary failure. For Logs compare a single node with a primary and workers behind a shared ingestion endpoint.
2. For each source record endpoint, account scope, transport, time and last event. Identify whether ingestion can be proven for esx03. Explain how forwarding differs from polling vCenter inventory.
3. Select app01. Place its first high CPU sample, first latency jump and backup event on a single timeline. Check db01 as a control.
4. In Explore Logs set 10:00–10:20, select the authentication source events, then filter raw messages for failure. Compare the result with extracted outcome equal to failure. Group by client, then account. Use the same criteria on paper if the appliance is unavailable.
5. Create a saved search and two widgets. Use event count by five-minute interval and count by client. Share with the sandbox viewer group only. Compare all-site and East-only visibility. Inspect raw events missing a parsed field.

> [!success]- Expected findings
> There is no esx03 event in this window. That alone cannot prove a forwarding outage. app01 crosses 80 percent and its latency rises at 10:05. The backup starts at 10:12. Five raw failures involve two users. Only four failures have parsed outcomes. East sees four raw failures. Check the missing field on the West event.

## Week 7 · Deliverables

1. Build a VM list view with maximum CPU and mean memory. Preview East, then West. Use a report template for the weekly export and a dashboard for exploration. Connect cluster → VM list → chart. Share with a reader and verify their permitted scope. Never send test reports to real recipients.
2. Model CPU strictly above 80 for three consecutive samples. Reset on a nonmatch. Set recovery at two consecutive samples below 70. Attach a recommendation and a group-specific effective policy. Explain why alert creation and successful delivery need separate checks.
3. Map departments using the owner table below. Charge three dollars per allocated vCPU-day for five days. Keep unassigned charges visible. Compare to 90 dollars in provider expenses.
4. Compare latency at matching times. Test whether db01 experienced the same jump. Convert 2,000 requests per second at 64 KiB to MiB/s. Explain which evidence would support a cluster-wide problem.
5. A discovery job found a web-to-database dependency yesterday. A host was rebuilt today. Design the next collection run, validate agent freshness, select an applicable compliance benchmark and record a control ID, timestamp, exception expiry and reassessment.

| VM | Cluster | Allocated vCPUs | Owner |
|---|---|---:|---|
| app01 | East | 2 | A |
| db01 | East | 4 | B |
| web02 | West | 2 | Unassigned |

> [!success]- Compare after submission
> East peaks are 94 and 45 percent. Mean memory values are 60 and 75 percent. app01 fires at 10:15. At 10:20 only one low sample exists. Another qualifying sample is needed to recover. Charges total 120 dollars including 30 unassigned. The large-request rate is 125 MiB/s. db01 remains near four milliseconds. Recollect compliance evidence after the rebuild.

## Where to work

Navigate by object and task since labels differ across builds. In Operations locate Integrations or Accounts for connection status, then the inventory object and its metrics. For authored content locate Views, Reports and Dashboards. For monitoring behavior inspect the definition and the effective policy for the object. In Logs inspect cluster health and Explore Logs. Record the observed menu name and product build. If you used only the data here record **simulated**.

[Cloud proxy data collection](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/fleet-management/collecting-data-with-cloud-proxies-in-vrealize-operations-cloud.html) · [Cost allocation](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/cost-and-capacity-management/business-management/overview-of-cost-drivers.html) · [Service discovery](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/workload-monitoring-and-observability/about-service-discovery.html)
