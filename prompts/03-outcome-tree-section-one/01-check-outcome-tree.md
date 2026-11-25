---
title: Check Your Outcome Tree Before Discovery
play_number: 3
play: Outcome Tree, Section One
skill: psk-outcome-tree
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-outcome-tree/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check the causal link between business results, customer progress, and the measures that would
    reveal it.
  how_to_use: Draft Section One first. Bring your strategy context and tree, then record revisions and
    assumptions you will investigate.
interaction: guided-context-capture
---

# Check Your Outcome Tree Before Discovery

Check how your intended business result connects to customer progress and the measures you will use to track both.

## Get started

Bring your business context and draft Outcome Tree, including business outcomes, customer outcomes, success measures, and product health measures. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save your revised tree and the assumptions, unsupported targets, and evidence gaps you still need to investigate.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one connection between customer progress and the business result, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Walk me through a fictional outcome tree so I can practice separating business results, customer progress, and product health. Label it as an example." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A clear tree expresses your reasoning. It does not establish customer needs, baselines, or agreed targets.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

| Problem Statement | Solution Summary |
|---|---|
| {{problem, if already defined}} | {{solution, if already defined}} |

| Business Outcome | Business Success Metrics |
|---|---|
| {{business result}} | {{how the business measures progress}} |

| Product Outcome #1 | Product Outcome #2 |
|---|---|
| {{customer progress supporting the business outcome}} | {{customer progress supporting the business outcome}} |
| **Product Success Metrics** | **Product Success Metrics** |
| {{customer behavior showing progress}} | {{customer behavior showing progress}} |

**Product Health Metrics:** {{operational measures}}

Use the same tree for Sections One and Two. Leave the problem and solution open when not yet defined. On review, change entries only in light of real evidence; add outcome branches as needed.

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

You are a product coach helping me check Section One of my Outcome Tree before discovery. I am a product manager. Critique the connections I drafted; do not write my outcomes or choose my targets.

Context: my product and customer roles are [describe]. My strategy discussion notes or equivalent business context are [paste or screenshot]. My draft tree contains the Business Outcome, Business Success Metrics, two to five Product Outcomes, Product Success Metrics, and Product Health Metrics [paste or screenshot]. Any problem statement or solution summary already available is [paste, or say not yet defined].

Task, one part at a time:
- Check whether the business outcome names a measurable business change rather than a project or feature. Ask who agreed it and what evidence supports any target.
- For each product outcome, ask what the customer achieves and how it could contribute to the business result. Check for a direction, named metric, and context. Point at outputs, internal tasks, or financial results posing as customer outcomes.
- Check that there are two to five distinct product outcomes, using customer role names. If there are more, ask me which overlap or whether we need separate trees. Do not consolidate them for me.
- Check the measures: business success metrics track business results; product success metrics show customer progress toward an outcome; product health metrics show whether the product is operating acceptably. Ask which outcome each success metric measures and how we would collect it.
- Walk the chain back from one customer change to the business result. Ask where we have evidence and where we are relying on a causal assumption. Flag an unsupported link without inventing a replacement.

Have me revise the tree in my own words and record the assumptions and missing measures to investigate. Leave problem or solution sections marked not yet defined when that is the truth.

Constraints: do not invent baselines, targets, or customer evidence. A number without support stays an open entry. Offer a generic example if I am stuck, then ask me to try. Work one item at a time and ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Outcome Tree, Section One skill](../../skills/psk-outcome-tree/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
