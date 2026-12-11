---
title: Design a Lean Experiment
play_number: 14
play: Lo-fi Experimentation
skill: psk-lofi-experimentation
sequence: 2
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 69
  template_slide: 65
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Turn your riskiest assumption into a testable hypothesis and design the leanest experiment that
    can produce the exact signal you defined.
  how_to_use: This is step 2 of 2. Work the steps at left, run the prompt, and commit your experiment
    design, ready to stage and show.
  guidance: 'Bring your finish line

    Carry over your riskiest assumption, the decision it informs, and the win-and-failure condition from
    the last page. The test has one job: produce that signal.


    Run the prompt for the shortest path

    Write the If/then hypothesis, then let the coach suggest cheap, fast methods and keep asking what
    is the least you can build to learn this. You set the metric, the time window, and the decision rule
    that ties each outcome back to your decision.


    Commit the design, then stage it

    Lock in method, audience, metric, time window, and decision rule, then build only enough to run it
    and show it in the experiment panel.'
previous_prompt: 01-define-riskiest-assumption.md
interaction: verbatim-playbook
---

# Design a Lean Experiment

> **Start here** (library-added)
>
> **You'll leave with:** your riskiest assumption and a small experiment to test it.
> This page is step 2 of 2 for this Play.
>
> **Have ready:** the riskiest assumption you chose in step 1.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

## Playbook instructions

**Source:** Productside Playbook, slide 69. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
### Goal

Turn your riskiest assumption into a testable hypothesis and design the leanest experiment that can produce the exact signal you defined.

### Recommended Tool Type:

Chat‑based AI tool

### How to use this page

This is step 2 of 2. Work the steps at left, run the prompt, and commit your experiment design, ready to stage and show.

#### Bring your finish line

Carry over your riskiest assumption, the decision it informs, and the win-and-failure condition from the last page. The test has one job: produce that signal.

#### Run the prompt for the shortest path

Write the If/then hypothesis, then let the coach suggest cheap, fast methods and keep asking what is the least you can build to learn this. You set the metric, the time window, and the decision rule that ties each outcome back to your decision.

#### Commit the design, then stage it

Lock in method, audience, metric, time window, and decision rule, then build only enough to run it and show it in the experiment panel.
<!-- playbook-instructions:end -->

## Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product expert guiding me as I design the smallest, fastest test for one assumption. I am a product manager. Suggest lean methods, but do not set my metric, my time window, or my decision rule. Keep pushing me toward the least I can build.

Context: my riskiest assumption is [paste]. The decision it informs is [paste]. My win condition is [paste] and failure looks like [paste].

Task:
1. Help me write a hypothesis as If/then, where the "then" predicts a behavior I can observe, not a feature I would build. Make me fix it if it predicts a feature.
2. Suggest two or three lightweight ways to test it, such as Wizard-of-Oz, concierge, fake door, vibe coded prototype or explainer video (do a web search for additional ideas). For each, ask: what is the least I could build to get a real signal? Steer me away from anything that looks like a working version of the product.
3. Help me define the rest of the design, where I decide each one: audience and how I will recruit, the metric that maps to my win condition, the time window with a real end, and the decision rule for what I do if I meet, miss, or exceed it.
4. Check the whole design against my finish line: would this test settle my decision? Does it give my customer/user the ability to demonstrate the behaviors I want to observe? If not, show me where it falls short.

Constraints: do not set my metric, time window, or decision rule, those are mine. Do not invent results. Every method you suggest must be cheaper and faster than building the real thing. The experiment produces the evidence, you do not. Ask one
question at a time.
```

## Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Lo-fi Experimentation

| Key Assumptions | Visual or detailed text for your experiment |
|---|---|
| {{assumptions the solution depends on}} | {{what the customer will see, do, or respond to}} |
| **Hypothesis Statement** | |
| If {{test stimulus}}, then {{observable behavior you expect}}. | {{sketch, script, or prototype description}} |
| **Design Experiment** | |
| {{method, audience, measure, time window, and decision rule}} | {{details needed to run the test}} |
```

Choose the assumption and define the pass/fail conditions before running the test. The experiment supplies the evidence; AI does not invent results.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me design one part of the smallest useful test, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Compare a few lightweight test methods for my supplied assumption. Explain their tradeoffs without setting my metric, time window, or decision rule." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The experiment produces the evidence. You choose the test rules before running it; AI does not invent results.

## Next steps and skill (library-added)

[Previous: Define the Riskiest Assumption](01-define-riskiest-assumption.md)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Lo-fi Experimentation skill](../../skills/psk-lofi-experimentation/SKILL.md) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
