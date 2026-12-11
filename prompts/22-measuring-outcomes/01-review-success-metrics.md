---
title: Review Success Metrics
play_number: 22
play: Measuring Outcomes
skill: psk-measuring-outcomes
sequence: 1
sequence_total: 1
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 104
  template_slide: 101
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Define product success and health metrics that prove your outcome is moving, each tied to a real
    way to measure it.
  how_to_use: Draft your metrics first. Run the prompts, answer honestly including "I don't know yet,"
    and commit each set to the template before the next.
  guidance: 'Define your success metrics

    Turn your product outcome into customer behaviors that show it is moving, not business results or
    survey scores.


    Define your health metrics

    Name the operational guardrails that keep the product running, and keep them out of your success list


    Tie metrics to measurement

    Give each metric a real way to be measured, confirm your success metrics lead the business outcome,
    and watch for tradeoffs.'
source_note: The page instructions mention health metrics and measurement; the deck supplies only this
  success-metrics prompt.
interaction: verbatim-playbook
---

# Review Success Metrics

> **Start here** (library-added)
>
> **You'll leave with:** an outcomes dashboard linking outcomes to metrics, tools, and baselines.
>
> **Have ready:** draft success and health metrics.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

## Playbook instructions

**Source:** Productside Playbook, slide 104. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
### Goal

Define product success and health metrics that prove your outcome is moving, each tied to a real way to measure it.

### Recommended Tool Type:

Chat‑based AI tool

### How to use this page

Draft your metrics first. Run the prompts, answer honestly including "I don't know yet," and commit each set to the template before the next.

#### Define your success metrics

Turn your product outcome into customer behaviors that show it is moving, not business results or survey scores.

#### Define your health metrics

Name the operational guardrails that keep the product running, and keep them out of your success list

#### Tie metrics to measurement

Give each metric a real way to be measured, confirm your success metrics lead the business outcome, and watch for tradeoffs.
<!-- playbook-instructions:end -->

## Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me define product success metrics. I am a product manager. Do not pick my metrics. Grade the ones I drafted and push my thinking.

Context: my product outcome from the Outcome Tree is [paste]. The business outcome it should drive is [paste]. A product success metric is a customer behavior that
shows progress toward the product outcome.

Here are my draft success metrics [paste them].

Task, one metric at a time:
- Ask me what customer behavior this captures and how it shows progress toward this specific product outcome.
- If it is really a business result like revenue or churn, tell me. That is a lagging outcome that points at the business, not a leading product metric.
- If it is a satisfaction or survey score, push me. Ask what observable behavior would show the outcome moving, beyond what people say on a survey.
- Widen my thinking: what are several different behaviors I could measure for my product, not just the obvious one?

Constraints: do not choose my metrics or invent numbers. A metric you suggest is a candidate for me to judge. Keep me on customer behavior that leads the outcome, not the business result that follows it. Ask one question at a time.
```

## Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Measuring Outcomes

**Business Outcomes:** {{business results from the Outcome Tree}}

**Product Outcome:** {{customer progress to measure}}

### Product success metrics

| Product Success Metric | Measurement Tool | Baseline Data | Q1 Update | Q2 Update | Q3 Update | Annual Update |
|---|---|---|---|---|---|---|
| {{customer behavior}} | {{tool or source}} | {{known baseline or unknown}} | {{actual}} | {{actual}} | {{actual}} | {{actual}} |

### Product health metrics

| Product Health Metric | Measurement Tool | Baseline Data | Q1 Update | Q2 Update | Q3 Update | Annual Update |
|---|---|---|---|---|---|---|
| {{operational health measure}} | {{tool or source}} | {{known baseline or unknown}} | {{actual}} | {{actual}} | {{actual}} | {{actual}} |
```

Q1, Q2, and Q3 are the Playbook's quarterly updates. Add rows for your chosen metrics. Leave updates empty until you have real measurements.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain what one metric tells me about customer progress, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore candidate types of customer behavior that could reveal progress. Explain what each would show, and leave the final metrics and targets to me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Keep customer behavior separate from the business result that follows. A suggested measure is a candidate to judge, not a number to invent.

## Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Measuring Outcomes skill](../../skills/psk-measuring-outcomes/SKILL.md) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
