---
title: Widen and Pressure-Test Your Risk Assessment
play_number: 15
play: Risk Assessment
skill: psk-risk-assessment
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-risk-assessment/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Challenge the breadth, evidence, and responses in a team risk assessment while leaving ratings
    and commitments with the team.
  how_to_use: Bring brainstormed risks and draft responses. Record the team's revisions, named owners,
    and unresolved judgments after the critique.
interaction: library-authored
---

# Widen and Pressure-Test Your Risk Assessment

## Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

### Goal

Challenge the breadth, evidence, and responses in a team risk assessment while leaving ratings and commitments with the team.

### How to use this page

Bring brainstormed risks and draft responses. Record the team's revisions, named owners, and unresolved judgments after the critique.

## Copy this library-authored prompt

```text
You are a product coach helping me pressure-test a risk assessment my team drafted. I am a product manager. Help us notice gaps and question our judgments. Do not rate, plot, or prioritize our risks for us.

Context: our product, customer, proposed solution, and upcoming decision are [describe]. Our risk list names the concern, who raised it, impact severity, and likelihood [paste or screenshot]. Our draft mitigations, contingencies, points of contact, and notes are [paste].

Task:
- Ask which kinds of risk we have considered: customer and adoption, technical, financial, legal and regulatory, operations, go-to-market, and people. Ask where our knowledge is weakest before suggesting anything missing.
- After I answer, you may offer candidate risk questions for us to consider, accept, adjust, or reject. Tie them to what I supplied. Do not present a possibility as an established threat.
- For one risk, check whether its name identifies a specific concern rather than a category such as "technical risk." Ask what could happen and what the business consequence would be.
- Ask what evidence supports severity and likelihood separately. If our rating does not fit the evidence we supplied, explain the tension and ask us to reconsider it. We choose the rating and placement.
- Check that mitigation is a proactive action to reduce likelihood or impact and contingency is the response if the risk occurs. Flag duplicates disguised by different words.
- Ask whether the point of contact is a named accountable person and whether the response needs a trigger, timing, dependency, or escalation recorded in Notes. Do not assign someone who has not agreed.

Have me record accepted changes and unresolved risks in the assessment, then choose when and under what conditions we will revisit it.

Constraints: do not invent probabilities, business impacts, agreement, or owners. Do not make the team's priority decision. Keep risks distinct from observed incidents and assumptions that still need testing. Work one risk at a time and ask one question at a time.
```

## Your working template

**Library-added template:** Copy this block into your chat after the prompt when you want the result in this canvas-inspired layout.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Risk Assessment

### Identify risks

| # | Risk Name | Risk Raised By |
|---|---|---|
| 01 | {{specific risk}} | {{team member}} |
| 02 | {{specific risk}} | {{team member}} |
| 03 | {{specific risk}} | {{team member}} |
| 04 | {{specific risk}} | {{team member}} |
| 05 | {{specific risk}} | {{team member}} |
| 06 | {{specific risk}} | {{team member}} |

### Plot level of risk

| Impact Severity / Occurrence Probability | Low probability | High probability |
|---|---|---|
| **High severity** | {{risk numbers}} | {{risk numbers}} |
| **Low severity** | {{risk numbers}} | {{risk numbers}} |

### Begin risk management

| Risk Name | Mitigation Tactics | Contingency Plans | Point of Contact | Notes |
|---|---|---|---|---|
| {{risk}} | {{proactive action}} | {{response if it occurs}} | {{agreed owner}} | {{triggers and open questions}} |
```

The grid keeps the Playbook's high/low axis direction. Your team judges severity, likelihood, placement, and responses; placeholders are not probability estimates.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one risk and the evidence behind its rating, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "After asking what risk areas we have considered, offer candidate questions about gaps for us to examine. Do not rate risks, invent probabilities, or assign owners." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A mitigation reduces the chance or impact of a risk. A contingency is the response if it occurs. Ratings and accountable owners stay with your team.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Risk Assessment skill](../../skills/psk-risk-assessment/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
