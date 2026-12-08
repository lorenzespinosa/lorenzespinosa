<div align="center">
  <img width="100%" alt="Lorenz Leslie Espinosa, IT Systems and Automation Consultant" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1c2333&height=200&section=header&text=Lorenz%20Leslie%20Espinosa&fontSize=42&fontColor=7aa2f7&fontAlignY=35&desc=IT%20Systems%20and%20Automation%20Consultant&descSize=17&descColor=8b949e&descAlignY=57" />
</div>

<p align="center"><strong>I connect the tools your team already uses, test the failure paths, and support it after launch.</strong></p>

<p align="center">
  <a href="https://lorenzespinosa.com">lorenzespinosa.com</a> ·
  <a href="mailto:renzespinosa13@gmail.com?subject=Business%20systems%20integration">Email</a> ·
  <a href="https://www.linkedin.com/in/lorenz-leslie-espinosa/">LinkedIn</a>
</p>

<div align="center">
  <img alt="n8n" src="https://img.shields.io/badge/n8n-0d1117?style=flat-square&logo=n8n&logoColor=EA4B71" />
  <img alt="Airtable" src="https://img.shields.io/badge/Airtable-0d1117?style=flat-square&logo=airtable&logoColor=18BFFF" />
  <img alt="Model Context Protocol" src="https://img.shields.io/badge/MCP-0d1117?style=flat-square&logo=modelcontextprotocol&logoColor=white" />
  <img alt="Python" src="https://img.shields.io/badge/Python-0d1117?style=flat-square&logo=python&logoColor=FFD43B" />
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-0d1117?style=flat-square&logo=javascript&logoColor=F7DF1E" />
  <img alt="Linux" src="https://img.shields.io/badge/Linux-0d1117?style=flat-square&logo=linux&logoColor=FCC624" />
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-0d1117?style=flat-square&logo=githubactions&logoColor=2088FF" />
  <br />
  <img alt="Legal systems: Clio, Filevine, Lawmatics, Quo (OpenPhone)" src="https://img.shields.io/badge/Legal%20systems-Clio%20·%20Filevine%20·%20Lawmatics%20·%20Quo%20(OpenPhone)-0d1117?style=flat-square&labelColor=161b22&color=0d1117" />
</div>

I work with small teams and larger organizations. When forms, inboxes, CRMs and internal systems do not pass information cleanly, I map the handoff, build the integration with n8n, APIs and webhooks, test missing data and failed steps, and write down how to run it.

My background in IT support and systems administration means I plan for access, infrastructure changes, troubleshooting and the people who will operate the workflow, not just a demo that runs once.

## Now · December 2026

- **Agents with a human in the loop.** Moving agent workflows to n8n 3.x and putting approval steps on every tool call that writes to a CRM, case file or billing record. Reads run on their own; writes wait for a person.
- **MCP, read-only first.** Connecting agents to Airtable and Quo (formerly OpenPhone) through their MCP servers, starting with read access and adding writes only behind approval. Following the stateless 2026-07-28 spec.
- **Airtable as the staging buffer.** Lawmatics → Filevine → Clio handoffs land in Airtable first, with an error queue and an audit trail, so a failed sync is a row someone can fix, not lost data.
- **Self-hosted agents.** OpenClaw agents on a Linux VPS for internal Q&A and drafting, with masked credentials, scoped tools and a regular security audit.
- **Agent runs you can check.** Every run is logged with its inputs, tool calls and result, so a person can see what the agent did and why.

## Tools I wrote

Small, tested command line tools for teams that keep n8n workflows in version control.

- **[n8n-lint](https://github.com/lorenzespinosa/n8n-lint)**: checks n8n workflow files before import. 16 rules for schema problems, exposed credential strings and common mistakes. 284 tests, GitHub Action included.
- **[n8n-audit](https://github.com/lorenzespinosa/n8n-audit)**: scores each workflow 0 to 100 across five categories and writes a plain report in markdown, HTML or JSON. 100 tests, no runtime dependencies.
- **[n8n-diff](https://github.com/lorenzespinosa/n8n-diff)**: shows what really changed between two workflow exports and ignores export noise. 95 tests, no dependencies.
- **[n8n-antipatterns](https://github.com/lorenzespinosa/n8n-antipatterns)**: a catalog of 30 common n8n mistakes with the symptom, the fix and a public source for each.
- **[depsweep](https://github.com/lorenzespinosa/depsweep)**: upgrades in-range npm, pnpm and pip dependencies across many repos, runs each project's checks and puts a repo back when they fail. 196 tests.

## Example patterns

Example n8n workflows and code. They show an approach, not a finished system. Adapt and test them in your own environment before use.

- **[n8n-error-handling-pattern](https://github.com/lorenzespinosa/n8n-error-handling-pattern)**: retry, fallback, dead-letter review and event logging.
- **[n8n-legal-ops-templates](https://github.com/lorenzespinosa/n8n-legal-ops-templates)**: intake, missed-call follow-up, billing sync and routing, plus a local test sandbox with a review step.
- **[airtable-automation-toolkit](https://github.com/lorenzespinosa/airtable-automation-toolkit)**: Python examples for Airtable staging, error queues, audit events and record sync.
- **[openphone-n8n-connector](https://github.com/lorenzespinosa/openphone-n8n-connector)**: OpenPhone events, contact sync and SMS drafts. Review consent and approval handling first.
- **[n8n-ai-agent-delegator](https://github.com/lorenzespinosa/n8n-ai-agent-delegator)**: request routing to specialist workflows. Approval points are placeholders you must build out.

Client work is confidential. The repositories above are my own tools and examples, not a client's systems, records or results.

## Latest writing

<!-- POSTS:START -->
- [When AI belongs in a workflow](https://lorenzespinosa.com/blog/token-tax.html) · Jun 14, 2026
- [Structured data helps search. It doesn't guarantee AI citations.](https://lorenzespinosa.com/blog/geo-not-schema.html) · Jun 14, 2026
- [Which automations actually matter? Start with the failure mode](https://lorenzespinosa.com/blog/which-automations-mattered.html) · Jun 14, 2026
<!-- POSTS:END -->

<sub>Updated weekly from the [blog feed](https://lorenzespinosa.com/blog/feed.xml) by a GitHub Action.</sub>

## Work with me

[Email me](mailto:renzespinosa13@gmail.com?subject=Business%20systems%20integration) with the goal and the tools involved, or [connect on LinkedIn](https://www.linkedin.com/in/lorenz-leslie-espinosa/). Please leave out client names, records and confidential details in the first message. More at [lorenzespinosa.com](https://lorenzespinosa.com).

<p align="center"><sub>IT systems · n8n · AI agents with approvals · MCP · APIs and webhooks · testing · documentation</sub></p>
