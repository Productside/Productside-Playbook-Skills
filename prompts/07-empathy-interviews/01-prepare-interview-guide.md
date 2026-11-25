---
title: Prepare interview guide
play_number: 7
play: Empathy Interviews
skill: psk-empathy-interviews
sequence: 1
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 34
  template_slide: 31
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Walk into your interviews with sharp, unbiased questions and the technique to follow the
    story wherever it goes.
  how_to_use: Run the prompts in order. Answer honestly, including "I don't know yet," and commit
    something before moving to the next.
  guidance: |-
    Prepare your interview guide
    Copy and paste the provided Prompt #1 into your Chat-based AI tool. Be sure to screenshot, paste, or type in the context into the areas highlighted between brackets [ ] before running your prompt.


    Rehearse your technique
    Rehearse before the real conversation using Prompt #2. AI plays interview situations so you practice your reflexes.
  tip: |-
    TIP:
    Most chat tools now have a voice mode that talks back. Tap the microphone, waveform, or "Live" icon in the chat bar to start. Speaking your questions and hearing follow-ups aloud is the point: you hear your own leading phrasing, you practice the pause, and you get comfortable sitting in silence.
next_prompt: 02-rehearse-your-technique.md
interaction: guided-context-capture
---

# Prepare interview guide

Prepare topic areas for a customer conversation that helps you understand goals, pains, and the reasons behind them.

## Get started

Bring the person you want to interview, what you already believe about them, and what you need to learn. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save your topic areas and your own open-ended questions in your interview guide or notes.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me develop one interview topic and a question in my own words, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore possible interview topics and show example open-ended questions to learn from. Leave the final questions to me and label assumptions about the customer." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

AI can help you prepare. What customers actually say and do must come from real conversations.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

### Prepare your questions

| Interview preparation | Your question |
|---|---|
| Goals and how success is recognized | {{open-ended question}} |
| The last time they did the job | {{open-ended question}} |
| What holds them back | {{open-ended question}} |
| What they have tried | {{open-ended question}} |
| What works and what remains difficult | {{open-ended question}} |

### Document your findings

| Jobs-to-Be-Done | Desired Outcomes |
|---|---|
| {{jobs from real interview notes}} | {{outcomes from real interview notes}} |
| **Problems** | **Feels/Appears** |
| {{problems from real interview notes}} | {{observed or reported feelings and behavior}} |

Prepare your own questions. Fill findings from real interviews only; leave that section blank during simulated practice.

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

You are a product coach and research expert helping guide me through customer interview preparation. I am a product manager preparing for empathy interviews with a real customer.

Context: the persona I am exploring is [paste, or screenshot my worked template].

I need to validate my personas profile by understanding their Jobs-to-Be-Done and desired outcomes while uncovering their root cause problems that cause pains, and block outcomes.

Suggest 4-5 topic areas for me to explore during the interview. This will allow me to improvise and dig deeply while letting the persona steer the conversation and tell their stories.

Constraints: do not write my questions for me. But offer some examples of open-ended questions so I know what good looks like.
```

## What next?

[Next: Rehearse your technique](02-rehearse-your-technique.md)

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Empathy Interviews skill](../../skills/psk-empathy-interviews/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
