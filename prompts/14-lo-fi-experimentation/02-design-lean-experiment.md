---
title: Design a Lean Experiment
play_number: 14
play: Lo-fi Experimentation
skill: psk-lofi-experimentation
sequence: 2
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 69
  template_slide: 65
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Turn your riskiest assumption into a testable hypothesis and design the leanest experiment
    that can produce the exact signal you defined.
  how_to_use: This is step 2 of 2. Work the steps at left, run the prompt, and commit your experiment
    design, ready to stage and show.
  guidance: |-
    Bring your finish line
    Carry over your riskiest assumption, the decision it informs, and the win-and-failure condition from the last page. The test has one job: produce that signal.

    Run the prompt for the shortest path
    Write the If/then hypothesis, then let the coach suggest cheap, fast methods and keep asking what is the least you can build to learn this. You set the metric, the time window, and the decision rule that ties each outcome back to your decision.

    Commit the design, then stage it
    Lock in method, audience, metric, time window, and decision rule, then build only enough to run it and show it in the experiment panel.
previous_prompt: 01-define-riskiest-assumption.md
interaction: guided-context-capture
---

# Design a Lean Experiment

Design the smallest test that can return a useful signal about one risky assumption.

## Get started

Bring your chosen assumption, the decision it informs, and what success and failure would look like. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save your test hypothesis, audience, method, measure, time window, and decision rule.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me design one part of the smallest useful test, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Compare a few lightweight test methods for my supplied assumption. Explain their tradeoffs without setting my metric, time window, or decision rule." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The experiment produces the evidence. You choose the test rules before running it; AI does not invent results.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

| Key Assumptions | Visual or detailed text for your experiment |
|---|---|
| {{assumptions the solution depends on}} | {{what the customer will see, do, or respond to}} |
| **Hypothesis Statement** | |
| If {{test stimulus}}, then {{observable behavior you expect}}. | {{sketch, script, or prototype description}} |
| **Design Experiment** | |
| {{method, audience, measure, time window, and decision rule}} | {{details needed to run the test}} |

Choose the assumption and define the pass/fail conditions before running the test. The experiment supplies the evidence; AI does not invent results.

## Copy this prompt

**Interaction approach:** The copyable prompt includes library-added Guided, Expert (context dump), and Discovery (spitball) instructions. The underlying Playbook prompt is preserved in the labeled section below.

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

Original Playbook prompt (unchanged):

You are a product expert guiding me as I design the smallest, fastest test for one assumption. I am a product manager. Suggest lean methods, but do not set my metric, my time window, or my decision rule. Keep pushing me toward the least I can build.

Context: my riskiest assumption is [paste]. The decision it informs is [paste]. My win condition is [paste] and failure looks like [paste].

Task:
1. Help me write a hypothesis as If/then, where the "then" predicts a behavior I can observe, not a feature I would build. Make me fix it if it predicts a feature.
2. Suggest two or three lightweight ways to test it, such as Wizard-of-Oz, concierge, fake door, vibe coded prototype or explainer video (do a web search for additional ideas). For each, ask: what is the least I could build to get a real signal? Steer me away from anything that looks like a working version of the product.
3. Help me define the rest of the design, where I decide each one: audience and how I will recruit, the metric that maps to my win condition, the time window with a real end, and the decision rule for what I do if I meet, miss, or exceed it.
4. Check the whole design against my finish line: would this test settle my decision? Does it give my customer/user the ability to demonstrate the behaviors I want to observe? If not, show me where it falls short.

Constraints: do not set my metric, time window, or decision rule, those are mine. Do not invent results. Every method you suggest must be cheaper and faster than building the real thing. The experiment produces the evidence, you do not. Ask one
question at a time.
```

## What next?

[Previous: Define the Riskiest Assumption](01-define-riskiest-assumption.md)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Lo-fi Experimentation skill](../../skills/psk-lofi-experimentation/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
