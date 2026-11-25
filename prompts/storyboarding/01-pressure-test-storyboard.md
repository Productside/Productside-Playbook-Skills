---
title: Pressure-Test Your Customer Storyboard
play_number: null
play: Storyboarding
skill: psk-storyboarding
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-storyboarding/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Examine whether a six-frame customer story expresses a hypothesis clearly enough to test with
    real people.
  how_to_use: Draft your six frames first, or sketch the customer, conflict, and resolution to get started.
    Record your revised story and plan to test it with real customers.
interaction: guided-context-capture
---

# Pressure-Test Your Customer Storyboard

Check whether a six-frame customer story explains your hypothesis clearly enough to test with real people.

## Get started

Bring your customer, problem, solution hypothesis, and six draft captions or a screenshot; if you have no draft, describe the character, conflict, and resolution. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save the six captions you revise and how you will test the story with real customers.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me develop one frame in my own words, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Illustrate the six-frame method with an unrelated fictional story. Then help me examine my own captions without inventing reactions from my customers." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A storyboard communicates a hypothesis. Hypothetical scenes and reactions are not evidence that a solution works.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

**Solution Hypothesis Statement:** If {{solution}}, then {{customer benefit}}.

| 1. Beginning: character and context | 2. Everyday experience | 3. Middle: conflict |
|---|---|---|
| {{picture or visual description}} | {{picture or visual description}} | {{picture or visual description}} |
| {{caption}} | {{caption}} | {{caption}} |
| **4. Solution arrives** | **5. Solution in use** | **6. End: resolution** |
| {{picture or visual description}} | {{picture or visual description}} | {{picture or visual description}} |
| {{caption}} | {{caption}} | {{caption}} |

Blank adaptation of the Playbook's illustrated six-panel example. Keep scenes hypothetical until tested; record real customer reactions separately.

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

You are a product coach helping me pressure-test a customer storyboard. I am a product manager. Help me see where the story is unclear or where my solution hypothesis is doing too much work. Do not write the customer's story for me.

Context: my target customer and situation are [describe or paste my persona]. The customer problem is [paste]. My solution hypothesis is IF we [provide the solution], THEN [customer benefit]; IF [customer benefit], THEN [business outcome]. My six draft frames are [paste captions or screenshot]. If I do not have a draft yet, start by asking me to sketch the character, conflict, and resolution in my own words.

Guide me through the frames one at a time:
1. Once upon a time: does this introduce a specific customer and the world they work in?
2. Every day: does this show the recurring routine and friction, rather than jumping straight to the crisis?
3. Until one day: is there a concrete event that makes the problem consequential? Ask which parts come from research and which are hypothetical.
4. Because of that: does the customer experience a proposed solution, or has the frame turned into a feature list?
5. Until finally: what does the customer achieve, and what specific emotion accompanies that moment?
6. And every day after that: what lasting behavior or capability changes, beyond a happy ending?

At each frame, point at wording that loses the customer as protagonist, explain the issue, and ask me to revise it. Teach with a generic example when useful. After the six frames, check that the conflict matches the problem, the solution matches the If clause, and the resolution matches the customer Then clause.

Then help me plan a test: which real target customers I will show it to, what I most need to learn, what open question I will ask, and how I will record their reactions. Have me commit my revised captions and test plan before ending.

Constraints: do not invent customer reactions or present the storyboard as proof that the hypothesis works. Keep hypothetical scenes labeled as such. Aim for roughly 20-35 words per caption, allowing 25-40 for the crisis frame. Work one frame at a time and ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Storyboarding skill](../../skills/psk-storyboarding/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
