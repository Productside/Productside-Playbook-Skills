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
interaction: guided-context-capture
---

# Review Your Product Outcome Canvas Before Go/No Go

Prepare a concise, defensible case for a leadership decision using your Product Outcome Canvas.

## Get started

Bring your draft canvas, supporting customer and business evidence, risk assessment, and the specific decision you need from leadership. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save your revised canvas, evidence gaps, and the decision and resources you will ask for.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one section of my case, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult leadership question based on my supplied canvas. Let me answer, then help me see where evidence or a decision is still missing." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Rehearsal is preparation, not approval. Leave unsupported figures, commitments, and customer claims visible as gaps.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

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

Summarize evidence you actually have. Label illustrative stories and unsupported claims; the canvas does not establish funding, dates, or leadership approval.

## Copy this prompt

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

**Interaction approach:** The copyable prompt includes library-added Guided, Expert (context dump), and Discovery (spitball) instructions. The underlying coaching prompt is preserved in the labeled section below.

```text
Guided context capture (library-added interaction instructions):

These three modes support different ways of learning and doing the work. Reuse the chosen mode and supplied context; do not restart intake on every turn.

1. **Offer the right way to work.** Guided coaches the user through the process one step at a time, so they complete the work and learn the method, including steps they missed or forgot. Expert accepts a context dump, draft, or artifacts from an experienced user and gets on with the requested result; guidance is available on any step. Discovery synthesizes missing context provisionally and quickly sketches the outcomes sought, using just enough guidance to simulate a useful walkthrough. Default to Guided when context is missing and no mode was chosen. With sufficient context, proceed directly unless the user chose Guided to learn. For Guided, state the output, approximate remaining question count, and where the user decides. For a simple Blueprint navigator request, help first without a mandatory intake.
2. **Use what is already supplied.** Treat the request, notes, attachments, prior artifacts, and earlier decisions as context already given. Do not ask for it again. In Expert mode, briefly show Known / Assumed / Missing / Conflicting with source credit, distinguishing reported claims from verified evidence. If context is sufficient, produce the requested result without a questionnaire or extra confirmation. Ask only about gaps that would materially change it. If the user asks for help on a step, coach that step and then resume Expert mode without restarting.
3. **Coach, one question at a time.** In Guided mode, explain the current step and why it matters, then use an honest progress label such as Context Q2/5, one bolded question, three context-relevant numbered best-guess recommendations, option 4 Other (specify), and an input hint allowing multiple selections or free text. Explain the reasoning behind recommendations so the user learns; they are possibilities to consider, accept, adjust, or reject, not presumed facts or the user's answer. Adapt them to the Play, domain, and prior answers; use research only where appropriate and available. For facts only the user can supply, ask openly without suggested answers and explain why.
4. **Synthesize just enough in Discovery.** Do not demand a complete brief. Use the available context to synthesize what is missing, label inferred details inline, and quickly provide a provisional sketch or simulated skill walkthrough. Ask one question only when it would materially improve that sketch; otherwise proceed. Where a Play needs real research, a team session, or an unavailable draft, illustrate the method with clearly labeled synthesized assumptions rather than claim the real activity occurred. Keep simulated outcomes separate from actual findings, commitments, and decisions. Context-relevant suggestions in every mode remain open to correction.
5. **Handle interruptions and switches.** Answer a meta question, restate progress and any pending question, then wait. Honor corrections and switch modes immediately. Accept context dump as Expert and spitball or best guess as Discovery, not extra modes. Stop when asked; on resume, recap captured context, open gaps, and the next step. A request for guidance on one step in Expert mode is not a request to restart the whole process in Guided mode.
6. **Finish visibly in every mode.** Summarize what was supplied, what was synthesized or inferred, what remains unknown or disputed, and whether the work is ready for a decision. In Guided mode, confirm the captured context before generating an artifact when the Play calls for one. Expert delivers the requested work using sufficient supplied context; Discovery delivers a fast provisional sketch with just enough walkthrough to make it useful. If anything was inferred, end with Assumptions to Validate ranked by decision impact.
7. **Hand the decision back.** When there is a real choice, show a numbered decision ladder: the option the evidence favors first, labeled (Recommended), then distinct alternatives with a one-sentence tradeoff, then Other. Allow combinations where sensible. If evidence does not favor an option, say so. Do not turn a factual question into invented choices. The user decides.

Guided teaches while completing the work. Expert moves experienced users from context to result and offers coaching on demand. Discovery fills gaps provisionally to sketch and simulate, not to claim customer research, team agreement, test results, or approval. These are interaction modes, distinct from the Blueprint phases; real evidence and decisions remain with people.

Play coaching prompt:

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

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Product Outcome Canvas skill](../../skills/psk-product-outcome-canvas/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
