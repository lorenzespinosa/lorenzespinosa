# Lorenz Leslie Espinosa

**AI Automation Engineer** · Philippines · Remote

I build AI-powered workflows, connect business systems, and keep automations reliable after launch.

I started in IT support. When I hand over a workflow, I document how to spot a failed step, who should handle it and how to try again.

[Explore my work](https://lorenzespinosa.com/) · [Assess a workflow](https://lorenzespinosa.com/automation-assessment/) · [LinkedIn](https://www.linkedin.com/in/lorenz-leslie-espinosa)

**Three offline demos:** [Spot a missing order alert](https://github.com/lorenzespinosa/n8n-diff/tree/main/examples) · [Check a payments workflow](https://github.com/lorenzespinosa/n8n-audit/tree/main/examples) · [Decide when to stop retrying](https://github.com/lorenzespinosa/n8n-error-handling-pattern/tree/main/examples)

## A form comes in. When should it reach your CRM?

A form can land in a manager's review queue and still go straight into the customer database. I wanted to check that a workflow would actually wait for a decision.

I built a local n8n demo with fictional records, a simulated reviewer and a test CRM. Here's what the tests recorded:

| Scenario | Attempts to save | Records saved |
| :--- | ---: | ---: |
| No approval | 0 | 0 |
| Approved | 1 | 1 |
| Approved, simulated failure before saving, one deliberate retry | 2 | 1 |

[Read the walkthrough](https://github.com/lorenzespinosa/n8n-legal-ops-templates/blob/main/docs/case-study.md) · [Check the recorded results](https://github.com/lorenzespinosa/n8n-legal-ops-templates/blob/main/docs/evidence-summary.md#per-case-counted-results)

These examples use sample data. They do not show client systems or results.

## What I check before a change goes live

- **Will anyone notice if it fails?** In this [sample audit](https://github.com/lorenzespinosa/n8n-audit#sample-report), a payments workflow scores 80/100 but gets zero for error handling. That's where I'd start.
- **Who still gets notified?** This [sample order workflow comparison](https://github.com/lorenzespinosa/n8n-diff#example) shows that an edit removed a Slack alert. I'd check who gets the message now before switching it on.
- **What's in the file we're sharing?** [n8n-lint](https://github.com/lorenzespinosa/n8n-lint#sample-output) flags common mistakes in exported workflows before import.

## More examples

- [Airtable follow-up queue](https://github.com/lorenzespinosa/airtable-automation-toolkit): find records that still need attention.
- [Failure handling in n8n](https://github.com/lorenzespinosa/n8n-error-handling-pattern): compare a fallback with a handoff for review. Unlike the offline lab, the files in `workflows/` are for study only.
- [depsweep](https://github.com/lorenzespinosa/depsweep): preview dependency updates across projects before making changes.

I also contributed a [merged change to GSD Core](https://github.com/open-gsd/gsd-core/pull/4118) that asks whether a simpler solution would meet the same need.

## Working together

I build integrations with n8n, APIs and webhooks, and provide documentation and ongoing support. [Tell me about one step your team still does by hand](https://lorenzespinosa.com/#final-h). Please leave out client names, matter details and confidential information.
