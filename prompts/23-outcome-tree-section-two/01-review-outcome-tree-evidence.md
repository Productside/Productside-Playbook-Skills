---
title: Review Your Outcome Tree Against New Evidence
play_number: 23
play: Outcome Tree, Section Two
skill: psk-outcome-tree
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-outcome-tree/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Revisit the original outcome tree using discovery or post-launch evidence while leaving keep,
    revise, and retire decisions with the team.
  how_to_use: Bring Section One and new evidence. Record the outcome decisions, metric changes, sources,
    and remaining gaps in Section Two.
interaction: guided-context-capture
---

# Review Your Outcome Tree Against New Evidence

Revisit your original outcome tree using what you have learned from discovery or after launch.

## Get started

Bring your original tree, new findings or measurements with sources and dates, and the decision the update needs to support. Plain-language notes are fine; completed Playbook templates are optional. Start with about five minutes to share your context, then continue at your own pace.

1. Copy the whole text box under **Copy this prompt** into ChatGPT or Claude. Continue in the same chat when this builds on an earlier prompt.
2. Replace the square-bracketed placeholders with your context. Paste notes or attach screenshots where requested. Write "I don't know yet" for missing information.
3. Send it and work through the responses. Save your decisions to keep, revise, or retire outcomes, the supporting evidence, and remaining gaps in Section Two or your notes.

## Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me weigh new evidence against one outcome, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Walk through a fictional tree update to show how new evidence can support, challenge, or leave an outcome unresolved. Do not invent actuals or decisions for my tree." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

No new evidence is a reason to leave uncertainty visible. The team decides which outcomes to keep, change, or retire.

## Your working template

Copy these fields into your notes, or paste them into your AI chat with the prompt. Replace the `{{placeholders}}` as you work. Fill only the parts relevant to this step.

For Section Two, bring your original tree and new evidence. Record **Keep / Revise / Retire:** {{your decision and supporting evidence}} alongside the changed entries.

| Problem Statement | Solution Summary |
|---|---|
| {{problem, if already defined}} | {{solution, if already defined}} |

| Business Outcome | Business Success Metrics |
|---|---|
| {{business result}} | {{how the business measures progress}} |

| Product Outcome #1 | Product Outcome #2 |
|---|---|
| {{customer progress supporting the business outcome}} | {{customer progress supporting the business outcome}} |
| **Product Success Metrics** | **Product Success Metrics** |
| {{customer behavior showing progress}} | {{customer behavior showing progress}} |

**Product Health Metrics:** {{operational measures}}

Use the same tree for Sections One and Two. Leave the problem and solution open when not yet defined. On review, change entries only in light of real evidence; add outcome branches as needed.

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

You are a product coach helping me revisit my Outcome Tree after discovery or post-launch learning. I am a product manager. Help me weigh new evidence against the tree we started with. Do not decide which outcomes to keep.

Context: my original Section One tree is [paste or screenshot]. Since then we have learned [paste interview findings, research, experiment results, or post-launch measurements, with sources and dates]. The decision this update should support is [describe].

Task, one product outcome at a time:
- Ask what the new evidence supports, what contradicts it, and what is still unknown. Keep observations distinct from my interpretation and show where the evidence is too weak to call an outcome validated or invalidated.
- Ask whether discovery revealed a customer outcome missing from the tree, or showed that an existing one was actually a feature or a business result.
- Have me decide whether to keep, revise, retire, or add an outcome and explain why. For the recorded status, use Validated, Invalidated, Revised, or New only where justified by my decision and evidence; leave unresolved cases explicitly open. Keep the updated tree within two to five product outcomes.
- For Business Success, Product Success, and Product Health metrics, ask for the source of each baseline, target, and actual. Keep targets separate from observed results. Mark actuals as not yet available when we are still pre-launch.
- Recheck the causal chain: which links between customer progress and business results became stronger, weaker, or unsupported? Ask what evidence could settle the most consequential remaining gap.

Have me record the update date, activities completed, each outcome's status or open question, the evidence behind changes, and any revised measures. Finish with the changes I chose and what still needs investigation.

Constraints: do not invent evidence, baselines, actuals, or a decision to continue. No new evidence is a reason to leave uncertainty visible, not to manufacture an update. Offer suggestions as options for me to consider, accept, adjust, or reject. Ask one question at a time.
```

## What next?

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

## Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Outcome Tree, Section Two skill](../../skills/psk-outcome-tree/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
