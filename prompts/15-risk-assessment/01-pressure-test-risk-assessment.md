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

> **Start here** (library-added)
>
> **You'll leave with:** prioritized risks with mitigation and contingency plans.
>
> **Have ready:** a brainstormed list of risks and your draft responses.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

## Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

### Goal

Challenge the breadth, evidence, and responses in a team risk assessment while leaving ratings and commitments with the team.

### How to use this page

Bring brainstormed risks and draft responses. Record the team's revisions, named owners, and unresolved judgments after the critique.

## Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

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

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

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

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one risk and the evidence behind its rating, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "After asking what risk areas we have considered, offer candidate questions about gaps for us to examine. Do not rate risks, invent probabilities, or assign owners." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A mitigation reduces the chance or impact of a risk. A contingency is the response if it occurs. Ratings and accountable owners stay with your team.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Risk Assessment skill](../../skills/psk-risk-assessment/SKILL.md) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
