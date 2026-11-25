---
title: Scope How Might We Questions
play_number: 11
play: Exploring the Solution Space
skill: psk-exploring-solution-space
sequence: 1
sequence_total: 3
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 53
  template_slide: 49
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Scope How Might We questions that open the brainstorm wide enough for real options and tight
    enough to stay anchored to the problem.
  how_to_use: This is step 1 of 3. Work the steps, run the prompt, and commit your scoped questions
    before moving to the next page.
  guidance: |-
    Before you open AI, draft your own
    Pull your problem statement from Templates 09 & 10 and write three to five How Might We questions yourself. Every How Might We has to trace back to them.

    Run the prompt to test their scope
    Paste your drafts and let the coach judge each as too broad, too narrow, or about right, and hunt for any solution hiding in the wording. Fix each one yourself as it points at the problem.

    Commit what survives
    Lock in the questions that pass, each still tied to the problem statement. These become the spine of your brainstorm.
next_prompt: 02-plan-ideation-session.md
source_note: Alternate wording of step 1, not an extra sequence step. Slide 53 says "kick of"; slide
  52 says "kick off".
alternate_of: 01-scope-how-might-we-questions.md
interaction: guided-context-capture
---

# Scope How Might We Questions

This is the alternate source-slide version of the How Might We prompt. It helps you scope a question for a solution brainstorm.

## Get started

Bring your validated problem statement, the customer it affects, the outcome it blocks, and any draft How Might We questions. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save the questions you choose to bring into your brainstorm.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me adjust the scope of one How Might We question, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore different ways to phrase a How Might We question around my supplied problem. Help me hear which possibilities each wording opens without inventing a new problem." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A useful question makes room for ideas without hiding a preferred solution inside the wording.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

### Session parameters

| | |
|---|---|
| **Goals and Objectives** | {{what the session should accomplish}} |
| **Determine Participants** | {{people and roles to involve}} |
| **Session Resources Needed** | {{time, space, and materials}} |
| **Notes** | {{facilitation rules and open questions}} |

### Method selection

| Generating Ideas | Prioritizing Ideas | Testing |
|---|---|---|
| {{chosen methods, such as How Might We or brainstorming}} | {{chosen methods, such as a 2x2 matrix or dot voting}} | {{chosen method, such as a prototype}} |

**How Might We?** {{question grounded in the problem}}

**Solution prioritized by the team:** {{solution and why the team chose it}}

The table condenses the Playbook's method-selection checklist. Prepare and rehearse here; the team generates and prioritizes ideas in the real session.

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

You are a product coach guiding me as I write How Might We questions to kick of a solution ideation brainstorm. You will make suggestions but encourage me to review and edit your work, not just blindly accept it.

Context: my validated problem statement is [paste, or screenshot the worked template]. The persona and outcome it serves are [one line].

Ask if I have drafted any How Might We questions to get us started.

Task, one question at a time:
- Tell me whether this question is too broad, too narrow, or just right, and why. Too broad leaves a universe of unrelated solutions. Too narrow strangles the room or names a solution inside the question. Just right leaves openness for the team to use creativity and imagination, without them going too far away from the persona need.
- If a solution is hiding in the question, point at the word and ask me to cut it.
- Check the question still traces to my problem statement, not a new problem.
- Ask me what kinds of solution ideas this question would invite, so I can hear its scope.

Constraints: Do not invent a problem statement I did not give you. A good HMW opens the space without choosing what goes in it. Ask one question at a time.
```

## What next?

Use [the main How Might We prompt](01-scope-how-might-we-questions.md) for the standard sequence. This alternate is available for comparison; you do not need to run both.

[Next: Plan an Ideation Session](02-plan-ideation-session.md)

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Exploring the Solution Space skill](../../skills/psk-exploring-solution-space/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
