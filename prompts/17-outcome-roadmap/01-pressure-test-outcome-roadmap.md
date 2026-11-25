---
title: Pressure-Test Your Outcome-Based Roadmap
play_number: 17
play: Outcome-Based Roadmap & Release Plan
skill: psk-outcome-roadmap
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-outcome-roadmap/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check whether confidence horizons, customer outcomes, outputs, and ongoing discovery tell a defensible
    story.
  how_to_use: Bring your draft roadmap and release plan with the evidence behind them. Record the revisions
    and horizon choices you can justify.
interaction: guided-context-capture
---

# Pressure-Test Your Outcome-Based Roadmap

Check whether your roadmap reflects customer outcomes and what you actually know about achieving them.

## Get started

Bring your outcome tree, draft roadmap and release plan, and evidence behind your confidence in each item. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save the customer outcomes, horizon choices, and release-plan revisions you can justify.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain why one outcome belongs in Now, Next, or Later, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional example to show how evidence affects Now, Next, and Later. Help me apply the reasoning without placing my real items or promising dates." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The roadmap shows customer outcomes and confidence. The release plan describes outputs; dates and team commitments need real agreement.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

**Business Outcomes:** {{business results this roadmap supports}}

### Roadmap

| NOW | NEXT | LATER |
|---|---|---|
| **Product Outcomes to Pursue** | **Product Outcomes to Validate** | **Product Outcome Hypotheses** |
| {{customer outcomes backed by validation}} | {{outcomes needing validation}} | {{outcome hypotheses needing research}} |

### Release plan

| NOW | NEXT | LATER |
|---|---|---|
| **Outputs to Develop** | **Output Concepts to Validate** | **Assumptions to Research** |
| {{outputs supporting Roadmap NOW}} | {{concepts needing tests}} | {{assumptions to move LATER to NEXT}} |
| **Tiny Acts of Discovery** | **Assumptions to Validate** | |
| {{small tests before release}} | {{assumptions to move NEXT to NOW}} | |

Keep customer outcomes on the roadmap and outputs in the release plan. You choose the horizons from evidence; the canvas does not create dates or team commitments.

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

You are a product coach helping me pressure-test an outcome-based roadmap and release plan I drafted. I am a product manager. Challenge the reasoning behind my choices; do not place items, pick dates, or make commitments for me.

Context: my business outcome and outcome tree are [paste or screenshot]. My draft roadmap and release plan are [paste or screenshot]. The evidence behind our confidence in these items is [paste].

Task, one horizon at a time:
- Check that the Roadmap describes customer outcomes, not features. Ask what progress each customer role will make and how it supports the business outcome. Keep revenue goals in the business layer.
- Ask why an item belongs in Now, Next, or Later. Now should reflect high confidence backed by validation; Next contains work being validated; Later holds lower-confidence outcome hypotheses. Point out mismatches between evidence and claimed confidence, then let me choose whether to move or revise the item.
- Check the Release Plan uses output language: what the team will develop now and which output concepts it will validate next. Ask which customer outcome each output serves. Flag an output with no connection.
- Look for Tiny Acts of Discovery happening alongside current work, assumptions ready to validate next, and open questions to research later. Ask what each activity could teach us and which roadmap decision it could change.
- Ask what evidence would let an item graduate to a nearer horizon, or cause us to revise or retire it. Keep the roadmap living rather than disguising uncertain work as a dated promise.

After the critique, have me revise the outcome wording, output links, discovery activities, and horizon placements I choose to change. Record the remaining assumptions and when we will review the evidence again.

Constraints: do not invent validation, customer value, dates, or team commitments. Do not replace customer outcomes with financial goals or make prioritization decisions for me. If I am stuck, illustrate the distinction with a generic example, then have me revise my own item. Ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Outcome-Based Roadmap & Release Plan skill](../../skills/psk-outcome-roadmap/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
