---
title: Define the Riskiest Assumption
play_number: 14
play: Lo-fi Experimentation
skill: psk-lofi-experimentation
sequence: 1
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 68
  template_slide: 65
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Surface the single highest-risk assumption under your solution, tie it to a decision, and define
    what a win and a failure look like before you design anything.
  how_to_use: This is step 1 of 2. Work the steps at left, run the prompt, and commit your riskiest assumption,
    the decision, and the win condition before moving to the next page.
  guidance: "Record assumptions\nWith your team, write the assumptions that must be true for your solution\
    \ to create value for the customer and return value to the business. Drafting first is what lets the\
    \ tool widen your thinking instead of doing it.\n\nRun the prompt to converge and define \"done.“\n\
    \ Let AI raise blind spots you missed, pressure-test which assumption is riskiest, push you to name\
    \ the decision the test will inform, and make you set what a pass and a fail look like. You decide\
    \ all three.\n\nCommit to win-and-failure conditions\nLock in your riskiest assumption, the decision\
    \ it informs, and your win-and-failure condition. These set the finish line your test has to reach."
next_prompt: 02-design-lean-experiment.md
interaction: verbatim-playbook
---

# Define the Riskiest Assumption

## Playbook instructions

**Source:** Productside Playbook, slide 68. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
### Goal

Surface the single highest-risk assumption under your solution, tie it to a decision, and define what a win and a failure look like before you design anything.

### Recommended Tool Type:

Chat‑based AI tool

### How to use this page

This is step 1 of 2. Work the steps at left, run the prompt, and commit your riskiest assumption, the decision, and the win condition before moving to the next page.

#### Record assumptions

With your team, write the assumptions that must be true for your solution to create value for the customer and return value to the business. Drafting first is what lets the tool widen your thinking instead of doing it.

#### Run the prompt to converge and define "done.“

 Let AI raise blind spots you missed, pressure-test which assumption is riskiest, push you to name the decision the test will inform, and make you set what a pass and a fail look like. You decide all three.

#### Commit to win-and-failure conditions

Lock in your riskiest assumption, the decision it informs, and your win-and-failure condition. These set the finish line your test has to reach.
<!-- playbook-instructions:end -->

## Copy this Playbook prompt

```text
You are a product coach helping me find the riskiest assumption under my solution and define what "done" means for a test. I am a product manager. Do not name my assumptions for me, do not pick the riskiest, and do not set my win condition.
Widen my thinking, then make me decide.

Context: my solution, its benefits, and risks are [paste, or screenshot template 12]. The persona and problem are [paste, or screenshot Plays 06, 09, and 10].

Here is my own list of what must be true for this solution to create value for the customer and return value to the business [paste my assumptions].

Task, in this order:
1. Widen the list. Ask me what I may be taking for granted, across customer behavior, adoption, and the business. You may name candidate assumptions I missed, but mark them as candidates for me to judge, not facts.
2. Test each against the bar: is it make-or-break, is it about behavior or sentiment, could it be tested this week? Push me to cut the ones that are not.
3. Pressure-test my risk ranking. For each, ask how likely it is to be wrong and how much it costs me if it is. Make me choose the single riskiest. Do not choose for me.
4. Make me name the decision this test will inform. If I cannot say what I will do differently based on the result, tell me the test is not worth running yet.
5. Make me define "done": the specific behavior that must be observed from a customer or user a pass requires, across how many people, and what a failure looks like.

Constraints: do not rank the assumptions for me or declare a winner. Do not invent evidence or customer reactions. A candidate assumption you raise is mine to accept or reject. Ask one question at a time.
```

## Your working template

**Library-added template:** Copy this block into your chat after the Playbook prompt when you want the result in this canvas-inspired layout.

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

Start with **Guided** if you are unsure. Add one of these instructions after the prompt, or send it later to switch modes.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain why one assumption could make or break the solution, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Offer candidate questions about behavior, adoption, and business value for me to consider. Label possibilities, and leave the risk ranking and pass condition to me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You choose the riskiest assumption and the finish line. Suggested possibilities are prompts for your judgment, not evidence.

## Next steps and skill (library-added)

[Next: Design a Lean Experiment](02-design-lean-experiment.md)

### Want help with this whole Play?

A skill gives your AI assistant reusable instructions, a working template, and examples for this Productside Playbook exercise. Open the skill, choose **Download raw file**, and attach it to your chat.

[Open the Lo-fi Experimentation skill](../../skills/psk-lofi-experimentation/SKILL.md) · [How to download and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
