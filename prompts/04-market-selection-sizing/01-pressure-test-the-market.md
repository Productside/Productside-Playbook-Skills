---
title: Pressure Test the Market
play_number: 4
play: Market Selection & Sizing
skill: psk-market-selection-sizing
sequence: 1
sequence_total: 4
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 17
  template_slide: 14
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Work through the market analysis with AI as your coach, one prompt at a time, so you build real
    thinking instead of borrowing AI's guesses.
  how_to_use: Run the prompts in order, answer honestly including "I don't know yet," and commit something
    to your market analysis before moving to the next.
  guidance: 'Pressure-test the market

    Before you analyze a market, make sure you have named the right one at the right altitude.


    Commit the market you named, in your own words, to your market analysis.


    Build the PESTEL together

    Work the six forces one at a time. The goal is evidence, not a full grid.


    Commit each force as evidence or an open question to research, to your PESTEL.


    Stress-test segments and size

    Cut the market, then defend each cut. Build the sizing logic without inventing numbers.


    First Pass Market Sizing

    Commit your segments with named personas in each, and your sizing with a source behind every input.'
next_prompt: 02-build-the-pestel-together.md
interaction: verbatim-playbook
---

# Pressure Test the Market

> **Start here** (library-added)
>
> **You'll leave with:** a chosen market, its segments, and sourced TAM, SAM, and SOM estimates.
> This page is step 1 of 4 for this Play.
>
> **Have ready:** what you know about the market so far. "I don't know yet" is a useful answer.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

## Playbook instructions

**Source:** Productside Playbook, slide 17. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
### Goal

Work through the market analysis with AI as your coach, one prompt at a time, so you build real thinking instead of borrowing AI's guesses.

### Recommended Tool Type:

Chat‑based AI tool

### How to use this page

Run the prompts in order, answer honestly including "I don't know yet," and commit something to your market analysis before moving to the next.

#### Pressure-test the market

Before you analyze a market, make sure you have named the right one at the right altitude.

Commit the market you named, in your own words, to your market analysis.

#### Build the PESTEL together

Work the six forces one at a time. The goal is evidence, not a full grid.

Commit each force as evidence or an open question to research, to your PESTEL.

#### Stress-test segments and size

Cut the market, then defend each cut. Build the sizing logic without inventing numbers.

#### First Pass Market Sizing

Commit your segments with named personas in each, and your sizing with a source behind every input.
<!-- playbook-instructions:end -->

## Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a market strategy expert who specializes in analyzing markets. I am a product manager choosing a
market to analyze. Help me get started and guide me through a market definition by finding information I can review. Always cite your sources, never fabricate information or make assumptions.

Ask me, one question at a time:
1. Think about the market you would like to explore. What problem are people trying to solve, or what are they trying to make better in this space?
2. Who has this problem (e.g. other businesses, consumers, channel partners, etc.), and when does it become important enough for them to look for help?
3. What do they do today to solve the problem, and what other options could they choose?

After my answers, attempt to define my market and ask me to confirm if your definition is good or needs iterating. After a definition is locked, pause and ask me if we should move to Prompt #2 – Build the PESTEL together.
```

## Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Market Selection & Sizing

| Market Selection | Total Addressable Market (TAM) |
|---|---|
| {{market, customer, and need}} | {{total market range, counting unit, and sources}} |

| Segment | Serviceable Addressable Market (SAM) | Serviceable Obtainable Market (SOM) |
|---|---|---|
| **1:** {{needs, behavior, users, and buyers}} | {{range, counting logic, and sources}} | {{attainable range, timeframe, and basis}} |
| **2:** {{needs, behavior, users, and buyers}} | {{range, counting logic, and sources}} | {{attainable range, timeframe, and basis}} |

### External forces to investigate

| PESTEL force | Relevant finding or question | Source |
|---|---|---|
| Political | {{finding or open question}} | {{source}} |
| Economic | {{finding or open question}} | {{source}} |
| Social | {{finding or open question}} | {{source}} |
| Technological | {{finding or open question}} | {{source}} |
| Environmental | {{finding or open question}} | {{source}} |
| Legal | {{finding or open question}} | {{source}} |
```

The PESTEL table is a companion worksheet for the Playbook's AI exercise. Source every sizing input, keep units consistent, and defer SOM for a new product until solutions have been considered.

## Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me describe the market at a useful level of detail, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Help me explore a few possible ways to define this market. Keep unverified possibilities separate from sourced findings, and help me choose what to investigate." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Review the sources behind market claims. Leave missing information open rather than filling it with plausible facts.

## Next steps and skill (library-added)

[Next: Build the PESTEL together](02-build-the-pestel-together.md)

### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Market Selection & Sizing skill](../../skills/psk-market-selection-sizing/SKILL.md) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
