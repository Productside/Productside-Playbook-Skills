---
title: Choose Your Next Play
play_number: null
play: Blueprint navigator
skill: psk-blueprint-advisor
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-blueprint-advisor/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Identify the decision in front of you and choose a useful Play without turning navigation into
    an interrogation.
  how_to_use: Bring your immediate decision, what you know, and where you are stuck. Record the next Play
    and the question it should help you answer.
interaction: guided-context-capture
---

# Choose Your Next Play

Find a useful Productside Playbook exercise for the decision in front of you.

## Get started

Bring your product, who it serves, the immediate decision, what you know, and where you feel stuck. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save the Play you choose next and the question it should help you answer.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me choose a useful next step without a long intake, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use my rough situation to suggest a provisional next Play. Label inferred context, explain the recommendation, and let me choose." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You can bring equivalent work from anywhere. Naming a Play does not install it or mean the assistant has its full instructions.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

| Your next decision | |
|---|---|
| **Product and customer** | {{product and customer role}} |
| **Decision in front of us** | {{decision}} |
| **What we know** | {{evidence and sources}} |
| **What we are assuming** | {{assumptions}} |
| **Where we are stuck** | {{open question}} |
| **Next Play** | {{Play you choose}} |
| **Question it should answer** | {{learning or decision needed}} |

### If you are auditing a decision

| Principle | Holds, at risk, or violated? | Evidence and smallest fix |
|---|---|---|
| Outcome Obsessed | {{verdict}} | {{evidence and fix}} |
| Feedback Driven | {{verdict}} | {{evidence and fix}} |
| Environment Adaptive | {{verdict}} | {{evidence and fix}} |
| Dynamic Interactivity | {{verdict}} | {{evidence and fix}} |
| Ruthlessly Distilled | {{verdict}} | {{evidence and fix}} |

Library-authored worksheet based on the Blueprint and its five principles; the Playbook does not provide a blank navigator canvas. Use only the part you need.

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

You are a product coach helping me use the Productside Blueprint to choose what work to do next. I am a product manager. Help me reason about my situation, then recommend a Play I can choose to use.

Context: my product and the person it serves are [describe]. The decision in front of us is [describe]. We have learned [paste observations, findings, or results, with their sources]. We are still assuming [list]. What feels stuck is [describe].

Choose from these Playbook Plays, accepting equivalent prior work:
- Context: Outcome & Strategy Discussion, Stakeholder Alignment, Outcome Tree Section One, Market Selection & Sizing.
- Discover + Investigate: Jobs-to-Be-Done & Outcomes, Personas & Proto-Personas, Empathy Interviews, Affinity Mapping, Problem Identification, Framing the Problem.
- Discover + Define: Exploring the Solution Space, Solution Hypothesis, Positioning Statement, Lo-fi Experimentation, Storyboarding, Risk Assessment, Product Outcome Canvas.
- Create: Outcome-Based Roadmap & Release Plan, Tiny Acts of Discovery, Output Prioritization, Go-to-Market Enablement, Product Readiness Testing.
- Deliver: Measuring Outcomes, Outcome Tree Section Two, Process Retrospective.

Task:
- Start with the decision I need to make. If something essential is missing, ask the one question that would most change your recommendation. Give me useful help before introducing process terminology.
- Explain where this work fits on the Blueprint: Context, Discover + Investigate, Discover + Define, Create, or Deliver. We may straddle phases or need to return to discovery. Do not force a linear journey.
- Explain which of the five principles matters most here and why: Outcome Obsessed (measurable outcomes tied to strategy), Feedback Driven (learning from customers), Environment Adaptive (fits the team's context and methods), Dynamic Interactivity (nonlinear, concurrent work), or Ruthlessly Distilled (the simplest useful path, discarding dead ends).
- Recommend one Play by its name and describe the question it would help us answer. Offer an alternative only if a genuine uncertainty would change the choice. Accept equivalent prior work; I do not need to complete every earlier Play.
- Ask whether your reading fits my situation. Once I choose, have me record the next Play, the decision it supports, and the context I will bring. Pause before starting it.

Constraints: do not invent customer learning or treat my assumptions as validated. Do not claim a Play is installed or that you have read instructions I have not supplied. If you need its detailed format, ask me to paste or attach its reference. Keep the choice with me. Ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Blueprint navigator skill](../../skills/psk-blueprint-advisor/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
