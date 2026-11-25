---
title: Refine Problem Statements
play_number: 9
play: Problem Identification
skill: psk-problem-identification
sequence: 1
sequence_total: 1
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 44
  template_slide: 41
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Turn your research into clear problem statements that separate the pains your customers feel
    from the root causes beneath them.
  how_to_use: Gather your insights, run the prompt, and write each problem yourself as AI helps you
    sort and shape. Commit them once the causes are yours.
  guidance: |-
    Gather your raw material
    Bring your affinity themes, interview insights, jobs and outcomes, personas, and the pains you heard. This is the evidence you will shape.

    Run the prompt to separate and format
    Sort the pains from the causes beneath them, then write each problem in the template's format. You name the root cause; AI helps you spot symptoms and sharpen the wording.

    Commit your problem statements
    Record each as [Problem] gets in the way of achieving [Outcome] for [Persona], marking any cause you still need to validate.
interaction: guided-context-capture
---

# Refine Problem Statements

Turn your research into clearer statements of the problems blocking customer progress.

## Get started

Bring your customer role, interview and research insights, customer jobs and outcomes, the pains you heard, and your first explanation of their causes. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save the refined problem statements and any explanations that still need evidence.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain the cause behind one customer pain, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use an unrelated fictional example to show the difference between a pain, its possible cause, and a solution. Then help me examine my own explanation without supplying it for me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You diagnose the cause from your research. Clear wording cannot turn a guessed cause into a validated problem.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

**Customer:** {{persona or role}}

| Customer Jobs | Gains | Pains |
|---|---|---|
| {{what the customer is trying to do}} | {{desired progress}} | {{friction the customer experiences}} |

| Problems: root causes of pains and barriers that block gains | Empathy Interview Quotes |
|---|---|
| {{your explanation of the underlying cause}} | {{real quote and its source}} |
| {{your explanation of the underlying cause}} | {{real quote and its source}} |

The table translates the Playbook's customer circle into labeled fields. You diagnose the causes; mark guesses for validation and leave missing quotes unfilled.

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

You are a product coach helping me turn my research into clear problem statements. I
am a product manager. Help me format and refine my thinking and separate pains from
problems. Do not diagnose the root causes for me or invent them.

Context: here are my insights from Affinity Mapping and Empathy Interviews [paste, or screenshot my worked templates], the jobs and outcomes these serve [paste, or screenshot], and the personas [paste, or screenshot].

Here are the pains I heard and my first read on the causes beneath them [paste them].

Task, working through my material with me:
- For each pain, ask me what root cause creates it. A pain is what the customer feels; a problem is the underlying cause that blocks their outcome. If my answer is just the pain reworded, tell me, and ask me to dig for the cause. Do not name the cause for me.
- Watch for solutions in disguise. If my "problem" is really a missing feature, point at it and ask what problem that feature would solve.
- Once I have named a real cause, help me write it in this format:[Problem] gets in the way of achieving [Outcome] for [Persona]. Pull the outcome and persona from what I gave you, and refine my wording for clarity and plain language.
- Mark any root cause I am still guessing at, so I know to validate it in more interviews.

Constraints: do not invent root causes, outcomes, personas, or quotes. Format and
sharpen what I bring; do not replace my diagnosis. A clean problem statement is a
hypothesis until my evidence backs it. Keep me in the problem space, not solutions. Ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Problem Identification skill](../../skills/psk-problem-identification/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
