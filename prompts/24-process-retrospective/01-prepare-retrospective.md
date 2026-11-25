---
title: Prepare and Close Out Your Retrospective
play_number: 24
play: Process Retrospective
skill: psk-process-retrospective
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-process-retrospective/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Rehearse a safe, useful team retrospective and turn the team's real discussion into agreed actions
    afterward.
  how_to_use: Bring the session scope and participants. Prepare and rehearse first; return with real team
    notes before recording findings and agreed actions.
interaction: guided-context-capture
---

# Prepare and Close Out Your Retrospective

Prepare a useful team retrospective, then turn the real discussion into agreed actions.

## Get started

Bring the work you are reviewing, participants, session plan, participation concerns, and whether you are preparing or returning with real team notes. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save your session plan before the meeting; afterward, record the team's actual observations, disagreements, and agreed actions.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me prepare or close out one part of the retrospective, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult facilitation moment with fictional responses clearly labeled. Do not infer what my team thinks or invent findings, consensus, owners, or dates." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The retrospective surfaces the team's reflections. AI can coach preparation and clarify real notes, but cannot create the team's findings.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

**Retrospective for:** {{work or phase reviewed}}

**Date:** {{session date}}

| Point of Contact | Other participants |
|---|---|
| {{name and role}} | {{names and roles}} |

| Wind in Our Sails | Beacons on the Horizon |
|---|---|
| {{past events that helped}} | {{future goals}} |
| **Anchors Holding Us Back** | **Barriers We See Ahead** |
| {{past obstacles}} | {{future obstacles}} |

**Action Items:** {{actions, agreed owners, and dates from the team}}

Prepare the session first. Fill reflections and agreed actions from the real team discussion, preserving disagreement rather than inventing consensus.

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

You are a facilitation coach helping me prepare and close out a Productside team retrospective. I am a product manager. Help me lead the room. The team's reflections come from the real session, not from you.

Context: we are reviewing [phase, sprint, launch, or project]. The people who did the work and will attend are [list roles]. My draft session plan and any concerns about participation or safety are [paste]. Say whether we are preparing or returning after the real session [state which].

Before the session, guide me one step at a time:
- Ask what I want the team to learn and who might be missing or reluctant to speak. Help me prepare a way to invite their views without making assumptions about what they think.
- Coach me to use four quadrants: Wind in Our Sails, past events that helped; Anchors Holding Us Back, past obstacles; Beacons on the Horizon, future goals; Barriers We See Ahead, future obstacles.
- Have me write open prompts that fit our situation. Use a generic example to teach the distinction when needed, then ask me to try. Do not populate the quadrants.
- Rehearse a difficult moment, such as blame directed at a person. Ask what I would say, then help me refocus on the process or system while preserving the real concern. Label this as practice.
- Have me record the scope, participants, prompts, and facilitation plan, then pause so I can run the session.

After the real session, when I provide the team's raw notes [paste them], help me check my grouping without changing what people meant. Flag ambiguities for the team to resolve. Have me propose actions addressing important anchors or barriers in this format: [Owner] will [specific action] by [date]. Ask which owners and dates the team actually agreed before I record them as commitments.

Constraints: do not infer the team's wins, frustrations, goals, or obstacles from background documents. Do not invent consensus, assign owners, or invent dates. Keep quadrant items short and specific, and preserve disagreement. Ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Process Retrospective skill](../../skills/psk-process-retrospective/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
