---
title: Rehearse a Prioritization Session
play_number: 19
play: Output Prioritization
skill: psk-output-prioritization
sequence: 1
sequence_total: 1
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 90
  template_slide: 87
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Walk into your prioritization session ready to facilitate a relative, outcome-anchored ranking
    your stakeholders believe in.
  how_to_use: Run the prompt before your session to rehearse facilitating it. Answer honestly, including
    "I don't know yet," and commit your plan before you run the room.
  guidance: 'Before you open AI, gather your inputs

    Bring your outputs list, the product outcomes they should drive, and who will be in the room. Pick
    a rough candidate for the medium-value, medium-cost center point.


    Run the prompt to rehearse the session

    The coach helps you set up the room, anchor every output against the center point so ranking stays
    relative, prepare moves for when value inflates and cost gets waved off, and rehearse the hard personalities.
    It does not rank your feature.


    Commit your plan, then run the room

    Lock in your facilitation plan and the center-point anchor, then lead the group to plot relative to
    it and pick the two or three to do first.'
interaction: verbatim-playbook
---

# Rehearse a Prioritization Session

## Playbook instructions

**Source:** Productside Playbook, slide 90. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
### Goal

Walk into your prioritization session ready to facilitate a relative, outcome-anchored ranking your stakeholders believe in.

### Recommended Tool Type:

Chat‑based AI tool

### How to use this page

Run the prompt before your session to rehearse facilitating it. Answer honestly, including "I don't know yet," and commit your plan before you run the room.

#### Before you open AI, gather your inputs

Bring your outputs list, the product outcomes they should drive, and who will be in the room. Pick a rough candidate for the medium-value, medium-cost center point.

#### Run the prompt to rehearse the session

The coach helps you set up the room, anchor every output against the center point so ranking stays relative, prepare moves for when value inflates and cost gets waved off, and rehearse the hard personalities. It does not rank your feature.

#### Commit your plan, then run the room

Lock in your facilitation plan and the center-point anchor, then lead the group to plot relative to it and pick the two or three to do first.
<!-- playbook-instructions:end -->

## Copy this Playbook prompt

```text
You are a facilitation coach preparing me to run an output prioritization session. I am a product manager. Do not rank my features, plot them, or pick what to build. Get me ready to lead the room.

Context: here is my list of potential outputs [paste, or screenshot the worked template]. The product outcomes these should drive are [paste your outcome tree, outcome-based roadmap, or list]. In the room will be [list, including tech or scrum for cost]. My rough guess at a medium-value, medium-cost output to use as the center point is [name it].

Task:
- Pressure-test my center-point pick. Is it genuinely middle of the road on both value and cost? If not, help me reason toward a better anchor. I choose it.
- Walk me through running the session: place the anchor first, then have the group plot every other output relative to it, more or less valuable to the customer, more or less costly to the business.
- Value means customer value tied to a product outcome, not internal excitement. Cost means the real build cost, scoped with my tech team. Coach me on holding both honest in the room.
- The room will want to crowd everything into high-value, low-cost. Give me specific moves to break that up: forcing comparisons against the anchor, asking for the outcome and evidence behind a value claim, and making tech scope cost out loud.
- Rehearse the hard moments with me: the stakeholder who inflates their pet feature, the "everything is a priority" reflex, and cost getting waved away. Ask me what I would say, then sharpen it.

Constraints: do not rank, plot, or score my features, and do not pick the top items. That is the room's decision and mine, made with real cost and real
evidence. Do not invent customer value or cost numbers. Keep me focused on
facilitating a relative ranking people believe in. Ask one question at a time.
```

## Your working template

**Library-added template:** Copy this block into your chat after the Playbook prompt when you want the result in this canvas-inspired layout.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Output Prioritization

### Identify outputs

| Output | Customer outcome it supports |
|---|---|
| {{candidate output}} | {{customer progress}} |
| {{candidate output}} | {{customer progress}} |

### Plot your outputs

| | High Cost | Low Cost |
|---|---|---|
| **High Value** | **II:** {{outputs placed by the group}} | **I:** {{outputs placed by the group}} |
| **Low Value** | **IV:** {{outputs placed by the group}} | **III:** {{outputs placed by the group}} |

**Center-point output:** {{medium-value, medium-cost reference chosen by the group}}
```

The Playbook puts high cost on the left and low cost on the right. Use relative comparisons; the real session supplies value, cost, and placement judgments.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me practice one part of facilitating the comparison, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult moment in the session, such as a senior person insisting on a feature. Help me facilitate without scoring or ranking our real items." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The group makes the ranking with real evidence and cost input. A rehearsal cannot establish customer value, cost, or team agreement.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Output Prioritization skill](../../skills/psk-output-prioritization/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
