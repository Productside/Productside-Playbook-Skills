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
interaction: library-authored
---

# Review Your Outcome Tree Against New Evidence

## Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

### Goal

Revisit the original outcome tree using discovery or post-launch evidence while leaving keep, revise, and retire decisions with the team.

### How to use this page

Bring Section One and new evidence. Record the outcome decisions, metric changes, sources, and remaining gaps in Section Two.

## Copy this library-authored prompt

```text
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

## Your working template

**Library-added template:** Copy this block into your chat after the prompt when you want the result in this canvas-inspired layout.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Outcome Tree (Sections One and Two)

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
```

Use the same tree for Sections One and Two. Leave the problem and solution open when not yet defined. On review, change entries only in light of real evidence; add outcome branches as needed.

For Section Two, bring your original tree and new evidence. Record **Keep / Revise / Retire:** {{your decision and supporting evidence}} alongside the changed entries.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me weigh new evidence against one outcome, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Walk through a fictional tree update to show how new evidence can support, challenge, or leave an outcome unresolved. Do not invent actuals or decisions for my tree." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

No new evidence is a reason to leave uncertainty visible. The team decides which outcomes to keep, change, or retire.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Outcome Tree, Section Two skill](../../skills/psk-outcome-tree/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
