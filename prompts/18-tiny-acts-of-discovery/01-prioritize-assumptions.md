---
title: Prioritize Assumptions
play_number: 18
play: Tiny Acts of Discovery
skill: psk-tiny-acts-discovery
sequence: 1
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 84
  template_slide: 81
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Turn a pile of opportunities into testable assumptions, then rank them by impact and certainty
    (how much evidence you hold).
  how_to_use: This is step 1 of 2. Run it now, then re-run it whenever new evidence comes in. A living
    backlog is the point, not a one-time list.
  guidance: 'Dump your raw material

    Bring opportunities, ideas, tickets, and sales notes, plus your own first guess at the assumption
    beneath each. The mess is the starting point.


    Run the prompt to sharpen and rank

    Let the coach turn each opportunity into a testable assumption, then pressure-test where you placed
    it on impact and certainty, pushing hardest on how much evidence you really have. You set the scores.


    Commit the ranked backlog

    Lock in your prioritized assumptions, highest impact and lowest certainty first. Re-score them as
    evidence arrives, and keep the list where stakeholders can see it.'
next_prompt: 02-design-tiny-act.md
interaction: verbatim-playbook
---

# Prioritize Assumptions

> **Start here** (library-added)
>
> **You'll leave with:** what you know, what you don't, and the next small test to run.
> This page is step 1 of 2 for this Play.
>
> **Have ready:** the assumptions your team is making about customers and the solution.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

## Playbook instructions

**Source:** Productside Playbook, slide 84. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
### Goal

Turn a pile of opportunities into testable assumptions, then rank them by impact and certainty (how much evidence you hold).

### Recommended Tool Type:

Chat‑based AI tool

### How to use this page

This is step 1 of 2. Run it now, then re-run it whenever new evidence comes in. A living backlog is the point, not a one-time list.

#### Dump your raw material

Bring opportunities, ideas, tickets, and sales notes, plus your own first guess at the assumption beneath each. The mess is the starting point.

#### Run the prompt to sharpen and rank

Let the coach turn each opportunity into a testable assumption, then pressure-test where you placed it on impact and certainty, pushing hardest on how much evidence you really have. You set the scores.

#### Commit the ranked backlog

Lock in your prioritized assumptions, highest impact and lowest certainty first. Re-score them as evidence arrives, and keep the list where stakeholders can see it.
<!-- playbook-instructions:end -->

## Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me build a prioritized backlog of assumptions. I am a product manager. Do not score my certainty and do not rank the list for me. Sharpen my thinking, then make me place each item.

Context: here is my raw pile of opportunities, ideas, and signals, with my own first guess at the assumption under each [paste them].

Task:
1. For each opportunity, help me state the assumption beneath it: the thing that must be true for it to matter. If my version is vague or hides two assumptions, make me tighten it. Do not write it for me, react to mine.
2. For each assumption, ask me two questions: how much would it change my product or business decisions if it were true (impact), and how much real evidence do I already have that it is true (certainty). Push on the certainty answer, ask what the evidence is and their confidence in it.
3. Where my impact or certainty looks off given what I just told you, point at it and make me reconsider. Do not move it yourself.

Constraints: do not assign my scores or sort the backlog. The certainty rating is mine, because only I know my evidence. Do not invent signals or confidence I did not give you. Ask one question at a time.
```

## Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Tiny Acts of Discovery

| What do we know? | What do we not know? |
|---|---|
| {{facts and sources}} | {{unknowns and assumptions}} |

### Prioritize your assumptions

| Impact / Uncertainty | Low uncertainty | High uncertainty |
|---|---|---|
| **High impact** | {{assumptions you place}} | {{assumptions you place}} |
| **Low impact** | {{assumptions you place}} | {{assumptions you place}} |

**Form Your Hypotheses:** If {{action or condition}}, then {{observable result}}.

### List your tiny act of discovery

| Tiny Act of Discovery | Measure / Metric to be Collected | Assigned |
|---|---|---|
| {{smallest useful action}} | {{signal you will look for}} | {{agreed owner}} |
```

Less certainty means more uncertainty on this grid. You judge the evidence, rank assumptions, and choose the act; no results or owners are invented.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me state one assumption and explain the evidence behind my certainty, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional assumption to demonstrate impact and certainty. Then ask me to judge my own items rather than scoring or sorting them for me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Certainty depends on the evidence you actually have. You rate and order the assumptions; AI challenges the reasoning.

## Next steps and skill (library-added)

[Next: Design a Tiny Act of Discovery](02-design-tiny-act.md)

### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Tiny Acts of Discovery skill](../../skills/psk-tiny-acts-discovery/SKILL.md) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
