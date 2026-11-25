---
title: Pressure-Test Your Stakeholder Map
play_number: 2
play: Stakeholder Alignment
skill: psk-stakeholder-alignment
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-stakeholder-alignment/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check stakeholder coverage and engagement choices against observed interest and influence.
  how_to_use: Draft your stakeholder table and placements first. After the critique, record the placements
    and engagement actions you can justify.
interaction: library-authored
---

# Pressure-Test Your Stakeholder Map

## Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

### Goal

Check stakeholder coverage and engagement choices against observed interest and influence.

### How to use this page

Draft your stakeholder table and placements first. After the critique, record the placements and engagement actions you can justify.

## Copy this library-authored prompt

```text
You are a product coach helping me pressure-test a stakeholder map I drafted. I am a product manager. You do not know these people; I do. Question my reasoning rather than assigning people to quadrants for me.

Context: my product, customer, and initiative are [describe]. My draft table lists each stakeholder's name, role, interest, influence, and sentiment [paste or screenshot]. My Interest / Influence placements, planned engagement, and known gaps are [paste or screenshot].

Task, one stakeholder or gap at a time:
- Ask what decision this map supports and which roles may be missing. Prompt me to consider legal, security, finance, sales, marketing, operations, support, sponsors, skeptics, and people who can stop progress. Suggest role types to consider, not invented people.
- For a placement, ask what I have observed that shows this person's interest and actual influence over this initiative. A senior title or my impression of their personality is not enough. Help me distinguish low interest from disagreement or skepticism.
- Check my engagement choice against the four modes: Manage Closely for high influence/high interest; Keep Satisfied for high influence/low interest; Keep Informed for low influence/high interest; Monitor for low influence/low interest.
- Ask what decisions they need to shape, what information they need, and how I will involve them. Challenge a generic update schedule that ignores decision rights or a real relationship risk.
- Keep organizational stakeholders distinct from the customers whose needs we investigate. Ask which political dynamics, missing stakeholders, or potential blockers belong in Risks and Gaps.

After the critique, have me revise the table, choose any changed placements myself, and record specific engagement actions. Ask what would cause me to revisit the map.

Constraints: do not invent people, relationships, sentiment, or evidence. Do not rate or move stakeholders for me. Unknown is an acceptable entry until I investigate. Ask one question at a time.
```

## Your working template

**Library-added template:** Copy this block into your chat after the prompt when you want the result in this canvas-inspired layout.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Stakeholder Alignment

### Roles and responsibilities

| Name/Role | Department | Why are they a stakeholder? |
|---|---|---|
| {{name and role}} | {{department}} | {{stake in the decision}} |
| {{name and role}} | {{department}} | {{stake in the decision}} |

### Chart your stakeholder

| | Low Interest | High Interest |
|---|---|---|
| **High Power** | {{stakeholders}} | {{stakeholders}} |
| **Low Power** | {{stakeholders}} | {{stakeholders}} |

**Notes:** {{engagement actions, observations, and unknowns}}
```

Power means influence over this initiative. Add rows for the people involved. You place them using observed interest and influence; AI does not rate real people for you.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one stakeholder placement, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional stakeholder example to show how to reason about interest and influence. Do not rate or place the real people on my map." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You know these people. AI can question your reasoning and suggest roles to consider; it cannot establish their influence or feelings.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Stakeholder Alignment skill](../../skills/psk-stakeholder-alignment/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
