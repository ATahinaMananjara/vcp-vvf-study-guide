# VCP-VVF Administrator study guide

Prepare for **VMware vSphere Foundation 9.0 Administrator (2V0-16.25)** with an eight-week Obsidian course. Study one hour a day, five days a week. The first lesson starts with a question about running Windows and Linux on a single physical server.

[First lesson](Lessons/W01D1%20-%20Host%20and%20appliance.md) · [Study dashboard](Study%20dashboard.md) · [Official exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Broadcom certification page](https://www.broadcom.com/support/education/vmware/certification/vcp-vvf-administrator)

## Open the course in Obsidian

1. Choose **Code → Download ZIP** on GitHub and extract the archive, or clone this repository.
2. Install [Obsidian](https://obsidian.md/download). Choose **Open folder as vault** and select the folder containing this README.
3. Enable **Settings → Core plugins → Bases** for editable progress. For live progress summaries and drawing labs, install **Dataview** and **Excalidraw** from Community plugins. See [Reading setup](Reading%20setup.md).
4. Open **Start Here**, then **Study dashboard**. Select the first unfinished lesson. Mark **done** in its properties when you finish. Mark **revisit** to queue a topic for another attempt.

Use a personal working copy. Progress, lab notes and answers are saved in Markdown files. Keep your working copy private if you record details about your environment.

## Drawing and reading

The [drawing notebook](Drawing%20notebook.md) links to 29 blank Excalidraw canvases. Open a lab’s canvas, draw from memory and use a second color to correct your diagram. The dashboard uses Dataview to summarize progress from the same checkboxes that Bases edits. Dataview JavaScript is unnecessary.

The vault requests light mode, Blue Topaz and a local reading snippet. Install **Blue Topaz** from Settings → Appearance → Themes and select it if needed. Optional plugins include **Style Settings** for theme controls, **Quiet Outline** for long notes and **Highlightr** for annotation. The repository contains no community plugin executables. Without community plugins, use the weekly links, the native Bases tracker and paper sketches.

## What you need

Basic familiarity with operating systems and IP networking helps. The course introduces virtualization and Kubernetes concepts before asking you to apply them. See Broadcom’s guide for the recommended candidate experience.

Use an isolated ESXi 8 and vCenter 8 lab for the core exercises. Some exercises need multiple hosts, vSAN, Supervisor or VCF Operations. If a component is unavailable, diagram the workflow, predict the outcome and label the exercise as simulated. The exam targets **VVF 9.0**. Review version-specific licensing and deployment in the [lab reference](Lab%20reference.md).

## How to study

During each of the 37 teaching sessions, spend five minutes predicting an outcome, 15 learning how it works, 25 practicing, ten explaining your answers and five recording evidence. Keep a diagram, observation or calculation. On a later attempt, change one assumption and explain whether your decision changes.

| Week | Focus | Decision to practice |
|---|---|---|
| 1 | Virtual machines and compute | What survives a host or management outage? |
| 2 | Networking and storage | Where does a packet or disk request go? |
| 3 | vSAN | Which placement survives a failure? |
| 4 | Supervisor and Kubernetes | What can a tenant provision? |
| 5 | VVF administration | Which identity, certificate or lifecycle setting matters? |
| 6 | Operations and Logs | Where did collection stop? |
| 7 | Monitoring and capacity | Which measurement supports the decision? |
| 8 | Automation and exam review | What should happen next in a mixed scenario? |

The [practice bank](Practice%20bank.md) contains 100 original short-answer scenarios with explanations. The last three sessions use 60 timed prompts and nine additional scenarios. Use the [readiness guide](Exam%20readiness.md) to identify gaps. These exercises are independent study materials. They do not reproduce the certification exam or predict a passing score.

## Sources and corrections

The curriculum follows the November 2026 edition of the [2V0-16.25 blueprint](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide). Check the linked guide for revisions before booking. The practice and retest routine draws inspiration from [Han Xiankai’s learning methodology](https://github.com/byoungd/up). The course uses original explanations and examples.

To suggest a correction, include the lesson, product version, relevant vendor documentation and expected behavior. Omit credentials, private hostnames and real exam questions.

## License

Copyright © 2026 ATahinaMananjara. The original educational content is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) for the complete terms.

You may share and adapt the material, including commercially, with appropriate credit, a license link and an indication of changes. Suggested attribution follows.

> [VCP-VVF Administrator study guide](https://github.com/ATahinaMananjara/vcp-vvf-study-guide) by ATahinaMananjara, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

External references and trademarks remain subject to their respective terms. This independent project is unaffiliated with Broadcom and VMware.
