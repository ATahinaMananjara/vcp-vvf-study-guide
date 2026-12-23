# VCP-VVF Administrator study guide

Prepare for **VMware vSphere Foundation 9.0 Administrator (2V0-16.25)** with an eight-week Obsidian course. Study five days per week for **123 hours** across 37 three-hour study sessions and three four-hour exam sessions. The first lesson starts with a question about running Windows and Linux on a single physical server.

[First lesson](Week-01/Day-01/W01D1%20-%20Host%20and%20appliance.md) · [Study dashboard](Study%20dashboard.md) · [Official exam guide](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide) · [Broadcom certification page](https://www.broadcom.com/support/education/vmware/certification/vcp-vvf-administrator)

## Open the course in Obsidian

1. Choose **Code → Download ZIP** on GitHub and extract the archive, or clone this repository.
2. For the full setup, close the vault and run `python setup_obsidian.py` in the extracted folder with Python 3.9 or newer. Use `python3` on macOS or Linux. For manual setup see [Reading setup](Resources/Reading%20setup.md).
3. Install [Obsidian](https://obsidian.md/download) 1.13 or later. Choose **Open folder as vault** and select the folder containing this README. Review the community plugin prompt and enable **Settings → Core plugins → Bases** for editable progress.
4. Open **Start Here**, then **Study dashboard**. Select the first unfinished lesson. Mark **done** in its properties when you finish. Mark **revisit** to queue a topic for another attempt.

Use a personal working copy. Progress, lab notes and answers are saved in Markdown files. Keep your working copy private if you record details about your environment.

## Browse by week

Each day contains the topic lesson, a separate practice note and an Excalidraw canvas. In Obsidian, update **done** and **revisit** on the lesson only. On GitHub, use the links below to open each day’s files.

| Week | Day 1 | Day 2 | Day 3 | Day 4 | Day 5 |
|---|---|---|---|---|---|
| [Week 01 - Virtualization and compute](Week-01/Week%2001%20-%20Virtualization%20and%20compute.md) | [Host and appliance](Week-01/Day-01/) | [Placement and resource controls](Week-01/Day-02/) | [Choose VM hardware](Week-01/Day-03/) | [Guest operations and recovery](Week-01/Day-04/) | [Templates and encryption](Week-01/Day-05/) |
| [Week 02 - Networking and storage](Week-02/Week%2002%20-%20Networking%20and%20storage.md) | [Packet path and security](Week-02/Day-01/) | [VMkernel and switching](Week-02/Day-02/) | [VMFS and datastore growth](Week-02/Day-03/) | [iSCSI and multipathing](Week-02/Day-04/) | [Policy decisions](Week-02/Day-05/) |
| [Week 03 - vSAN engineering](Week-03/Week%2003%20-%20vSAN%20engineering.md) | [Build a vSAN cluster](Week-03/Day-01/) | [Quorum and rack failures](Week-03/Day-02/) | [Mirrors and parity](Week-03/Day-03/) | [Maintenance and resync](Week-03/Day-04/) | [Efficiency and capacity](Week-03/Day-05/) |
| [Week 04 - Supervisor and Kubernetes](Week-04/Week%2004%20-%20Supervisor%20and%20Kubernetes.md) | [Supervisor and VKS](Week-04/Day-01/) | [Supervisor network design](Week-04/Day-02/) | [Namespace access](Week-04/Day-03/) | [Supervisor readiness](Week-04/Day-04/) | [VKS and VM Service](Week-04/Day-05/) |
| [Week 05 - VVF deployment and management](Week-05/Week%2005%20-%20VVF%20deployment%20and%20management.md) | [VVF deployment](Week-05/Day-01/) | [Identity and authorization](Week-05/Day-02/) | [Licensing and appliance protection](Week-05/Day-03/) | [Certificate trust](Week-05/Day-04/) | [Host configuration and lifecycle](Week-05/Day-05/) |
| [Week 06 - Operations and Logs](Week-06/Week%2006%20-%20Operations%20and%20Logs.md) | [Analytics architecture](Week-06/Day-01/) | [Centralized logs](Week-06/Day-02/) | [Correlate metrics and logs](Week-06/Day-03/) | [Explore Logs](Week-06/Day-04/) | [Content packs and dashboards](Week-06/Day-05/) |
| [Week 07 - Operations decisions](Week-07/Week%2007%20-%20Operations%20decisions.md) | [Reports and dashboards](Week-07/Day-01/) | [Policies and thresholds](Week-07/Day-02/) | [Cost allocation](Week-07/Day-03/) | [Storage performance](Week-07/Day-04/) | [Guest visibility and compliance](Week-07/Day-05/) |
| [Week 08 - Integration and exam practice](Week-08/Week%2008%20-%20Integration%20and%20exam%20practice.md) | [Automation and migration](Week-08/Day-01/) | [Tenant and monitoring capstone](Week-08/Day-02/) | [Review 1 to 20](Week-08/Day-03/) | [Review 21 to 40](Week-08/Day-04/) | [Review 41 to 60](Week-08/Day-05/) |

## Drawing and reading

The [drawing notebook](Resources/Drawing%20notebook.md) links to 40 blank Excalidraw canvases. Open a lab’s canvas, draw from memory and use a second color to correct your diagram. The dashboard uses Dataview to summarize progress from the same checkboxes that Bases edits. Dataview JavaScript is unnecessary.

The shared settings select light mode, Blue Topaz, 17 px text, the ribbon and the course reading snippet. The [installer](setup_obsidian.py) downloads Blue Topaz, Excalidraw, Dataview, Style Settings, Quiet Outline and Highlightr directly from their maintainers. It checks SHA-256 hashes against the [package list](obsidian-packages.json) and skips existing installation folders. Without community plugins, use the weekly links, the native Bases tracker and paper sketches.

## What you need

Basic familiarity with operating systems and IP networking helps. The course introduces virtualization and Kubernetes concepts before asking you to apply them. See Broadcom’s guide for the recommended candidate experience.

Use an isolated ESXi 8 and vCenter 8 lab for the core exercises. Some exercises need multiple hosts, vSAN, Supervisor or VCF Operations. If a component is unavailable, diagram the workflow, predict the outcome and label the exercise as simulated. The exam targets **VVF 9.0**. Review version-specific licensing and deployment in the [lab reference](Resources/Lab%20reference.md).

## How to study

Each teaching day combines 10 minutes of retrieval, 30 of fundamentals, 20 of diagram work, 60 of guided practice, 30 of independent application, 20 of questions and 10 of evidence tracking. Use the supplied cases when the relevant services are unavailable. Label simulated results separately from live administration.

[Detailed blueprint map](Resources/Blueprint%20evidence%20map.md) · [Infrastructure fieldwork](Resources/Infrastructure%20fieldwork.md) · [Kubernetes workshop](Resources/Kubernetes%20workshop.md) · [VVF 9 workbook](Resources/VVF%209%20field%20workbook.md) · [Operations dataset lab](Resources/Operations%20workbook.md)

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

The [practice bank](Exam%20prep/Practice%20bank.md) contains 100 original short-answer scenarios with explanations. The [incident workshop](Exam%20prep/Incident%20workshop.md) adds 50 cases with four linked decisions each. The last three days each include a 60-item, 135-minute practice exam with a break and structured corrections. Download the repository and open [Exam room.html](Exam%20prep/Exam%20room.html) locally for automatic scoring by objective. The forms share concept groups. Markdown versions, 60 short-answer retests and nine additional scenarios are included. Use [the recall deck](Exam%20prep/Retrieval%20deck.md) or import the [240-card Anki file](Exam%20prep/VVF%20recall.tsv). Use the [readiness guide](Exam%20prep/Exam%20readiness.md) to identify gaps. These exercises are independent study materials. They do not reproduce the certification exam or predict a passing score.

## Sources and corrections

The curriculum follows the November 2026 edition of the [2V0-16.25 blueprint](https://docs.broadcom.com/docs/vmware-vsphere-foundation-administrator-exam-guide). Check the linked guide for revisions before booking. The practice and retest routine draws inspiration from [Han Xiankai’s learning methodology](https://github.com/byoungd/up). The course uses original explanations and examples.

To suggest a correction, include the lesson, product version, relevant vendor documentation and expected behavior. Omit credentials, private hostnames and real exam questions.

## License

Copyright © 2026 ATahinaMananjara. The original educational content is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) for the complete terms.

You may share and adapt the material, including commercially, with appropriate credit, a license link and an indication of changes. Suggested attribution follows.

> [VCP-VVF Administrator study guide](https://github.com/ATahinaMananjara/vcp-vvf-study-guide) by ATahinaMananjara, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

External references and trademarks remain subject to their respective terms. This independent project is unaffiliated with Broadcom and VMware.
