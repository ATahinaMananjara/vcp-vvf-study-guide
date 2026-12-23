---
course: VCP-VVF
session: 34
hours: 3
week: 7
day: 4
done: false
revisit: false
---
[[Study dashboard|Dashboard]] · [[Week 07 - Operations decisions|Week 7]]

# Storage performance

Week 7 · Day 4 · 3 hours · Objectives 4.3

> [!info] Lab setup
> VCF Operations / Logs or Orchestrator required for live practice. Use the scenario worksheet below if absent.

## 10 min · Recall and predict

From memory, revisit [[W07D3 - Cost allocation]], [[W07D1 - Reports and dashboards]], [[W06D2 - Centralized logs]]. Name the constraint that changed each answer. Then attempt the question below.

> [!goal] Exam target
> Match the workload complaint to latency, operation rate or throughput.

**Why can storage feel slow while moving lots of data?**

- [ ] Make a prediction in your own words. If you need a refresher, revisit [[W02D4 - iSCSI and multipathing|iSCSI and multipathing]].

## 30 min · Learn

### What the terms mean

An input/output operation (I/O) is a read or write request. IOPS counts these operations per second. Throughput measures the quantity of data transferred per second. Latency measures the time one request takes to complete.

### How it works

At 1,000 operations per second, 4 KiB per request transfers about 3.9 MiB each second. At 64 KiB per request the same operation rate transfers about 62.5 MiB each second. A KiB is 1,024 bytes and a MiB is 1,024 KiB.

Requests may wait in a queue before processing. More work in flight can increase throughput while each request takes longer. Follow the path from guest to datastore to storage network and physical devices to locate the delay.

### Where you use it

A database making small synchronous writes may be sensitive to each millisecond. A backup streaming large files may care more about sustained throughput. Choose the measurement that matches the complaint.

> [!question] Explain it back
> Cover the explanation. Answer the opening question using the example, then describe one change that would alter your answer.

### Apply it in vSphere

#### Storage operations

VCF Storage Operations connects capacity and performance to storage objects. Correlate vSAN latency with congestion, resync and workload demand.

#### Decision guide

- Latency measures time per request.

- IOPS measures operation rate.

- Throughput measures bytes per second.

- Large requests can raise throughput even when operation count is flat.

- Correlate with vSAN congestion and rebuild activity.

## 20 min · Reference diagram

Guest latency includes delays along the path. Frontend activity reflects client requests. Backend work can include parity, replication and resynchronization. A data point from the wrong object can produce an apparently convincing but incorrect explanation.

```mermaid
flowchart TD
    N0["Guest I/O"] --> N1["Virtual disk"] --> N2["vSAN object"] --> N3["Disk group or pool"]
    N4["Resync"] --> N5["Backend demand"] --> N6["Latency"]
```

Follow one arrow at a time. Explain whether it represents data flow, control or a dependency. Hide the reference and reproduce it on [[W07D4 - Storage performance.excalidraw|your drawing]]. Mark the first affected component if one connection fails.

**VVF 9 focus.** Use the named 9.x product for live administration. With base vSphere 8 use the worked dataset and record the result as simulated.

**Reading** · [Broadcom exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Monitoring vSAN Performance](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/vsan-deployment-administration-and-monitoring/vsan-monitoring-and-troubleshooting/monitor-virtual-san-performance.html) · [[Blueprint evidence map]]

## Continue

**[[W07D4 - Practice|Open today’s practice →]]** · [[W07D4 - Storage performance.excalidraw|Canvas]]

After practice, return here to mark **done** or **revisit** in Properties.
