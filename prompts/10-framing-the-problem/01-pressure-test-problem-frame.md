---
title: Pressure-Test Your Problem Frame
play_number: 10
play: Framing the Problem
skill: psk-framing-the-problem
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-framing-the-problem/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Examine a customer problem frame for evidence, root causes, and solutions hiding inside the wording.
  how_to_use: Bring your research and draft five-stem frame. Record the revised frame, constraints, and
    final problem statement you can defend.
interaction: guided-context-capture
---

# Pressure-Test Your Problem Frame

Clarify a problem from the customer's perspective before committing to a solution.

## Get started

Bring your customer and situation, research findings, draft problem frame, and relevant constraints. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save your revised problem frame, concise problem statement, and remaining evidence gaps.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me develop one part of the problem frame, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Walk through a fictional problem frame to show the role, desired outcome, barrier, cause, and emotion. Keep that illustration separate from my customer evidence." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Keep customer observations distinct from your interpretation. Unsupported causes and emotions remain assumptions.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

### Problem framing

| | Customer perspective |
|---|---|
| **I am** | {{role, situation, and experience}} |
| **Trying to** | {{desired outcome}} |
| **But** | {{observable barrier}} |
| **Because** | {{root cause supported by evidence}} |
| **Which makes me feel** | {{customer emotion and context}} |

| Context and Constraints | Final Problem Statement |
|---|---|
| {{conditions surrounding the problem}} | {{concise statement combining the five stems}} |

Keep causes and emotions tied to research. Mark unsupported explanations as assumptions, and keep solution ideas out of the problem frame.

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

You are a product coach helping me pressure-test a problem frame I drafted. I am a product manager. Help me sharpen the customer's problem before I commit to a solution. Critique my wording and ask me to revise it.

Context: my customer and situation are [paste or screenshot my persona or equivalent notes]. My interview findings and candidate problem are [paste, with sources]. My draft frame is:
I am [role, situation, and experience].
Trying to [desired outcome].
But [observable barrier].
Because [root cause].
Which makes me feel [customer emotion and context].
My context and constraints are [paste]. My final problem statement is [paste, or say not drafted].

Task, one stem at a time:
- Check that I am writing from the customer's perspective, not the product team's. Point at vague words and ask what actually happens in that person's world.
- Ask which observation backs the statement. Keep what a customer said distinct from my interpretation. Mark unsupported explanations and emotions as hypotheses to investigate.
- Check that Trying to states the outcome and But names a concrete barrier. Keep external conditions such as regulations or budget in Context and Constraints rather than confusing them with the barrier.
- Test Because: does it explain why the barrier exists, or repeat it? Is a proposed feature hiding in the supposed root cause? Ask what would show that explanation is wrong.
- Check that Which makes me feel names a specific emotion supported by what I heard, or is clearly marked as my assumption.
- Then have me write or revise a concise final problem statement that synthesizes the five stems without adding new claims or implying a preferred solution. Check that version against the evidence.

Have me record the revised frame, final statement, and remaining evidence gaps. Ask what needs resolving before I take it to the next decision.

Constraints: do not invent root causes, quotes, emotions, or validation. Do not rewrite the frame before I have worked through your critique. Teach with generic examples when helpful. Ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Framing the Problem skill](../../skills/psk-framing-the-problem/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
