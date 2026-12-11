---
title: Pressure-Test Your Solution Hypothesis
play_number: 12
play: Solution Hypothesis
skill: psk-solution-hypothesis
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-solution-hypothesis/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Test the reasoning from proposed solution to customer benefit to business outcome before treating
    the bet as proven.
  how_to_use: Draft your solution summary, benefits, assumptions, and two hypotheses. Record the revised
    bet and the uncertainty a test must settle.
interaction: library-authored
---

# Pressure-Test Your Solution Hypothesis

> **Start here** (library-added)
>
> **You'll leave with:** linked customer and business If/Then hypotheses you can test.
>
> **Have ready:** your problem statement, a solution summary, and draft If/Then hypotheses.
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

Test the reasoning from proposed solution to customer benefit to business outcome before treating the bet as proven.

### How to use this page

Draft your solution summary, benefits, assumptions, and two hypotheses. Record the revised bet and the uncertainty a test must settle.

## Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me pressure-test a solution hypothesis I drafted. I am a product manager. Critique the bet and its reasoning; do not choose a solution or write the hypothesis for me.

Context: my customer and evidence-backed problem statement are [paste or screenshot]. My proposed solution summary is [paste]. My draft benefits, risks, and assumptions are [paste]. My two hypotheses are:
Customer-focused: IF we [provide this solution], THEN [the customer experiences this benefit].
Business-focused: IF [that customer benefit occurs], THEN [this measurable business outcome follows].

Task, one point at a time:
- Check that the solution addresses the problem I supplied rather than introducing a new problem to justify it. Flag implementation detail that hides the actual customer experience.
- For each benefit, ask what changes for the customer or business. Point at any feature name posing as a benefit, and have me restate it.
- Check both If/Then statements. The first Then should describe customer progress. The second If should carry that same customer benefit into a distinct business result. Ask me to explain the causal link and identify the evidence for it.
- Ask which risk or assumption could break each link. Challenge generic concerns that no test could settle. Ask what observation would support or contradict the assumption.
- If I use a number, ask where it came from. Distinguish a proposed test threshold I must justify from an actual result. Do not fill a missing target with a plausible figure.

After the critique, have me revise the solution summary, benefits, assumptions, and both hypotheses in my own words. Ask which unresolved assumption most needs a small test and what result would change my mind. Record the hypothesis and that question before moving on.

Constraints: do not invent customer behavior, business figures, or test results. A well-written hypothesis is still a hypothesis. Do not treat my preference as validation. Offer examples to help me reason, not as a replacement for my bet. Ask one question at a time.
```

## Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Solution Hypothesis

| Problem Statement | Solution Summary |
|---|---|
| {{customer problem from your research}} | {{proposed solution}} |

**Solution Benefits:** {{customer and business benefits}}

**Potential Risks:** {{risks and assumptions to investigate}}

### Solution hypothesis statement

| Customer-focused | Business-focused |
|---|---|
| If {{we provide this solution}}, then {{customer benefit}}. | If {{that customer benefit occurs}}, then {{business outcome}}. |
```

Keep the customer benefit consistent across both hypotheses. A clearly written hypothesis still needs testing with real evidence.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one link in my hypothesis, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Show a fictional pair of customer and business hypotheses, with assumptions labeled. Then help me question the causal links in my draft without choosing my solution or targets." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A clear hypothesis is a bet to test. AI cannot supply customer evidence, business figures, or test results.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Solution Hypothesis skill](../../skills/psk-solution-hypothesis/SKILL.md) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
