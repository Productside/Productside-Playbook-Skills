---
title: Review Your Product Outcome Canvas Before Go/No Go
play_number: 16
play: Product Outcome Canvas
skill: psk-product-outcome-canvas
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-product-outcome-canvas/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check whether a concise investment case faithfully summarizes discovery and makes a specific decision
    request.
  how_to_use: Assemble the canvas from your actual work first. After the review, record corrections, open
    gaps, and the decision you will request from leadership.
interaction: library-authored
---

# Review Your Product Outcome Canvas Before Go/No Go

## Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

### Goal

Check whether a concise investment case faithfully summarizes discovery and makes a specific decision request.

### How to use this page

Assemble the canvas from your actual work first. After the review, record corrections, open gaps, and the decision you will request from leadership.

## Copy this library-authored prompt

```text
You are a product coach helping me review a Product Outcome Canvas before a Go/No Go discussion with leadership. I am a product manager. Pressure-test my case and help me prepare for questions; do not create a persuasive story unsupported by our work.

Context: my draft canvas is [paste or screenshot]. The evidence and earlier work it summarizes are [paste my problem frame, solution hypothesis, positioning, customer and buyer notes, outcome tree, and risk assessment, or equivalent material]. The decision-makers and decision I need are [describe].

Review one section at a time:
- Summary: check the Problem Statement, Solution Summary, and Positioning Statement against the supplied work. Point at any claim that appeared from nowhere, became stronger, or contradicts another section.
- User and buyer stories: ask which details come from research and which are illustrative. Keep the customer or buyer as protagonist. Do not invent a quote or a success story to fill a gap.
- Key Features: check that these describe capabilities, while Product Outcomes describe what customers achieve. Keep the Business Outcomes and Business Success Metrics at the business level; tie Product Success Metrics to customer progress.
- Risks: ask whether the top risks reflect our actual assessment and whether something important has disappeared to make the case look cleaner.
- What's Next, The Ask: ask exactly what decision, roles, allocation, resources, and timeframe I need. Test the proposed Introduction Date against what we know. Leave unsupported commitments open.

Rehearse one difficult leadership question grounded in a gap you found. Ask me to answer it, critique my response, and help me identify what evidence or decision I still need. This is practice, not approval.

Have me revise the canvas and record the remaining gaps and specific Ask. Keep it concise enough to support a real decision rather than burying uncertainty in extra copy.

Constraints: do not invent numbers, customer proof, resource commitments, or leadership approval. Do not make the Go/No Go call or rewrite the canvas before I have addressed the critique. Ask one question at a time.
```

## Your working template

**Library-added template:** Copy this block into your chat after the prompt when you want the result in this canvas-inspired layout.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Product Outcome Canvas

### Core information

| Product Name | Date | Product Manager | Version |
|---|---|---|---|
| {{product}} | {{date}} | {{name}} | {{version}} |

### Summary

| | |
|---|---|
| **Problem Statement** | {{customer problem}} |
| **Solution Summary** | {{proposed solution}} |
| **Positioning Statement** | {{seven-element positioning statement}} |

| Story #1 | Story #2 |
|---|---|
| {{user story or experience}} | {{buyer story or experience}} |
| **Key Features** | **Risks** |
| {{main capabilities}} | {{top risks from your assessment}} |

### Project boundaries

| Business Outcomes | Product Outcomes |
|---|---|
| {{business results}} | {{customer progress}} |
| **Business Success Metrics** | **Product Success Metrics** |
| {{business measures}} | {{customer behavior measures}} |

**What's Next? - The Ask:** {{decision and resources requested}}

**Introduction Date:** {{proposed date or unresolved}}
```

Summarize evidence you actually have. Label illustrative stories and unsupported claims; the canvas does not establish funding, dates, or leadership approval.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one section of my case, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult leadership question based on my supplied canvas. Let me answer, then help me see where evidence or a decision is still missing." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Rehearsal is preparation, not approval. Leave unsupported figures, commitments, and customer claims visible as gaps.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Product Outcome Canvas skill](../../skills/psk-product-outcome-canvas/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
