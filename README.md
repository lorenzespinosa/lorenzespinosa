<div align="center">
  <img width="100%" alt="Lorenz Leslie Espinosa, AI Automation Engineer" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1c2333&height=200&section=header&text=Lorenz%20Leslie%20Espinosa&fontSize=42&fontColor=7aa2f7&fontAlignY=35&desc=AI%20Automation%20Engineer&descSize=17&descColor=8b949e&descAlignY=57" />
</div>

<p align="center"><strong>I connect the tools your team already uses, test the failure paths, and support the workflows after launch.</strong></p>

<p align="center">
  <a href="https://lorenzespinosa.com">lorenzespinosa.com</a> ·
  <a href="mailto:renzespinosa13@gmail.com?subject=Business%20systems%20integration">Email</a> ·
  <a href="https://www.linkedin.com/in/lorenz-leslie-espinosa/">LinkedIn</a>
</p>

<div align="center">
  <img alt="n8n" src="https://img.shields.io/badge/n8n-Workflow%20Automation-0d1117?style=flat-square&labelColor=0d1117&color=7aa2f7" />
  <img alt="API integrations" src="https://img.shields.io/badge/APIs-Integrations-0d1117?style=flat-square&labelColor=0d1117&color=7dcfff" />
  <img alt="Ongoing support" src="https://img.shields.io/badge/Support-After%20Launch-0d1117?style=flat-square&labelColor=0d1117&color=9ece6a" />
</div>

I build workflow automation and API integrations for small teams and larger organizations. When forms, inboxes and internal systems do not pass information cleanly, I map the handoff, build the integration with n8n, APIs and webhooks, test missing data and failed steps, and write down how to run it. The Missed Call Rescue example below shows one such handoff: a caller books online while a follow-up text is waiting, so the workflow has to cancel the text before it goes out.

My background in IT support and systems administration means I plan for access, infrastructure changes, troubleshooting and the people who will operate the workflow, not just a demo that runs once.

## Tools I wrote

Small, tested command line tools for teams that keep n8n workflows in version control.

- **[n8n-lint](https://github.com/lorenzespinosa/n8n-lint)**: checks n8n workflow files before import. 16 rules for schema problems, exposed credential strings and common mistakes. 284 tests, GitHub Action included.
- **[n8n-audit](https://github.com/lorenzespinosa/n8n-audit)**: scores each workflow 0 to 100 across five categories and writes a plain report in markdown, HTML or JSON. 103 tests, no runtime dependencies.
- **[n8n-diff](https://github.com/lorenzespinosa/n8n-diff)**: shows what really changed between two workflow exports and ignores export noise. 120 tests, no dependencies.
- **[n8n-antipatterns](https://github.com/lorenzespinosa/n8n-antipatterns)**: a catalog of 30 common n8n mistakes with the symptom, the fix and a public source for each.
- **[depsweep](https://github.com/lorenzespinosa/depsweep)**: upgrades in-range npm, pnpm and pip dependencies across many repos, runs each project's checks and puts a repo back when they fail. 196 tests.

## Example patterns

Example n8n workflows and code. They show an approach, not a finished system. Adapt and test them in your own environment before use.

- **[Missed Call Rescue](https://github.com/lorenzespinosa/missed-call-rescue)**: [Try the demo](https://lorenzespinosa.com/missed-call-rescue/). A caller books while a follow-up text is waiting. See why the workflow cancels it, then try the same call without a booking.
- **[n8n-error-handling-pattern](https://github.com/lorenzespinosa/n8n-error-handling-pattern)**: retry, fallback, dead-letter review and event logging.
- **[n8n-legal-ops-templates](https://github.com/lorenzespinosa/n8n-legal-ops-templates)**: intake, missed-call follow-up, billing sync and routing, plus a local test sandbox with a review step.
- **[airtable-automation-toolkit](https://github.com/lorenzespinosa/airtable-automation-toolkit)**: Python examples for Airtable staging, error queues, audit events and record sync.
- **[openphone-n8n-connector](https://github.com/lorenzespinosa/openphone-n8n-connector)**: OpenPhone events, contact sync and SMS drafts. Review consent and approval handling first.
- **[n8n-ai-agent-delegator](https://github.com/lorenzespinosa/n8n-ai-agent-delegator)**: request routing to specialist workflows. Approval points are placeholders you must build out.

Client work is confidential. The repositories above are my own tools and examples, not a client's systems, records or results.

## Work with me

[Email me](mailto:renzespinosa13@gmail.com?subject=Business%20systems%20integration) with the goal and the tools involved, or [connect on LinkedIn](https://www.linkedin.com/in/lorenz-leslie-espinosa/). Please leave out client names, records and confidential details in the first message. More at [lorenzespinosa.com](https://lorenzespinosa.com).

<p align="center"><sub>IT systems · n8n · APIs and webhooks · testing · documentation · ongoing support</sub></p>
