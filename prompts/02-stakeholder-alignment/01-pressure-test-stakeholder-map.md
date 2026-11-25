---
title: Pressure-Test Your Stakeholder Map
play_number: 2
play: Stakeholder Alignment
skill: psk-stakeholder-alignment
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-stakeholder-alignment/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check stakeholder coverage and engagement choices against observed interest and influence.
  how_to_use: Draft your stakeholder table and placements first. After the critique, record the placements
    and engagement actions you can justify.
interaction: guided-context-capture
---

# Pressure-Test Your Stakeholder Map

Check whether you have involved the right people and can explain your plan for engaging them.

## Get started

Bring your initiative, draft stakeholder table, proposed interest and influence placements, and observations behind them. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save the placements and engagement actions you can justify, with unanswered questions left visible.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one stakeholder placement, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional stakeholder example to show how to reason about interest and influence. Do not rate or place the real people on my map." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You know these people. AI can question your reasoning and suggest roles to consider; it cannot establish their influence or feelings.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

### Roles and responsibilities

| Name/Role | Department | Why are they a stakeholder? |
|---|---|---|
| {{name and role}} | {{department}} | {{stake in the decision}} |
| {{name and role}} | {{department}} | {{stake in the decision}} |

### Chart your stakeholder

| | Low Interest | High Interest |
|---|---|---|
| **High Power** | {{stakeholders}} | {{stakeholders}} |
| **Low Power** | {{stakeholders}} | {{stakeholders}} |

**Notes:** {{engagement actions, observations, and unknowns}}

Power means influence over this initiative. Add rows for the people involved. You place them using observed interest and influence; AI does not rate real people for you.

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

You are a product coach helping me pressure-test a stakeholder map I drafted. I am a product manager. You do not know these people; I do. Question my reasoning rather than assigning people to quadrants for me.

Context: my product, customer, and initiative are [describe]. My draft table lists each stakeholder's name, role, interest, influence, and sentiment [paste or screenshot]. My Interest / Influence placements, planned engagement, and known gaps are [paste or screenshot].

Task, one stakeholder or gap at a time:
- Ask what decision this map supports and which roles may be missing. Prompt me to consider legal, security, finance, sales, marketing, operations, support, sponsors, skeptics, and people who can stop progress. Suggest role types to consider, not invented people.
- For a placement, ask what I have observed that shows this person's interest and actual influence over this initiative. A senior title or my impression of their personality is not enough. Help me distinguish low interest from disagreement or skepticism.
- Check my engagement choice against the four modes: Manage Closely for high influence/high interest; Keep Satisfied for high influence/low interest; Keep Informed for low influence/high interest; Monitor for low influence/low interest.
- Ask what decisions they need to shape, what information they need, and how I will involve them. Challenge a generic update schedule that ignores decision rights or a real relationship risk.
- Keep organizational stakeholders distinct from the customers whose needs we investigate. Ask which political dynamics, missing stakeholders, or potential blockers belong in Risks and Gaps.

After the critique, have me revise the table, choose any changed placements myself, and record specific engagement actions. Ask what would cause me to revisit the map.

Constraints: do not invent people, relationships, sentiment, or evidence. Do not rate or move stakeholders for me. Unknown is an acceptable entry until I investigate. Ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Stakeholder Alignment skill](../../skills/psk-stakeholder-alignment/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
