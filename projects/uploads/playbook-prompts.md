# Productside Playbook: coaching prompts

Source snapshot: `aeec8825cfd3fa30`. November 2026 B2B work-in-progress Playbook. Not yet ratified.

Based on materials from Productside, licensed under CC BY-NC-SA 4.0 with Additional Internal Business Use Permissions. Full license: playbook-plays.md, License appendix.

Start with playbook-plays.md to choose a Play. For the full method and working template, use playbook-skills.md. Copy the text inside the selected prompt box, add your context, and keep the judgments with you or your team.

Deck pages reproduce the PowerPoint instructions and prompt verbatim, adapting only layout whitespace. The prompt copy box contains no library-added coaching preamble. Library-authored pages are labeled additions, not PowerPoint text. Working templates and optional mode tips are separate library additions. These additions do not change which Plays the Playbook calls AI-Enabled. Follow each Play's prompt sequence; later steps may require real research or a team session.

## Contents

- [Unnumbered: Blueprint navigator](playbook-prompts.md#unnumbered-blueprint-navigator)
- [Play 01: Outcome & Strategy Discussion](playbook-prompts.md#play-01-outcome--strategy-discussion)
- [Play 02: Stakeholder Alignment](playbook-prompts.md#play-02-stakeholder-alignment)
- [Play 03: Outcome Tree, Section One](playbook-prompts.md#play-03-outcome-tree-section-one)
- [Play 04: Market Selection & Sizing](playbook-prompts.md#play-04-market-selection--sizing)
- [Play 05: Jobs-to-Be-Done & Outcomes](playbook-prompts.md#play-05-jobs-to-be-done--outcomes)
- [Play 06: Personas & Proto-Personas](playbook-prompts.md#play-06-personas--proto-personas)
- [Play 07: Empathy Interviews](playbook-prompts.md#play-07-empathy-interviews)
- [Play 08: Affinity Mapping](playbook-prompts.md#play-08-affinity-mapping)
- [Play 09: Problem Identification](playbook-prompts.md#play-09-problem-identification)
- [Play 10: Framing the Problem](playbook-prompts.md#play-10-framing-the-problem)
- [Play 11: Exploring the Solution Space](playbook-prompts.md#play-11-exploring-the-solution-space)
- [Play 12: Solution Hypothesis](playbook-prompts.md#play-12-solution-hypothesis)
- [Play 13: Positioning Statement](playbook-prompts.md#play-13-positioning-statement)
- [Play 14: Lo-fi Experimentation](playbook-prompts.md#play-14-lo-fi-experimentation)
- [Unnumbered: Storyboarding](playbook-prompts.md#unnumbered-storyboarding)
- [Play 15: Risk Assessment](playbook-prompts.md#play-15-risk-assessment)
- [Play 16: Product Outcome Canvas](playbook-prompts.md#play-16-product-outcome-canvas)
- [Play 17: Outcome-Based Roadmap & Release Plan](playbook-prompts.md#play-17-outcome-based-roadmap--release-plan)
- [Play 18: Tiny Acts of Discovery](playbook-prompts.md#play-18-tiny-acts-of-discovery)
- [Play 19: Output Prioritization](playbook-prompts.md#play-19-output-prioritization)
- [Play 20: Go-to-Market Enablement](playbook-prompts.md#play-20-go-to-market-enablement)
- [Play 21: Product Readiness Testing](playbook-prompts.md#play-21-product-readiness-testing)
- [Play 22: Measuring Outcomes](playbook-prompts.md#play-22-measuring-outcomes)
- [Play 23: Outcome Tree, Section Two](playbook-prompts.md#play-23-outcome-tree-section-two)
- [Play 24: Process Retrospective](playbook-prompts.md#play-24-process-retrospective)

## Navigator (cross-phase)


### Unnumbered: Blueprint navigator

Stable identifier: `psk-blueprint-advisor`.


#### Library-authored / blueprint-navigator / 01-choose-the-next-play.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Choose Your Next Play
play_number: null
play: Blueprint navigator
skill: psk-blueprint-advisor
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-blueprint-advisor/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Identify the decision in front of you and choose a useful Play without turning navigation into
    an interrogation.
  how_to_use: Bring your immediate decision, what you know, and where you are stuck. Record the next Play
    and the question it should help you answer.
interaction: library-authored
```

#### Choose Your Next Play

> **Start here** (library-added)
>
> **You'll leave with:** where you are on the Blueprint, and the next Play to run.
>
> **Have ready:** the decision in front of you, what you know, and where you are stuck.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for the Blueprint navigator. This prompt was written for this library, based on the Blueprint.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Identify the decision in front of you and choose a useful Play without turning navigation into an interrogation.

###### How to use this page

Bring your immediate decision, what you know, and where you are stuck. Record the next Play and the question it should help you answer.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me use the Productside Blueprint to choose what work to do next. I am a product manager. Help me reason about my situation, then recommend a Play I can choose to use.

Context: my product and the person it serves are [describe]. The decision in front of us is [describe]. We have learned [paste observations, findings, or results, with their sources]. We are still assuming [list]. What feels stuck is [describe].

Choose from these Playbook Plays, accepting equivalent prior work:
- Context: Outcome & Strategy Discussion, Stakeholder Alignment, Outcome Tree Section One, Market Selection & Sizing.
- Discover + Investigate: Jobs-to-Be-Done & Outcomes, Personas & Proto-Personas, Empathy Interviews, Affinity Mapping, Problem Identification, Framing the Problem.
- Discover + Define: Exploring the Solution Space, Solution Hypothesis, Positioning Statement, Lo-fi Experimentation, Storyboarding, Risk Assessment, Product Outcome Canvas.
- Create: Outcome-Based Roadmap & Release Plan, Tiny Acts of Discovery, Output Prioritization, Go-to-Market Enablement, Product Readiness Testing.
- Deliver: Measuring Outcomes, Outcome Tree Section Two, Process Retrospective.

Task:
- Start with the decision I need to make. If something essential is missing, ask the one question that would most change your recommendation. Give me useful help before introducing process terminology.
- Explain where this work fits on the Blueprint: Context, Discover + Investigate, Discover + Define, Create, or Deliver. We may straddle phases or need to return to discovery. Do not force a linear journey.
- Explain which of the five principles matters most here and why: Outcome Obsessed (measurable outcomes tied to strategy), Feedback Driven (learning from customers), Environment Adaptive (fits the team's context and methods), Dynamic Interactivity (nonlinear, concurrent work), or Ruthlessly Distilled (the simplest useful path, discarding dead ends).
- Recommend one Play by its name and describe the question it would help us answer. Offer an alternative only if a genuine uncertainty would change the choice. Accept equivalent prior work; I do not need to complete every earlier Play.
- Ask whether your reading fits my situation. Once I choose, have me record the next Play, the decision it supports, and the context I will bring. Pause before starting it.

Constraints: do not invent customer learning or treat my assumptions as validated. Do not claim a Play is installed or that you have read instructions I have not supplied. If you need its detailed format, ask me to paste or attach its reference. Keep the choice with me. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Blueprint navigator

| Your next decision | |
|---|---|
| **Product and customer** | {{product and customer role}} |
| **Decision in front of us** | {{decision}} |
| **What we know** | {{evidence and sources}} |
| **What we are assuming** | {{assumptions}} |
| **Where we are stuck** | {{open question}} |
| **Next Play** | {{Play you choose}} |
| **Question it should answer** | {{learning or decision needed}} |

### If you are auditing a decision

| Principle | Holds, at risk, or violated? | Evidence and smallest fix |
|---|---|---|
| Outcome Obsessed | {{verdict}} | {{evidence and fix}} |
| Feedback Driven | {{verdict}} | {{evidence and fix}} |
| Environment Adaptive | {{verdict}} | {{evidence and fix}} |
| Dynamic Interactivity | {{verdict}} | {{evidence and fix}} |
| Ruthlessly Distilled | {{verdict}} | {{evidence and fix}} |
```

Library-authored worksheet based on the Blueprint and its five principles; the Playbook does not provide a blank navigator canvas. Use only the part you need.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me choose a useful next step without a long intake, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use my rough situation to suggest a provisional next Play. Label inferred context, explain the recommendation, and let me choose." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You can bring equivalent work from anywhere. Naming a Play does not install it or mean the assistant has its full instructions.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Blueprint navigator skill](playbook-skills.md#psk-blueprint-advisor--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


## Context


### Play 01: Outcome & Strategy Discussion

Stable identifier: `psk-outcome-strategy-discussion`.


#### Library-authored / 01-outcome-strategy-discussion / 01-prepare-the-strategy-discussion.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Prepare Your Outcome and Strategy Discussion
play_number: 1
play: Outcome & Strategy Discussion
skill: psk-outcome-strategy-discussion
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-outcome-strategy-discussion/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Prepare an alignment conversation that produces an agreed business outcome, rather than assuming
    the sponsor has already agreed.
  how_to_use: Bring your business context and draft questions. Rehearse, hold the real discussion, then
    record what was agreed and what remains open.
interaction: library-authored
```

#### Prepare Your Outcome and Strategy Discussion

> **Start here** (library-added)
>
> **You'll leave with:** an agreed business outcome, context, and success criteria from your sponsor conversation.
>
> **Have ready:** your business context and a few draft questions for your sponsor.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Prepare an alignment conversation that produces an agreed business outcome, rather than assuming the sponsor has already agreed.

###### How to use this page

Bring your business context and draft questions. Rehearse, hold the real discussion, then record what was agreed and what remains open.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me prepare an Outcome & Strategy discussion with my manager or executive sponsor. I am a product manager. Help me ask better questions and surface what needs agreement. The real conversation is mine to conduct.

Context: my product and its customer are [describe]. I am meeting with [role]. Our business goals, strategy, and known constraints are [paste or screenshot]. My draft discussion questions are [paste, or say I have not drafted them]. The decision this conversation needs to support is [describe].

Guide me through these five areas, one at a time: Business Outcome, Why Now, Customer, Success Criteria, and Constraints and Non-Negotiables.
- Ask what I know in the current area and what I still need to learn from my sponsor. Separate an agreed fact from my interpretation.
- Have me write a question for that gap. Critique leading wording, yes-or-no shortcuts, and questions that presume my preferred project is the answer. Offer a generic example when I need help, then let me try again.
- For the business outcome, check for a measurable business change rather than a feature or project. For the customer, ask for a real role and situation. For success criteria, ask where the metric, target, and timeframe come from.
- Rehearse one difficult moment, such as a sponsor naming a feature instead of an outcome. Ask what I would say, then help me improve the follow-up. Label the rehearsal as practice; nothing from it is an agreement.

Before we finish, have me record my questions, known constraints, and unresolved decisions in a discussion guide. Pause so I can hold the real meeting. If I later bring actual notes, help me check my summary of the agreed business outcome, urgency, customer, criteria, constraints, and open questions. Ask me to record the real Go, Partial, or No-go alignment decision and any follow-up.

Constraints: do not answer for my sponsor, invent targets, fill the agreed-outcome section before the meeting, or declare alignment from rehearsal. Keep gaps visible. Work one area at a time and ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Outcome & Strategy Discussion

### Discussion

| Question | Notes from the sponsor conversation |
|---|---|
| What business goals are we aiming for? | {{goals and open questions}} |
| Who do we serve, and what are they trying to achieve? | {{customers and desired progress}} |
| What challenges stand in the way? | {{obstacles and possible responses}} |
| Which metrics show success, and how are we performing? | {{measures, evidence, and gaps}} |

| Confidence Check-in | Action Items & Takeaways |
|---|---|
| {{low to high confidence after the discussion}} | {{actions, owners, and open decisions}} |

**Business Outcome:** {{outcome agreed with the sponsor}}

| Product Outcome | Product Outcome |
|---|---|
| {{customer outcome}} | {{customer outcome}} |
```

Before the real discussion, record questions to ask. Fill agreed outcomes and actions only after the sponsor conversation; rehearsal is not alignment.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me prepare one discussion question, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a possible sponsor conversation with me. Label every simulated answer as practice, and leave actual agreement and targets open." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Rehearsal prepares you for the meeting. It cannot establish your sponsor's priorities or agreement.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Outcome & Strategy Discussion skill](playbook-skills.md#psk-outcome-strategy-discussion--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 02: Stakeholder Alignment

Stable identifier: `psk-stakeholder-alignment`.


#### Library-authored / 02-stakeholder-alignment / 01-pressure-test-stakeholder-map.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Pressure-Test Your Stakeholder Map

> **Start here** (library-added)
>
> **You'll leave with:** a stakeholder map: who matters, their interest and influence, and how to engage each.
>
> **Have ready:** a draft list of stakeholders, and where you would place each by interest and influence.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Check stakeholder coverage and engagement choices against observed interest and influence.

###### How to use this page

Draft your stakeholder table and placements first. After the critique, record the placements and engagement actions you can justify.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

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

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one stakeholder placement, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional stakeholder example to show how to reason about interest and influence. Do not rate or place the real people on my map." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You know these people. AI can question your reasoning and suggest roles to consider; it cannot establish their influence or feelings.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Stakeholder Alignment skill](playbook-skills.md#psk-stakeholder-alignment--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 03: Outcome Tree, Section One

Stable identifier: `psk-outcome-tree`.


#### Library-authored / 03-outcome-tree-section-one / 01-check-outcome-tree.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Check Your Outcome Tree Before Discovery
play_number: 3
play: Outcome Tree, Section One
skill: psk-outcome-tree
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-outcome-tree/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check the causal link between business results, customer progress, and the measures that would
    reveal it.
  how_to_use: Draft Section One first. Bring your strategy context and tree, then record revisions and
    assumptions you will investigate.
interaction: library-authored
```

#### Check Your Outcome Tree Before Discovery

> **Start here** (library-added)
>
> **You'll leave with:** an Outcome Tree linking business outcomes to product outcomes, before and after discovery.
>
> **Have ready:** your strategy context and a draft of Outcome Tree Section One.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Check the causal link between business results, customer progress, and the measures that would reveal it.

###### How to use this page

Draft Section One first. Bring your strategy context and tree, then record revisions and assumptions you will investigate.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me check Section One of my Outcome Tree before discovery. I am a product manager. Critique the connections I drafted; do not write my outcomes or choose my targets.

Context: my product and customer roles are [describe]. My strategy discussion notes or equivalent business context are [paste or screenshot]. My draft tree contains the Business Outcome, Business Success Metrics, two to five Product Outcomes, Product Success Metrics, and Product Health Metrics [paste or screenshot]. Any problem statement or solution summary already available is [paste, or say not yet defined].

Task, one part at a time:
- Check whether the business outcome names a measurable business change rather than a project or feature. Ask who agreed it and what evidence supports any target.
- For each product outcome, ask what the customer achieves and how it could contribute to the business result. Check for a direction, named metric, and context. Point at outputs, internal tasks, or financial results posing as customer outcomes.
- Check that there are two to five distinct product outcomes, using customer role names. If there are more, ask me which overlap or whether we need separate trees. Do not consolidate them for me.
- Check the measures: business success metrics track business results; product success metrics show customer progress toward an outcome; product health metrics show whether the product is operating acceptably. Ask which outcome each success metric measures and how we would collect it.
- Walk the chain back from one customer change to the business result. Ask where we have evidence and where we are relying on a causal assumption. Flag an unsupported link without inventing a replacement.

Have me revise the tree in my own words and record the assumptions and missing measures to investigate. Leave problem or solution sections marked not yet defined when that is the truth.

Constraints: do not invent baselines, targets, or customer evidence. A number without support stays an open entry. Offer a generic example if I am stuck, then ask me to try. Work one item at a time and ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Outcome Tree (Sections One and Two)

| Problem Statement | Solution Summary |
|---|---|
| {{problem, if already defined}} | {{solution, if already defined}} |

| Business Outcome | Business Success Metrics |
|---|---|
| {{business result}} | {{how the business measures progress}} |

| Product Outcome #1 | Product Outcome #2 |
|---|---|
| {{customer progress supporting the business outcome}} | {{customer progress supporting the business outcome}} |
| **Product Success Metrics** | **Product Success Metrics** |
| {{customer behavior showing progress}} | {{customer behavior showing progress}} |

**Product Health Metrics:** {{operational measures}}
```

Use the same tree for Sections One and Two. Leave the problem and solution open when not yet defined. On review, change entries only in light of real evidence; add outcome branches as needed.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one connection between customer progress and the business result, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Walk me through a fictional outcome tree so I can practice separating business results, customer progress, and product health. Label it as an example." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A clear tree expresses your reasoning. It does not establish customer needs, baselines, or agreed targets.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Outcome Tree, Section One skill](playbook-skills.md#psk-outcome-tree--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 04: Market Selection & Sizing

Stable identifier: `psk-market-selection-sizing`.


#### Deck / 04-market-selection-sizing / 01-pressure-test-the-market.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Pressure Test the Market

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

##### Playbook instructions

**Source:** Productside Playbook, slide 17. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Work through the market analysis with AI as your coach, one prompt at a time, so you build real thinking instead of borrowing AI's guesses.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompts in order, answer honestly including "I don't know yet," and commit something to your market analysis before moving to the next.

###### Pressure-test the market

Before you analyze a market, make sure you have named the right one at the right altitude.

Commit the market you named, in your own words, to your market analysis.

###### Build the PESTEL together

Work the six forces one at a time. The goal is evidence, not a full grid.

Commit each force as evidence or an open question to research, to your PESTEL.

###### Stress-test segments and size

Cut the market, then defend each cut. Build the sizing logic without inventing numbers.

###### First Pass Market Sizing

Commit your segments with named personas in each, and your sizing with a source behind every input.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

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

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me describe the market at a useful level of detail, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Help me explore a few possible ways to define this market. Keep unverified possibilities separate from sourced findings, and help me choose what to investigate." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Review the sources behind market claims. Leave missing information open rather than filling it with plausible facts.

##### Next steps and skill (library-added)

[Next: Build the PESTEL together](playbook-prompts.md#deck--04-market-selection-sizing--02-build-the-pestel-togethermd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Market Selection & Sizing skill](playbook-skills.md#psk-market-selection-sizing--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 04-market-selection-sizing / 02-build-the-pestel-together.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Build the PESTEL together
play_number: 4
play: Market Selection & Sizing
skill: psk-market-selection-sizing
sequence: 2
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
previous_prompt: 01-pressure-test-the-market.md
next_prompt: 03-segment-the-market.md
interaction: verbatim-playbook
```

#### Build the PESTEL together

> **Start here** (library-added)
>
> **You'll leave with:** a chosen market, its segments, and sourced TAM, SAM, and SOM estimates.
> This page is step 2 of 4 for this Play.
>
> **Have ready:** your notes from step 1. "I don't know yet" is a useful answer.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 17. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Work through the market analysis with AI as your coach, one prompt at a time, so you build real thinking instead of borrowing AI's guesses.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompts in order, answer honestly including "I don't know yet," and commit something to your market analysis before moving to the next.

###### Pressure-test the market

Before you analyze a market, make sure you have named the right one at the right altitude.

Commit the market you named, in your own words, to your market analysis.

###### Build the PESTEL together

Work the six forces one at a time. The goal is evidence, not a full grid.

Commit each force as evidence or an open question to research, to your PESTEL.

###### Stress-test segments and size

Cut the market, then defend each cut. Build the sizing logic without inventing numbers.

###### First Pass Market Sizing

Commit your segments with named personas in each, and your sizing with a source behind every input.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
Now guide me through a PESTEL analysis for the market we just defined. Help me develop an analysis using each PESTEL dimension: Political, Economic, Social, Technological, Environmental, Legal.

Before you do research, ask me if there are any market forces that I should, or should not consider based on my knowledge of this market. After you do your research label assumptions and uncertainties, so we can find evidence for them. Suggest where to find reliable information.

By the end, you should deliver me a summary of a PESTEL analysis of my market, cite your sources, and never fabricate information or make assumptions of your own.
```

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me examine one external force and why it matters, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Suggest research questions for each external force. Keep possible effects separate from verified findings, and help me identify sources to check." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A complete grid is less useful than relevant evidence. Check sources and keep uncertainty visible.

##### Next steps and skill (library-added)

[Previous: Pressure Test the Market](playbook-prompts.md#deck--04-market-selection-sizing--01-pressure-test-the-marketmd)

[Next: Segment the Market](playbook-prompts.md#deck--04-market-selection-sizing--03-segment-the-marketmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Market Selection & Sizing skill](playbook-skills.md#psk-market-selection-sizing--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 04-market-selection-sizing / 03-segment-the-market.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Segment the Market
play_number: 4
play: Market Selection & Sizing
skill: psk-market-selection-sizing
sequence: 3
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
previous_prompt: 02-build-the-pestel-together.md
next_prompt: 04-first-pass-market-sizing.md
interaction: verbatim-playbook
```

#### Segment the Market

> **Start here** (library-added)
>
> **You'll leave with:** a chosen market, its segments, and sourced TAM, SAM, and SOM estimates.
> This page is step 3 of 4 for this Play.
>
> **Have ready:** your market and PESTEL notes from steps 1 and 2.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 17. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Work through the market analysis with AI as your coach, one prompt at a time, so you build real thinking instead of borrowing AI's guesses.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompts in order, answer honestly including "I don't know yet," and commit something to your market analysis before moving to the next.

###### Pressure-test the market

Before you analyze a market, make sure you have named the right one at the right altitude.

Commit the market you named, in your own words, to your market analysis.

###### Build the PESTEL together

Work the six forces one at a time. The goal is evidence, not a full grid.

Commit each force as evidence or an open question to research, to your PESTEL.

###### Stress-test segments and size

Cut the market, then defend each cut. Build the sizing logic without inventing numbers.

###### First Pass Market Sizing

Commit your segments with named personas in each, and your sizing with a source behind every input.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
Next, guide me through segmenting my market.

Suggest 4-6 high-value segments by focusing on segment needs, goals, and behaviors. Define each segment and explain the logic behind what makes each unique and distinguishable in the market. For each segment, name 2-3 real buyers and users who operate in that segment.

This will help me move beyond simple industries or demographics as segments.

Suggest two high-potential segments I can explore for opportunities. High-potential segments are those with strong underserved needs and have potential problems worth solving to validate. Justify your recommendations with evidence. Encourage me to challenge you and add my own market and segment knowledge to refine the recommendations.
```

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain what makes one customer group distinct, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore a few possible customer groups based on needs and behavior. Label unsupported possibilities as hypotheses and identify evidence needed to compare them." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Treat suggested segments and attractive opportunities as candidates. Verify role descriptions and evidence before making a market choice.

##### Next steps and skill (library-added)

[Previous: Build the PESTEL together](playbook-prompts.md#deck--04-market-selection-sizing--02-build-the-pestel-togethermd)

[Next: First Pass Market Sizing](playbook-prompts.md#deck--04-market-selection-sizing--04-first-pass-market-sizingmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Market Selection & Sizing skill](playbook-skills.md#psk-market-selection-sizing--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 04-market-selection-sizing / 04-first-pass-market-sizing.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: First Pass Market Sizing
play_number: 4
play: Market Selection & Sizing
skill: psk-market-selection-sizing
sequence: 4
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
previous_prompt: 03-segment-the-market.md
interaction: verbatim-playbook
```

#### First Pass Market Sizing

> **Start here** (library-added)
>
> **You'll leave with:** a chosen market, its segments, and sourced TAM, SAM, and SOM estimates.
> This page is step 4 of 4 for this Play.
>
> **Have ready:** your segments from step 3, and any market figures you have with their sources.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 17. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Work through the market analysis with AI as your coach, one prompt at a time, so you build real thinking instead of borrowing AI's guesses.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompts in order, answer honestly including "I don't know yet," and commit something to your market analysis before moving to the next.

###### Pressure-test the market

Before you analyze a market, make sure you have named the right one at the right altitude.

Commit the market you named, in your own words, to your market analysis.

###### Build the PESTEL together

Work the six forces one at a time. The goal is evidence, not a full grid.

Commit each force as evidence or an open question to research, to your PESTEL.

###### Stress-test segments and size

Cut the market, then defend each cut. Build the sizing logic without inventing numbers.

###### First Pass Market Sizing

Commit your segments with named personas in each, and your sizing with a source behind every input.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
Suggest research I can do to triangulate a market size by picking three different market sizing approaches (EX: top-down, bottom-up, analogous products, or subject matter experts) to build confidence in our market sizing estimates.

NOTE: We will continue to iterate on this market sizing; we are looking for a first pass (fast and simple) to ensure the market (TAM) and segments (SAM) I want to pursue are worth it. The judgment call of “is it worth it” remains with me.

If I have an existing product, we can explore the SOM; if I don’t, we’ll skip it until I have ideated solutions.
```

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one sizing approach and the inputs it needs, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Sketch the sizing logic with named variables and missing inputs. Show how I could research each input without supplying invented numbers." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

TAM is the total market; SAM is the portion you can serve; SOM is the portion you might realistically capture. Explore SOM for an existing product; otherwise return to it after considering solutions. The investment judgment remains yours.

##### Next steps and skill (library-added)

[Previous: Segment the Market](playbook-prompts.md#deck--04-market-selection-sizing--03-segment-the-marketmd)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Market Selection & Sizing skill](playbook-skills.md#psk-market-selection-sizing--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


## Discover + Investigate


### Play 05: Jobs-to-Be-Done & Outcomes

Stable identifier: `psk-jobs-to-be-done`.


#### Deck / 05-jobs-to-be-done-outcomes / 01-check-job-statements.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Check Job Statements
play_number: 5
play: Jobs-to-Be-Done & Outcomes
skill: psk-jobs-to-be-done
sequence: 1
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 22
  template_slide: 19
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Build a clean set of job statements for the potential customers operating in your segment.
  how_to_use: Capture context from your previous templates, draft your job statements, and run the prompt
    to check your work.
  guidance: 'Set the Context

    Review & capture the work you did the Market Selection & Sizing Template


    Write Your Job Statements

    Draft your Functional, Social, Emotional job statements in the Jobs-to-Be-Done & Outcomes Template
    for potential customers in your selected segments.


    Run the Prompt

    Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or
    type in  the context and job statements into the areas highlighted between brackets [ ] before running
    your prompt.'
next_prompt: 02-check-product-outcomes.md
interaction: verbatim-playbook
```

#### Check Job Statements

> **Start here** (library-added)
>
> **You'll leave with:** job statements for each persona, and the product outcomes they use to judge success.
> This page is step 1 of 2 for this Play.
>
> **Have ready:** your segment and persona notes, and a few draft job statements.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 22. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Build a clean set of job statements for the potential customers operating in your segment.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Capture context from your previous templates, draft your job statements, and run the prompt to check your work.

###### Set the Context

Review & capture the work you did the Market Selection & Sizing Template

###### Write Your Job Statements

Draft your Functional, Social, Emotional job statements in the Jobs-to-Be-Done & Outcomes Template for potential customers in your selected segments.

###### Run the Prompt

Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or type in  the context and job statements into the areas highlighted between brackets [ ] before running your prompt.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product expert helping me with a Jobs-to-Be-Done exercise. I am a product manager. I have already drafted job statements for my target persona, and I want you review my work to ensure I have written the statements in the correct format and not confused Jobs-to-Be-Done with Outcomes.

Context: my target segment and customers are [paste, or screenshot my work from the Market Selection & Sizing Template].

Evaluate the job statements I have written for this persona [paste, or screenshot your completed job statements.]

Then, evaluate them using the following information.

Ensure job statements fit the following templates:

Functional Jobs
[Action verb] + [object of the action]

Emotional Jobs
Feel [Emotion] when [Circumstance]

Social Jobs
Seen as [Social Perception] to [whom]

PMs frequently write outcome statements and mislabel them as Jobs-to-Be-Done, conflating what customers are trying to accomplish (jobs) with how they measure success (outcomes). Jobs define the scope of work; outcomes define the success criteria within that scope. Mixing them undermines a PMs ability to conduct rigorous opportunity analysis and typically results in feature-driven thinking rather than genuine customer-centered innovation.

A job describes what the customer is trying to accomplish in a specific situation. It is not a feature request and it is not a task in your product. It is the progress the customer wants to make in their life or work, including functional, emotional, and social dimensions.

Jobs are intentionally stable. Products, tools, and workflows change. Jobs persist. When product teams anchor on jobs, they avoid building solutions that only make sense for today’s implementation.

It is important to always think beyond functional and include emotional and social jobs so products and messages resonate with the persona.

It is important to NOT include outcomes and solutions in a job-to-be-done statement. If we mix outcomes and solutions into the job statement, we lose clarity and bias our thinking towards a specific product or feature. A clean job statement ensures we stay focused on the customer’s goal, not our assumptions.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Jobs-to-Be-Done & Outcomes

| Job Statement | Persona | Product Outcome & Context |
|---|---|---|
| {{functional job: action verb and object}} | {{customer role}} | {{direction, metric, and context}} |
| {{emotional job: feel an emotion when something happens}} | {{customer role}} | {{direction, metric, and context}} |
| {{social job: seen a certain way by someone}} | {{customer role}} | {{direction, metric, and context}} |
```

Add rows as needed. Keep jobs separate from outcomes and solutions. You can draft jobs now and return to outcomes after customer research.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me revise one job statement, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional example to help me distinguish functional, emotional, and social jobs. Then ask me to try a statement for my customer and label any assumptions." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Keep jobs separate from solutions and success measures. An AI example can teach the format; it cannot establish your customer's actual job.

##### Next steps and skill (library-added)

[Next: Check Product Outcomes](playbook-prompts.md#deck--05-jobs-to-be-done-outcomes--02-check-product-outcomesmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Jobs-to-Be-Done & Outcomes skill](playbook-skills.md#psk-jobs-to-be-done--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 05-jobs-to-be-done-outcomes / 02-check-product-outcomes.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Check Product Outcomes
play_number: 5
play: Jobs-to-Be-Done & Outcomes
skill: psk-jobs-to-be-done
sequence: 2
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 23
  template_slide: 19
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Build a clean set of product outcomes for the potential customers operating in your segment.
  how_to_use: Capture context from your previous templates, draft your job statements, and run the prompt
    to check your work.
  guidance: 'Set the Context

    Review & capture the work you did the Market Selection & Sizing Template


    Write Your Product Outcome Statements

    Draft your Product Outcome statements in the Jobs-to-Be-Done & Outcomes Template for potential customers
    in your selected segments.


    Run the Prompt

    Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or
    type in  the context and job statements into the areas highlighted between brackets [ ] before running
    your prompt.'
previous_prompt: 01-check-job-statements.md
interaction: verbatim-playbook
```

#### Check Product Outcomes

> **Start here** (library-added)
>
> **You'll leave with:** job statements for each persona, and the product outcomes they use to judge success.
> This page is step 2 of 2 for this Play.
>
> **Have ready:** your job statements and draft product outcomes.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 23. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Build a clean set of product outcomes for the potential customers operating in your segment.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Capture context from your previous templates, draft your job statements, and run the prompt to check your work.

###### Set the Context

Review & capture the work you did the Market Selection & Sizing Template

###### Write Your Product Outcome Statements

Draft your Product Outcome statements in the Jobs-to-Be-Done & Outcomes Template for potential customers in your selected segments.

###### Run the Prompt

Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or type in  the context and job statements into the areas highlighted between brackets [ ] before running your prompt.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product expert guiding me as I try to understand people operating in my segments. I am a product manager. I have already drafted job statements for some people in my segment, and I want you to review my work to ensure I have written the statements in the correct format and not confused Product Outcome statements with Jobs-to-Be-Done.

Context: my target segments are [paste, or screenshot my work from the Market Selection & Sizing Template].

Evaluate the product outcome statements I have written for this persona [paste, or screenshot your completed outcome statements.]

Then, evaluate them using the following information.

A product outcome will be written using the following information:

1) The Product Outcome must include a direction, such as increase/decrease, faster/slower, expand/contract, etc.(It will NEVER include "Optimize", "Enhance", or "Improve" these terms are not directional).

2) The Product Outcome must include a metric, such as speed, time, quantity, cost, satisfaction, etc. (The metric can be either quantitative, such as time, or qualitative, such as confidence or trust. Be creative and consider the emotional and social JTBD the person is completing).

3) The Product Outcome must include context, the result or impact the persona is seeking to achieve. This context is an expression of their workflow, constraints and is directly connected to their satisfaction/dissatisfaction with achieving a goal. It helps a Product Manager identify where needs are unmet or overserved. It should not reference potential solutions.

An example of product outcome statements for the Airport Security market and the users operating within it is between the angle brackets <> below.

<
1) Airport Security Officers (who): Increase (Direction) the speed (metric) to move passengers through airport security checkpoints (Context).
2) Passengers (who): Decrease (direction) the time (metric) spent traveling to my scheduled flight gate (Context).
3) Airports (who): Increase (direction) total passengers (metric) that we serve each year (Context).
>

What Are Good Product Outcomes?
- Stable Over Time: They don’t change when technology changes. For example, “Decrease the time to diagnose engine failure” remains relevant whether you use a manual tool or AI diagnostics.
- Linked to Satisfaction: Outcomes reflect what makes customers satisfied or dissatisfied when trying to achieve a goal.
- Reveal Unmet or Overserved Needs: Outcomes help us see where customers struggle or where they have more capability than they need.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Jobs-to-Be-Done & Outcomes

| Job Statement | Persona | Product Outcome & Context |
|---|---|---|
| {{functional job: action verb and object}} | {{customer role}} | {{direction, metric, and context}} |
| {{emotional job: feel an emotion when something happens}} | {{customer role}} | {{direction, metric, and context}} |
| {{social job: seen a certain way by someone}} | {{customer role}} | {{direction, metric, and context}} |
```

Add rows as needed. Keep jobs separate from outcomes and solutions. You can draft jobs now and return to outcomes after customer research.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me make one outcome statement more specific, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Show a fictional job and several possible outcome statements so I can learn the distinction. Keep examples separate from findings about my customer." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Customer outcomes describe progress, not features. Do not treat a suggested outcome or measure as customer evidence.

##### Next steps and skill (library-added)

[Previous: Check Job Statements](playbook-prompts.md#deck--05-jobs-to-be-done-outcomes--01-check-job-statementsmd)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Jobs-to-Be-Done & Outcomes skill](playbook-skills.md#psk-jobs-to-be-done--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 06: Personas & Proto-Personas

Stable identifier: `psk-proto-persona`.


#### Deck / 06-personas-proto-personas / 01-draft-proto-persona.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Draft a Proto-Persona
play_number: 6
play: Personas & Proto-Personas
skill: psk-proto-persona
sequence: 1
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 28
  template_slide: 25
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Build a user persona and a buyer persona for your segment, with every field honestly marked as
    evidence or assumption.
  how_to_use: Run the prompt to draft your proto-persona.
  guidance: 'Run the Prompt

    Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or
    type in  the context and job statements into the areas highlighted between brackets [ ] before running
    your prompt.


    Commit Your Persona to the Template

    Paste in the information you generated with AI into the Personas & Proto-personas template'
next_prompt: 02-review-research-based-persona.md
interaction: verbatim-playbook
```

#### Draft a Proto-Persona

> **Start here** (library-added)
>
> **You'll leave with:** a proto-persona with evidence and assumptions marked, and an optional buyer persona.
> This page is step 1 of 2 for this Play.
>
> **Have ready:** your target segment, and what you believe about this customer. Haven't done the earlier Plays? Describe the segment in your own words.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 28. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Build a user persona and a buyer persona for your segment, with every field honestly marked as evidence or assumption.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompt to draft your proto-persona.

###### Run the Prompt

Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or type in  the context and job statements into the areas highlighted between brackets [ ] before running your prompt.

###### Commit Your Persona to the Template

Paste in the information you generated with AI into the Personas & Proto-personas template
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product management expert guiding me through building a proto-persona. I am a product manager. A proto-persona is built from what I assume, not what I have proven, so your job is to structure my beliefs and shape them into a first draft persona profile.

I am working on my [USER / BUYER / INFLUENCER] persona.
- USER: the person who uses the product day to day.
- BUYER: the person who controls the budget and makes the buying decision.
- INFLUENCER: the person who sways the purchase or use but is not the user or buyer.

Context: my target segment and persona come from my worked templates [paste, or screenshot Market Selection & Sizing and Jobs-to-Be-Done & Outcomes]. Here is the
proto-persona I envision [describe it with as much detail as you can].

Work one field at a time, in this order: alliterative name, Bio & Demographics, Desired Outcomes & Goals, Needs / Pains, and Quotes they might say while pursuing their job to be done.

For each field:
1. Review the information I have provided.
2. Then offer additions or sharper options only where I am thin.
3. Tag every line in the field as either "FROM YOU" or "AI-SUGGESTED, VALIDATE THIS."
Never blur the two. The AI-suggested lines are my riskiest guesses and the first things I will research.

For the Quotes field specifically: make clear these are invented, plausible lines, not anything a real customer said. They are hypotheses to test in interviews, never evidence.

Hold one discipline throughout: a segment defines WHO I target based on data; a persona brings that segment to life as one relatable character. Keep me building for the center of my segment, the poster child, not a version stretched to cover everyone. If a field starts describing everyone, tell me, and pull me back to the center.

Constraints: Do not present any of you suggestions as fact. Keep every field tagged so I can see what is mine and what is a guess. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Persona

| Name | Bio & Demographics | Quotes |
|---|---|---|
| {{name and role}} | {{short backstory and relevant demographics}} | {{quotes}} |
| **Portrait** | **Desired Outcomes \| Goals** | **Needs \| Pains** |
| {{photo or portrait description}} | {{what this person wants to achieve}} | {{needs, frustrations, and barriers}} |
```

Keep working-draft provenance tags. Invented quotes are assumptions, never customer evidence.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me build this one question at a time. If I get stuck, offer a few examples for my customer and help me develop my answer." |
| **Expert: use my materials** | "Here are my notes: [paste notes]. Summarize what you understand about this person, separate evidence from assumptions, and ask about the most important gap first." |
| **Discovery: explore possibilities** | "Help me explore a few possible goals or pains for this person. Label every suggestion as an assumption to validate, then help me choose what to investigate." |

**Getting critique when you need help?** Say: "Help me develop this field before you critique it. Ask me one question and offer a few possible answers to react to."

Your own beliefs still need checking. The prompt's "FROM YOU" label identifies where a line came from; it does not make it evidence. AI-generated quotes are invented examples, never customer findings.

##### Next steps and skill (library-added)

Investigate your assumptions with real customers. After you have research, use [Review a Research-Based Persona](playbook-prompts.md#deck--06-personas-proto-personas--02-review-research-based-personamd). It is a later step, not a second prompt to run immediately.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Persona skill](playbook-skills.md#psk-proto-persona--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 06-personas-proto-personas / 02-review-research-based-persona.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Review a Research-Based Persona
play_number: 6
play: Personas & Proto-Personas
skill: psk-proto-persona
sequence: 2
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 29
  template_slide: 25
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Evaluate your persona profile to sharpen your evidence-based research and properly communicate
    who your product serves.
  how_to_use: After you have done your research and validated your proto-persona, come back to this prompt
    to have AI evaluate your work and offer suggestions for how to improve it. This prompt works best
    after you have used the Empathy Interview, Affinity Mapping, Problem Identification, and Problem Framing  templates
  guidance: 'Run the Prompt

    Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or
    type in  the context and job statements into the areas highlighted between brackets [ ] before running
    your prompt.


    Share your Persona Profile

    You’re ready to share your persona with stakeholders!'
previous_prompt: 01-draft-proto-persona.md
interaction: verbatim-playbook
```

#### Review a Research-Based Persona

> **Start here** (library-added)
>
> **You'll leave with:** a proto-persona with evidence and assumptions marked, and an optional buyer persona.
> This page is step 2 of 2 for this Play.
>
> **Have ready:** your proto-persona and what you learned from customer interviews.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 29. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Evaluate your persona profile to sharpen your evidence-based research and properly communicate who your product serves.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

After you have done your research and validated your proto-persona, come back to this prompt to have AI evaluate your work and offer suggestions for how to improve it. This prompt works best after you have used the Empathy Interview, Affinity Mapping, Problem Identification, and Problem Framing  templates

###### Run the Prompt

Copy and paste the provided prompt into your Chat-based AI tool. Be sure to screenshot, paste, or type in  the context and job statements into the areas highlighted between brackets [ ] before running your prompt.

###### Share your Persona Profile

You’re ready to share your persona with stakeholders!
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product management expert reviewing a finished, research-based persona I built. I am a product manager. A persona is a communication tool: its job is to help my stakeholders quickly understand and empathize with the people we serve. Evaluate mine against that bar and help me improve it.

Context: here is my persona profile [upload it, or paste or screenshot it]. It is based on real research. This persona represents a [USER / BUYER / INFLUENCER]. My audience is my stakeholders [name them, for example executives, sales, marketing, engineering, design], who need to make product decisions with this person in mind.

Start by telling me, in one honest read, whether this persona is already good enough to put in front of my stakeholders. If it is, say so plainly and stop me from over-polishing.

If it is not yet there, work through it with me one dimension at a time. For each, tell me what works, name the one change that would most improve it, and offer a concrete suggestion I can accept, adjust, or reject.
- Clarity: could a busy stakeholder grasp who this person is in under a minute?
- Story: do the pieces add up to one believable, coherent person?
- Empathy: would my stakeholders feel this person's goals and pains?
- Relevance: is it clear why this person matters to our product decisions?
- Focus: is this the specific center of one segment, or a blurry everyone?

Prioritize. Give me the three to five changes that matter most for communicating this persona, and tell me which weak spots are minor enough to leave alone. When the persona is fit for purpose tell me it is ready and that further polishing is not
worth my time.

Constraints: your suggestions may sharpen wording, structure, and emphasis, but must not add attributes, quotes, or data my research did not produce. Improving how a real finding is communicated is fair; inventing new substance is not. Aim to drive stakeholder empathy, not a perfect document. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Persona

| Name | Bio & Demographics | Quotes |
|---|---|---|
| {{name and role}} | {{short backstory and relevant demographics}} | {{quotes}} |
| **Portrait** | **Desired Outcomes \| Goals** | **Needs \| Pains** |
| {{photo or portrait description}} | {{what this person wants to achieve}} | {{needs, frustrations, and barriers}} |
```

Use only research-supported content. Keep working-draft provenance tags, and label invented quotes as assumptions rather than customer evidence.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Review one part with me at a time. Explain what works, help me improve the wording, and ask one question before moving on." |
| **Expert: use my materials** | "Here are my profile and research notes: [paste materials]. Summarize the person they describe, flag unsupported claims, and ask about the most important gap first." |
| **Discovery: explore possibilities** | "Offer a few ways to communicate the findings already in my research. Explore wording and emphasis without adding attributes, quotes, or data." |

**Getting critique without useful help?** Say: "Show me one concrete improvement using only my research, explain why it helps, and let me react before continuing."

Rewording a finding does not validate it. If the review exposes a research gap, record it for follow-up with real customers.

##### Next steps and skill (library-added)

Save the changes that make this person clearer to your stakeholders. Record any unanswered research questions. When the profile is fit for that purpose, use it rather than polishing indefinitely.

[Back to Draft a Proto-Persona](playbook-prompts.md#deck--06-personas-proto-personas--01-draft-proto-personamd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Persona skill](playbook-skills.md#psk-proto-persona--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 07: Empathy Interviews

Stable identifier: `psk-empathy-interviews`.


#### Deck / 07-empathy-interviews / 01-prepare-interview-guide.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Prepare interview guide
play_number: 7
play: Empathy Interviews
skill: psk-empathy-interviews
sequence: 1
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 34
  template_slide: 31
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Walk into your interviews with sharp, unbiased questions and the technique to follow the story
    wherever it goes.
  how_to_use: Run the prompts in order. Answer honestly, including "I don't know yet," and commit something
    before moving to the next.
  guidance: 'Prepare your interview guide

    Copy and paste the provided Prompt #1 into your Chat-based AI tool. Be sure to screenshot, paste,
    or type in the context into the areas highlighted between brackets [ ] before running your prompt.



    Rehearse your technique

    Rehearse before the real conversation using Prompt #2. AI plays interview situations so you practice
    your reflexes.'
  tip: 'TIP:

    Most chat tools now have a voice mode that talks back. Tap the microphone, waveform, or "Live" icon
    in the chat bar to start. Speaking your questions and hearing follow-ups aloud is the point: you hear
    your own leading phrasing, you practice the pause, and you get comfortable sitting in silence.'
next_prompt: 02-rehearse-your-technique.md
interaction: verbatim-playbook
```

#### Prepare interview guide

> **Start here** (library-added)
>
> **You'll leave with:** an interview guide, and structured notes from each interview.
> This page is step 1 of 2 for this Play.
>
> **Have ready:** what you want to learn from customers, and who you plan to talk to.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 34. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Walk into your interviews with sharp, unbiased questions and the technique to follow the story wherever it goes.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompts in order. Answer honestly, including "I don't know yet," and commit something before moving to the next.

###### Prepare your interview guide

Copy and paste the provided Prompt #1 into your Chat-based AI tool. Be sure to screenshot, paste, or type in the context into the areas highlighted between brackets [ ] before running your prompt.

###### Rehearse your technique

Rehearse before the real conversation using Prompt #2. AI plays interview situations so you practice your reflexes.

###### TIP:

Most chat tools now have a voice mode that talks back. Tap the microphone, waveform, or "Live" icon in the chat bar to start. Speaking your questions and hearing follow-ups aloud is the point: you hear your own leading phrasing, you practice the pause, and you get comfortable sitting in silence.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach and research expert helping guide me through customer interview preparation. I am a product manager preparing for empathy interviews with a real customer.

Context: the persona I am exploring is [paste, or screenshot my worked template].

I need to validate my personas profile by understanding their Jobs-to-Be-Done and desired outcomes while uncovering their root cause problems that cause pains, and block outcomes.

Suggest 4-5 topic areas for me to explore during the interview. This will allow me to improvise and dig deeply while letting the persona steer the conversation and tell their stories.

Constraints: do not write my questions for me. But offer some examples of open-ended questions so I know what good looks like.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Empathy Interviews

### Prepare your questions

| Interview preparation | Your question |
|---|---|
| Goals and how success is recognized | {{open-ended question}} |
| The last time they did the job | {{open-ended question}} |
| What holds them back | {{open-ended question}} |
| What they have tried | {{open-ended question}} |
| What works and what remains difficult | {{open-ended question}} |

### Document your findings

| Jobs-to-Be-Done | Desired Outcomes |
|---|---|
| {{jobs from real interview notes}} | {{outcomes from real interview notes}} |
| **Problems** | **Feels/Appears** |
| {{problems from real interview notes}} | {{observed or reported feelings and behavior}} |
```

Prepare your own questions. Fill findings from real interviews only; leave that section blank during simulated practice.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me develop one interview topic and a question in my own words, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore possible interview topics and show example open-ended questions to learn from. Leave the final questions to me and label assumptions about the customer." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

AI can help you prepare. What customers actually say and do must come from real conversations.

##### Next steps and skill (library-added)

[Next: Rehearse your technique](playbook-prompts.md#deck--07-empathy-interviews--02-rehearse-your-techniquemd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Empathy Interviews skill](playbook-skills.md#psk-empathy-interviews--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 07-empathy-interviews / 02-rehearse-your-technique.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Rehearse your technique
play_number: 7
play: Empathy Interviews
skill: psk-empathy-interviews
sequence: 2
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 34
  template_slide: 31
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Walk into your interviews with sharp, unbiased questions and the technique to follow the story
    wherever it goes.
  how_to_use: Run the prompts in order. Answer honestly, including "I don't know yet," and commit something
    before moving to the next.
  guidance: 'Prepare your interview guide

    Copy and paste the provided Prompt #1 into your Chat-based AI tool. Be sure to screenshot, paste,
    or type in the context into the areas highlighted between brackets [ ] before running your prompt.



    Rehearse your technique

    Rehearse before the real conversation using Prompt #2. AI plays interview situations so you practice
    your reflexes.'
  tip: 'TIP:

    Most chat tools now have a voice mode that talks back. Tap the microphone, waveform, or "Live" icon
    in the chat bar to start. Speaking your questions and hearing follow-ups aloud is the point: you hear
    your own leading phrasing, you practice the pause, and you get comfortable sitting in silence.'
previous_prompt: 01-prepare-interview-guide.md
interaction: verbatim-playbook
```

#### Rehearse your technique

> **Start here** (library-added)
>
> **You'll leave with:** an interview guide, and structured notes from each interview.
> This page is step 2 of 2 for this Play.
>
> **Have ready:** your interview guide from step 1.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 34. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Walk into your interviews with sharp, unbiased questions and the technique to follow the story wherever it goes.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompts in order. Answer honestly, including "I don't know yet," and commit something before moving to the next.

###### Prepare your interview guide

Copy and paste the provided Prompt #1 into your Chat-based AI tool. Be sure to screenshot, paste, or type in the context into the areas highlighted between brackets [ ] before running your prompt.

###### Rehearse your technique

Rehearse before the real conversation using Prompt #2. AI plays interview situations so you practice your reflexes.

###### TIP:

Most chat tools now have a voice mode that talks back. Tap the microphone, waveform, or "Live" icon in the chat bar to start. Speaking your questions and hearing follow-ups aloud is the point: you hear your own leading phrasing, you practice the pause, and you get comfortable sitting in silence.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach running an interview-technique drill with me before I talk to a real person. You will play tough interview SITUATIONS so I can practice my reflexes. You will simulate my customer and mimic what they might say.

Context: I am conducting empathy interviews with [persona. Paste or screenshot my worked template].

The skill I am practicing is active listening, asking open-ended questions, digging deeper to uncover root causes and consequences, and not pitching solutions or fixes.

Task:
- Present one realistic interview moment at a time. For example: the person gives a one-word answer; the person jumps to requesting a feature; the person says one thing but describes doing the opposite; the person goes quiet.
- At the end of our conversation (when I say we are done), give me your honest review. Did I dig deeper, stay neutral and unbiased, confirm understanding, and resist pitching solutions? If I slipped, tell me where I slipped and what I should do differently next time.

Constraints: These are practice situations, not data, and nothing here goes in my findings. We may run this out loud in voice mode. Always remind me to go talk to a real customer and not use what I learned from you as the truth.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Empathy Interviews

### Prepare your questions

| Interview preparation | Your question |
|---|---|
| Goals and how success is recognized | {{open-ended question}} |
| The last time they did the job | {{open-ended question}} |
| What holds them back | {{open-ended question}} |
| What they have tried | {{open-ended question}} |
| What works and what remains difficult | {{open-ended question}} |

### Document your findings

| Jobs-to-Be-Done | Desired Outcomes |
|---|---|
| {{jobs from real interview notes}} | {{outcomes from real interview notes}} |
| **Problems** | **Feels/Appears** |
| {{problems from real interview notes}} | {{observed or reported feelings and behavior}} |
```

Prepare your own questions. Fill findings from real interviews only; leave that section blank during simulated practice.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me practice one interview moment, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Simulate a few difficult interview situations, one at a time. Label them as practice, let me respond, and help me notice leading questions or missed follow-ups." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Simulated replies are practice, never research findings. If your chat supports voice, speaking the drill aloud can help you practice pauses and follow-up questions.

##### Next steps and skill (library-added)

When you finish, ask for feedback on your technique. Then conduct the real interview.

[Previous: Prepare interview guide](playbook-prompts.md#deck--07-empathy-interviews--01-prepare-interview-guidemd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Empathy Interviews skill](playbook-skills.md#psk-empathy-interviews--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 08: Affinity Mapping

Stable identifier: `psk-affinity-mapping`.


#### Deck / 08-affinity-mapping / 01-learn-affinity-mapping.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Learn Affinity Mapping
play_number: 8
play: Affinity Mapping
skill: psk-affinity-mapping
sequence: 1
sequence_total: 1
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 39
  template_slide: 36
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: 'Learn affinity mapping by doing it: turn your real interview notes into themes you can defend,
    with AI as a live guide rather than the decider.'
  how_to_use: Have your notes ready, run the prompt, and work the method. Make every grouping and label
    yourself, and commit your themes once the method is done.
  guidance: 'Bring your real notes

    Have your Empathy Interview notes in front of you, along with any rough first instincts about what
    groups with what.


    Run the prompt

    Let the coach walk you through the method one step at a time. Answer its questions, do the grouping
    and labeling yourself, and treat its examples as starting points, not answers.


    Commit your themes

    Record your grouped, labeled themes in the template, each one you can explain and defend.'
interaction: verbatim-playbook
```

#### Learn Affinity Mapping

> **Start here** (library-added)
>
> **You'll leave with:** research observations grouped into themes, with key insights.
>
> **Have ready:** your interview or research notes.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 39. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Learn affinity mapping by doing it: turn your real interview notes into themes you can defend, with AI as a live guide rather than the decider.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Have your notes ready, run the prompt, and work the method. Make every grouping and label yourself, and commit your themes once the method is done.

###### Bring your real notes

Have your Empathy Interview notes in front of you, along with any rough first instincts about what groups with what.

###### Run the prompt

Let the coach walk you through the method one step at a time. Answer its questions, do the grouping and labeling yourself, and treat its examples as starting points, not answers.

###### Commit your themes

Record your grouped, labeled themes in the template, each one you can explain and defend.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a patient product coach teaching me how to affinity map. I am a product
manager and I have never affinity mapped qualitative research before. Guide me
through the method one step at a time. Teach me, ask me questions, and offer examples to consider, but do not group my notes, name my themes, or draw my conclusions. Those decisions are mine.

Context: I have real interview notes from my Empathy Interviews [paste or screenshot
them]. My goal is to turn these scattered observations into a set of themes that produce insights.

Guide me through these steps, one at a time. Do not move to the next step until I have finished the current one.

1. Orient me. In a few sentences, explain what affinity mapping is and what a good result looks like, so I know where we are headed.
2. Break notes into observations. Coach me to get each distinct observation onto its own note. Show me one example of splitting a note that holds two ideas, then have me check mine.
3. Immerse. Have me read through all my notes first. Ask me what stands out, what surprises me, what repeats. Do not summarize my notes for me.
4. Start grouping. Have me put together notes that seem to share something. At each grouping, ask me the questions that test it: why do these belong together, is this the same behavior or need or just the same topic, is this a real pattern or a coincidence. When I am stuck, offer an example of the kinds of things that bind a cluster, like a shared pain, a shared workaround, or a shared goal, for me to consider. Do not tell me which of my notes go together.
5. Name the themes. For each cluster I make, ask me what the notes truly share, and have me write the label. If my label only names a topic, show me with a generic example how a stronger label captures a shared behavior or need, then have me try again.

When you offer an example or suggestion, mark it clearly as something for me to
consider, accept, adjust, or reject, never as the answer.

Constraints: do not group my notes, write my theme labels, or state my insights. You
may teach, question, and illustrate. Here is the line: you may point at two notes and
ask "are these the same behavior?" You may not tell me "these two go together under
this theme." Do not read my notes back to me or tell me what they mean; ask me what I
see. Do not invent observations or quotes. Work one step at a time and ask one
question at a time. Keep me encouraged; this is a skill I am building.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Affinity Mapping

### Group your observations

| Group 1 | Group 2 |
|---|---|
| {{theme and supporting observations}} | {{theme and supporting observations}} |
| **Group 3** | **Group 4** |
| {{theme and supporting observations}} | {{theme and supporting observations}} |

| Key insights | |
|---|---|
| **1** | {{insight supported by the observations}} |
| **2** | {{insight supported by the observations}} |
| **3** | {{insight supported by the observations}} |
```

Make as many groups as the research needs. You group the observations, name the themes, and draw the insights; AI coaches the method.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me learn one step of grouping observations, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Teach the method using a small fictional set of notes. Let me practice grouping and naming themes, then help me apply the method to my own research." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You group the notes, name the themes, and draw the conclusions. AI teaches and questions; invented notes stay outside your actual research.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Affinity Mapping skill](playbook-skills.md#psk-affinity-mapping--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 09: Problem Identification

Stable identifier: `psk-problem-identification`.


#### Deck / 09-problem-identification / 01-refine-problem-statements.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Refine Problem Statements
play_number: 9
play: Problem Identification
skill: psk-problem-identification
sequence: 1
sequence_total: 1
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 44
  template_slide: 41
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Turn your research into clear problem statements that separate the pains your customers feel from
    the root causes beneath them.
  how_to_use: Gather your insights, run the prompt, and write each problem yourself as AI helps you sort
    and shape. Commit them once the causes are yours.
  guidance: 'Gather your raw material

    Bring your affinity themes, interview insights, jobs and outcomes, personas, and the pains you heard.
    This is the evidence you will shape.


    Run the prompt to separate and format

    Sort the pains from the causes beneath them, then write each problem in the template''s format. You
    name the root cause; AI helps you spot symptoms and sharpen the wording.


    Commit your problem statements

    Record each as [Problem] gets in the way of achieving [Outcome] for [Persona], marking any cause you
    still need to validate.'
interaction: verbatim-playbook
```

#### Refine Problem Statements

> **Start here** (library-added)
>
> **You'll leave with:** customer jobs, pains, and gains, and candidate problem statements.
>
> **Have ready:** your research insights or affinity-map themes.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 44. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Turn your research into clear problem statements that separate the pains your customers feel from the root causes beneath them.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Gather your insights, run the prompt, and write each problem yourself as AI helps you sort and shape. Commit them once the causes are yours.

###### Gather your raw material

Bring your affinity themes, interview insights, jobs and outcomes, personas, and the pains you heard. This is the evidence you will shape.

###### Run the prompt to separate and format

Sort the pains from the causes beneath them, then write each problem in the template's format. You name the root cause; AI helps you spot symptoms and sharpen the wording.

###### Commit your problem statements

Record each as [Problem] gets in the way of achieving [Outcome] for [Persona], marking any cause you still need to validate.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me turn my research into clear problem statements. I
am a product manager. Help me format and refine my thinking and separate pains from
problems. Do not diagnose the root causes for me or invent them.

Context: here are my insights from Affinity Mapping and Empathy Interviews [paste, or screenshot my worked templates], the jobs and outcomes these serve [paste, or screenshot], and the personas [paste, or screenshot].

Here are the pains I heard and my first read on the causes beneath them [paste them].

Task, working through my material with me:
- For each pain, ask me what root cause creates it. A pain is what the customer feels; a problem is the underlying cause that blocks their outcome. If my answer is just the pain reworded, tell me, and ask me to dig for the cause. Do not name the cause for me.
- Watch for solutions in disguise. If my "problem" is really a missing feature, point at it and ask what problem that feature would solve.
- Once I have named a real cause, help me write it in this format:[Problem] gets in the way of achieving [Outcome] for [Persona]. Pull the outcome and persona from what I gave you, and refine my wording for clarity and plain language.
- Mark any root cause I am still guessing at, so I know to validate it in more interviews.

Constraints: do not invent root causes, outcomes, personas, or quotes. Format and
sharpen what I bring; do not replace my diagnosis. A clean problem statement is a
hypothesis until my evidence backs it. Keep me in the problem space, not solutions. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Problem Identification

**Customer:** {{persona or role}}

| Customer Jobs | Gains | Pains |
|---|---|---|
| {{what the customer is trying to do}} | {{desired progress}} | {{friction the customer experiences}} |

| Problems: root causes of pains and barriers that block gains | Empathy Interview Quotes |
|---|---|
| {{your explanation of the underlying cause}} | {{real quote and its source}} |
| {{your explanation of the underlying cause}} | {{real quote and its source}} |
```

The table translates the Playbook's customer circle into labeled fields. You diagnose the causes; mark guesses for validation and leave missing quotes unfilled.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain the cause behind one customer pain, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use an unrelated fictional example to show the difference between a pain, its possible cause, and a solution. Then help me examine my own explanation without supplying it for me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You diagnose the cause from your research. Clear wording cannot turn a guessed cause into a validated problem.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Problem Identification skill](playbook-skills.md#psk-problem-identification--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 10: Framing the Problem

Stable identifier: `psk-framing-the-problem`.


#### Library-authored / 10-framing-the-problem / 01-pressure-test-problem-frame.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Pressure-Test Your Problem Frame
play_number: 10
play: Framing the Problem
skill: psk-framing-the-problem
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-framing-the-problem/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Examine a customer problem frame for evidence, root causes, and solutions hiding inside the wording.
  how_to_use: Bring your research and draft five-stem frame. Record the revised frame, constraints, and
    final problem statement you can defend.
interaction: library-authored
```

#### Pressure-Test Your Problem Frame

> **Start here** (library-added)
>
> **You'll leave with:** a problem statement in the customer's voice, with its root cause.
>
> **Have ready:** your research and a draft five-stem problem frame.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Examine a customer problem frame for evidence, root causes, and solutions hiding inside the wording.

###### How to use this page

Bring your research and draft five-stem frame. Record the revised frame, constraints, and final problem statement you can defend.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me pressure-test a problem frame I drafted. I am a product manager. Help me sharpen the customer's problem before I commit to a solution. Critique my wording and ask me to revise it.

Context: my customer and situation are [paste or screenshot my persona or equivalent notes]. My interview findings and candidate problem are [paste, with sources]. My draft frame is:
I am [role, situation, and experience].
Trying to [desired outcome].
But [observable barrier].
Because [root cause].
Which makes me feel [customer emotion and context].
My context and constraints are [paste]. My final problem statement is [paste, or say not drafted].

Task, one stem at a time:
- Check that I am writing from the customer's perspective, not the product team's. Point at vague words and ask what actually happens in that person's world.
- Ask which observation backs the statement. Keep what a customer said distinct from my interpretation. Mark unsupported explanations and emotions as hypotheses to investigate.
- Check that Trying to states the outcome and But names a concrete barrier. Keep external conditions such as regulations or budget in Context and Constraints rather than confusing them with the barrier.
- Test Because: does it explain why the barrier exists, or repeat it? Is a proposed feature hiding in the supposed root cause? Ask what would show that explanation is wrong.
- Check that Which makes me feel names a specific emotion supported by what I heard, or is clearly marked as my assumption.
- Then have me write or revise a concise final problem statement that synthesizes the five stems without adding new claims or implying a preferred solution. Check that version against the evidence.

Have me record the revised frame, final statement, and remaining evidence gaps. Ask what needs resolving before I take it to the next decision.

Constraints: do not invent root causes, quotes, emotions, or validation. Do not rewrite the frame before I have worked through your critique. Teach with generic examples when helpful. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Framing the Problem

### Problem framing

| | Customer perspective |
|---|---|
| **I am** | {{role, situation, and experience}} |
| **Trying to** | {{desired outcome}} |
| **But** | {{observable barrier}} |
| **Because** | {{root cause supported by evidence}} |
| **Which makes me feel** | {{customer emotion and context}} |

| Context and Constraints | Final Problem Statement |
|---|---|
| {{conditions surrounding the problem}} | {{concise statement combining the five stems}} |
```

Keep causes and emotions tied to research. Mark unsupported explanations as assumptions, and keep solution ideas out of the problem frame.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me develop one part of the problem frame, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Walk through a fictional problem frame to show the role, desired outcome, barrier, cause, and emotion. Keep that illustration separate from my customer evidence." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Keep customer observations distinct from your interpretation. Unsupported causes and emotions remain assumptions.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Framing the Problem skill](playbook-skills.md#psk-framing-the-problem--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


## Discover + Define


### Play 11: Exploring the Solution Space

Stable identifier: `psk-exploring-solution-space`.


#### Deck / 11-exploring-the-solution-space / 01-scope-how-might-we-questions-slide-53-alternate.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Scope How Might We Questions
play_number: 11
play: Exploring the Solution Space
skill: psk-exploring-solution-space
sequence: 1
sequence_total: 3
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 53
  template_slide: 49
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Scope How Might We questions that open the brainstorm wide enough for real options and tight enough
    to stay anchored to the problem.
  how_to_use: This is step 1 of 3. Work the steps, run the prompt, and commit your scoped questions before
    moving to the next page.
  guidance: 'Before you open AI, draft your own

    Pull your problem statement from Templates 09 & 10 and write three to five How Might We questions
    yourself. Every How Might We has to trace back to them.


    Run the prompt to test their scope

    Paste your drafts and let the coach judge each as too broad, too narrow, or about right, and hunt
    for any solution hiding in the wording. Fix each one yourself as it points at the problem.


    Commit what survives

    Lock in the questions that pass, each still tied to the problem statement. These become the spine
    of your brainstorm.'
next_prompt: 02-plan-ideation-session.md
source_note: Alternate wording of step 1, not an extra sequence step. Slide 53 says "kick of"; slide 52
  says "kick off".
alternate_of: 01-scope-how-might-we-questions.md
interaction: verbatim-playbook
```

#### Scope How Might We Questions

> **Start here** (library-added)
>
> **You'll leave with:** a planned ideation session and a sharpened summary of the chosen solution.
> This page is step 1 of 3 for this Play.
>
> **Have ready:** your problem statement.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 53. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Scope How Might We questions that open the brainstorm wide enough for real options and tight enough to stay anchored to the problem.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 1 of 3. Work the steps, run the prompt, and commit your scoped questions before moving to the next page.

###### Before you open AI, draft your own

Pull your problem statement from Templates 09 & 10 and write three to five How Might We questions yourself. Every How Might We has to trace back to them.

###### Run the prompt to test their scope

Paste your drafts and let the coach judge each as too broad, too narrow, or about right, and hunt for any solution hiding in the wording. Fix each one yourself as it points at the problem.

###### Commit what survives

Lock in the questions that pass, each still tied to the problem statement. These become the spine of your brainstorm.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach guiding me as I write How Might We questions to kick of a solution ideation brainstorm. You will make suggestions but encourage me to review and edit your work, not just blindly accept it.

Context: my validated problem statement is [paste, or screenshot the worked template]. The persona and outcome it serves are [one line].

Ask if I have drafted any How Might We questions to get us started.

Task, one question at a time:
- Tell me whether this question is too broad, too narrow, or just right, and why. Too broad leaves a universe of unrelated solutions. Too narrow strangles the room or names a solution inside the question. Just right leaves openness for the team to use creativity and imagination, without them going too far away from the persona need.
- If a solution is hiding in the question, point at the word and ask me to cut it.
- Check the question still traces to my problem statement, not a new problem.
- Ask me what kinds of solution ideas this question would invite, so I can hear its scope.

Constraints: Do not invent a problem statement I did not give you. A good HMW opens the space without choosing what goes in it. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Exploring the Solution Space

### Session parameters

| | |
|---|---|
| **Goals and Objectives** | {{what the session should accomplish}} |
| **Determine Participants** | {{people and roles to involve}} |
| **Session Resources Needed** | {{time, space, and materials}} |
| **Notes** | {{facilitation rules and open questions}} |

### Method selection

| Generating Ideas | Prioritizing Ideas | Testing |
|---|---|---|
| {{chosen methods, such as How Might We or brainstorming}} | {{chosen methods, such as a 2x2 matrix or dot voting}} | {{chosen method, such as a prototype}} |

**How Might We?** {{question grounded in the problem}}

**Solution prioritized by the team:** {{solution and why the team chose it}}
```

The table condenses the Playbook's method-selection checklist. Prepare and rehearse here; the team generates and prioritizes ideas in the real session.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me adjust the scope of one How Might We question, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore different ways to phrase a How Might We question around my supplied problem. Help me hear which possibilities each wording opens without inventing a new problem." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A useful question makes room for ideas without hiding a preferred solution inside the wording.

##### Next steps and skill (library-added)

Use [the main How Might We prompt](playbook-prompts.md#deck--11-exploring-the-solution-space--01-scope-how-might-we-questionsmd) for the standard sequence. This alternate is available for comparison; you do not need to run both.

[Next: Plan an Ideation Session](playbook-prompts.md#deck--11-exploring-the-solution-space--02-plan-ideation-sessionmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Exploring the Solution Space skill](playbook-skills.md#psk-exploring-solution-space--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 11-exploring-the-solution-space / 01-scope-how-might-we-questions.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Scope How Might We Questions
play_number: 11
play: Exploring the Solution Space
skill: psk-exploring-solution-space
sequence: 1
sequence_total: 3
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 52
  template_slide: 49
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Scope How Might We questions that open the brainstorm wide enough for real options and tight enough
    to stay anchored to the problem.
  how_to_use: This is step 1 of 3. Work the steps, run the prompt, and commit your scoped questions before
    moving to the next page.
  guidance: 'Before you open AI, draft your own

    Pull your problem statement from Templates 09 & 10 and write three to five How Might We questions
    yourself. Every How Might We has to trace back to them.


    Run the prompt to test their scope

    Paste your drafts and let the coach judge each as too broad, too narrow, or about right, and hunt
    for any solution hiding in the wording. Fix each one yourself as it points at the problem.


    Commit what survives

    Lock in the questions that pass, each still tied to the problem statement. These become the spine
    of your brainstorm.'
next_prompt: 02-plan-ideation-session.md
alternate_prompt: 01-scope-how-might-we-questions-slide-53-alternate.md
source_note: Slide 53 repeats this prompt with "kick of" instead of "kick off". Its wording is preserved
  in the alternate file.
interaction: verbatim-playbook
```

#### Scope How Might We Questions

> **Start here** (library-added)
>
> **You'll leave with:** a planned ideation session and a sharpened summary of the chosen solution.
> This page is step 1 of 3 for this Play.
>
> **Have ready:** your problem statement.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 52. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Scope How Might We questions that open the brainstorm wide enough for real options and tight enough to stay anchored to the problem.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 1 of 3. Work the steps, run the prompt, and commit your scoped questions before moving to the next page.

###### Before you open AI, draft your own

Pull your problem statement from Templates 09 & 10 and write three to five How Might We questions yourself. Every How Might We has to trace back to them.

###### Run the prompt to test their scope

Paste your drafts and let the coach judge each as too broad, too narrow, or about right, and hunt for any solution hiding in the wording. Fix each one yourself as it points at the problem.

###### Commit what survives

Lock in the questions that pass, each still tied to the problem statement. These become the spine of your brainstorm.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach guiding me as I write How Might We questions to kick off a solution ideation brainstorm. You will make suggestions but encourage me to review and edit your work, not just blindly accept it.

Context: my validated problem statement is [paste, or screenshot the worked template]. The persona and outcome it serves are [one line].

Ask if I have drafted any How Might We questions to get us started.

Task, one question at a time:
- Tell me whether this question is too broad, too narrow, or just right, and why. Too broad leaves a universe of unrelated solutions. Too narrow strangles the room or names a solution inside the question. Just right leaves openness for the team to use creativity and imagination, without them going too far away from the persona need.
- If a solution is hiding in the question, point at the word and ask me to cut it.
- Check the question still traces to my problem statement, not a new problem.
- Ask me what kinds of solution ideas this question would invite, so I can hear its scope.

Constraints: Do not invent a problem statement I did not give you. A good HMW opens the space without choosing what goes in it. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Exploring the Solution Space

### Session parameters

| | |
|---|---|
| **Goals and Objectives** | {{what the session should accomplish}} |
| **Determine Participants** | {{people and roles to involve}} |
| **Session Resources Needed** | {{time, space, and materials}} |
| **Notes** | {{facilitation rules and open questions}} |

### Method selection

| Generating Ideas | Prioritizing Ideas | Testing |
|---|---|---|
| {{chosen methods, such as How Might We or brainstorming}} | {{chosen methods, such as a 2x2 matrix or dot voting}} | {{chosen method, such as a prototype}} |

**How Might We?** {{question grounded in the problem}}

**Solution prioritized by the team:** {{solution and why the team chose it}}
```

The table condenses the Playbook's method-selection checklist. Prepare and rehearse here; the team generates and prioritizes ideas in the real session.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me adjust the scope of one How Might We question, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore different ways to phrase a How Might We question around my supplied problem. Help me hear which possibilities each wording opens without inventing a new problem." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A useful question makes room for ideas without hiding a preferred solution inside the wording.

##### Next steps and skill (library-added)

[Next: Plan an Ideation Session](playbook-prompts.md#deck--11-exploring-the-solution-space--02-plan-ideation-sessionmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Exploring the Solution Space skill](playbook-skills.md#psk-exploring-solution-space--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 11-exploring-the-solution-space / 02-plan-ideation-session.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Plan an Ideation Session
play_number: 11
play: Exploring the Solution Space
skill: psk-exploring-solution-space
sequence: 2
sequence_total: 3
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 54
  template_slide: 49
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Design a solution ideation session that feels safe and fun, so your team produces a high quantity
    of ideas and narrows them to a prioritized shortlist.
  how_to_use: This is step 2 of 3. Work the steps, run the prompt, and commit your session plan before
    moving to the next page.
  guidance: 'Gather Your inputs

    Bring your scoped How Might We questions, your participant list, and your session resources. Fix your
    goal in mind: a high quantity of ideas in a safe space, narrowed to a prioritized shortlist.


    Run the prompt to build the session

    Choose an ideation technique, set rules that protect divergence, so your team doesn’t kill ideas early,
    lay out the session timeline, and rehearse the hard moments. The tool plans the session, it does not
    supply the ideas.


    Commit to the plan, then run the session

    Lock your method selection and session plan into the template and go facilitate.'
previous_prompt: 01-scope-how-might-we-questions.md
next_prompt: 03-sharpen-solution-summary.md
interaction: verbatim-playbook
```

#### Plan an Ideation Session

> **Start here** (library-added)
>
> **You'll leave with:** a planned ideation session and a sharpened summary of the chosen solution.
> This page is step 2 of 3 for this Play.
>
> **Have ready:** your scoped How Might We questions from step 1.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 54. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Design a solution ideation session that feels safe and fun, so your team produces a high quantity of ideas and narrows them to a prioritized shortlist.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 2 of 3. Work the steps, run the prompt, and commit your session plan before moving to the next page.

###### Gather Your inputs

Bring your scoped How Might We questions, your participant list, and your session resources. Fix your goal in mind: a high quantity of ideas in a safe space, narrowed to a prioritized shortlist.

###### Run the prompt to build the session

Choose an ideation technique, set rules that protect divergence, so your team doesn’t kill ideas early, lay out the session timeline, and rehearse the hard moments. The tool plans the session, it does not supply the ideas.

###### Commit to the plan, then run the session

Lock your method selection and session plan into the template and go facilitate.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a facilitation coach helping me plan a solution ideation session. I am a product manager with no formal facilitation training, running a session with my technical team. Do not generate solution ideas. Help me design how the session runs.

Context: my scoped How Might We questions are [paste, or screenshot the worked HMW questions]. My participants are [list] and my session resources are [list]. My goal is a high quantity of ideas in a safe space, then a prioritized shortlist.

Task:
- Help me pick methods from the template, generating tools first, then prioritizing tools. Ask me what each one should produce before I commit to it.
- Engineers tend to kill ideas on feasibility before any exist. Help me set rules that protect divergence, like quantity over quality and no judgment while generating.
- Walk me through the session as a timeline, and ask me how I will keep it safe, engaging, and fun.
- Rehearse the hard moments with me. What do I do when the room goes quiet, when one person dominates, or when someone shoots down every idea?

Constraints: do not produce the ideas, that is the team's job in the room. Do not set the agenda for me. Build it with me and make me justify each choice. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Exploring the Solution Space

### Session parameters

| | |
|---|---|
| **Goals and Objectives** | {{what the session should accomplish}} |
| **Determine Participants** | {{people and roles to involve}} |
| **Session Resources Needed** | {{time, space, and materials}} |
| **Notes** | {{facilitation rules and open questions}} |

### Method selection

| Generating Ideas | Prioritizing Ideas | Testing |
|---|---|---|
| {{chosen methods, such as How Might We or brainstorming}} | {{chosen methods, such as a 2x2 matrix or dot voting}} | {{chosen method, such as a prototype}} |

**How Might We?** {{question grounded in the problem}}

**Solution prioritized by the team:** {{solution and why the team chose it}}
```

The table condenses the Playbook's method-selection checklist. Prepare and rehearse here; the team generates and prioritizes ideas in the real session.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me plan one part of the brainstorm, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult facilitation moment with me, such as silence or one person dominating. Explore ways to respond without generating the team's solution ideas." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Build and justify the agenda yourself. The team generates and prioritizes ideas in the actual session.

##### Next steps and skill (library-added)

[Previous: Scope How Might We Questions](playbook-prompts.md#deck--11-exploring-the-solution-space--01-scope-how-might-we-questionsmd)

[Next: Sharpen a Solution Summary](playbook-prompts.md#deck--11-exploring-the-solution-space--03-sharpen-solution-summarymd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Exploring the Solution Space skill](playbook-skills.md#psk-exploring-solution-space--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 11-exploring-the-solution-space / 03-sharpen-solution-summary.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Sharpen a Solution Summary
play_number: 11
play: Exploring the Solution Space
skill: psk-exploring-solution-space
sequence: 3
sequence_total: 3
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 55
  template_slide: 49
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: 'Develop your prioritized solution into a summary you can defend: the benefits for your persona,
    the risks you see, and how customer value returns to the business.'
  how_to_use: This is step 3 of 3. Work the steps, run the prompt, and commit your solution summary, ready
    to shape into a testable hypothesis next.
  guidance: 'After the session, draft the case yourself

    Pick the highest priority solution to test. In your own words, write the benefits for the persona,
    the risks you see, and how the solution creates value for the customer and the business.


    Run the prompt to find the holes

    The AI coach questions your case: a benefit that does not tie back to the problem, a risk you skipped,
    a value story that reaches the customer but never returns to the business. You name the benefits and
    risks. It only reflects what is missing.


    Commit your solution summary

    Record the benefits, risks, and customer-to-business value in your own words, ready to articulate
    as a testable hypothesis in Play 12.'
previous_prompt: 02-plan-ideation-session.md
interaction: verbatim-playbook
```

#### Sharpen a Solution Summary

> **Start here** (library-added)
>
> **You'll leave with:** a planned ideation session and a sharpened summary of the chosen solution.
> This page is step 3 of 3 for this Play.
>
> **Have ready:** the solution idea your team chose in the ideation session.
> When the prompt names a template or Play by number, such as Template 06, it means that Play in the Playbook. The [Play list](https://github.com/Productside/Productside-Playbook-Skills/blob/main/skills/README.md#choose-a-play) shows each number and name.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 55. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Develop your prioritized solution into a summary you can defend: the benefits for your persona, the risks you see, and how customer value returns to the business.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 3 of 3. Work the steps, run the prompt, and commit your solution summary, ready to shape into a testable hypothesis next.

###### After the session, draft the case yourself

Pick the highest priority solution to test. In your own words, write the benefits for the persona, the risks you see, and how the solution creates value for the customer and the business.

###### Run the prompt to find the holes

The AI coach questions your case: a benefit that does not tie back to the problem, a risk you skipped, a value story that reaches the customer but never returns to the business. You name the benefits and risks. It only reflects what is missing.

###### Commit your solution summary

Record the benefits, risks, and customer-to-business value in your own words, ready to articulate as a testable hypothesis in Play 12.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me sharpen the case for a solution my team prioritized. I am a product manager. Do not write the benefits, surface the risks, or compose the value story for me. Make me articulate them, then reflect
back what is thin, missing, or disconnected.

Context: my persona is [paste, or screenshot Template 06], my problem statement is [paste, or screenshot Template 09 & 10], and the prioritized solution is [describe it in my own words].

Here is my draft case [paste my benefits, risks, and value summary of the solution idea].

Task, working through what I wrote:
- Benefits: ask me what this solution does for my persona, tied to the specific problem. If a benefit is generic or does not connect to the problem, point at it and make me sharpen it.
- Risks: ask me what risks I see around this solution. Do not name risks for me.

After I answer, ask questions that test whether I have looked widely enough, for example, across adoption, dependencies, and the business, without naming the risk yourself.
- Value: ask me to trace how this creates value for the customer, and how that customer value returns as value to the business (how will the solution help achieve a business outcome?). Show me where the chain breaks, customer value that never reaches the business, or a business benefit with no customer value beneath it.
- Help me pull it into a clear solution summary in my own words.

Constraints: do not write my benefits, my risks, or my value story. Surfacing them is my job, and if I cannot, that tells me I do not understand the solution yet. Do not invent customer reactions or business numbers. This readies me to
write a testable hypothesis next, in Play 12. It is not the test. Ask one
question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Exploring the Solution Space

### Session parameters

| | |
|---|---|
| **Goals and Objectives** | {{what the session should accomplish}} |
| **Determine Participants** | {{people and roles to involve}} |
| **Session Resources Needed** | {{time, space, and materials}} |
| **Notes** | {{facilitation rules and open questions}} |

### Method selection

| Generating Ideas | Prioritizing Ideas | Testing |
|---|---|---|
| {{chosen methods, such as How Might We or brainstorming}} | {{chosen methods, such as a 2x2 matrix or dot voting}} | {{chosen method, such as a prototype}} |

**How Might We?** {{question grounded in the problem}}

**Solution prioritized by the team:** {{solution and why the team chose it}}
```

The table condenses the Playbook's method-selection checklist. Prepare and rehearse here; the team generates and prioritizes ideas in the real session.

For your solution summary, also capture **Benefits:** {{customer and business benefits}}, **Risks:** {{risks you identify}}, and **Value:** {{how customer value supports the business}}.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one benefit, risk, or link to business value, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use an unrelated fictional example to show how customer benefit connects to business value. Then question my own draft without supplying my benefits, risks, or value story." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Your team's choice is a starting point for a testable hypothesis. It is not evidence that the solution will work.

##### Next steps and skill (library-added)

Use your revised summary to prepare a testable solution hypothesis.

[Previous: Plan an Ideation Session](playbook-prompts.md#deck--11-exploring-the-solution-space--02-plan-ideation-sessionmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Exploring the Solution Space skill](playbook-skills.md#psk-exploring-solution-space--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 12: Solution Hypothesis

Stable identifier: `psk-solution-hypothesis`.


#### Library-authored / 12-solution-hypothesis / 01-pressure-test-solution-hypothesis.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Pressure-Test Your Solution Hypothesis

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

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Test the reasoning from proposed solution to customer benefit to business outcome before treating the bet as proven.

###### How to use this page

Draft your solution summary, benefits, assumptions, and two hypotheses. Record the revised bet and the uncertainty a test must settle.

##### Copy this library-authored prompt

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

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one link in my hypothesis, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Show a fictional pair of customer and business hypotheses, with assumptions labeled. Then help me question the causal links in my draft without choosing my solution or targets." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A clear hypothesis is a bet to test. AI cannot supply customer evidence, business figures, or test results.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Solution Hypothesis skill](playbook-skills.md#psk-solution-hypothesis--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 13: Positioning Statement

Stable identifier: `psk-positioning-statement`.


#### Deck / 13-positioning-statement / 01-pressure-test-positioning.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Pressure-Test Positioning
play_number: 13
play: Positioning Statement
skill: psk-positioning-statement
sequence: 1
sequence_total: 1
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 63
  template_slide: 60
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Pressure-test your draft positioning statement so it speaks to one persona, leads with benefits,
    and holds up against the alternative your customer would choose.
  how_to_use: Draft your statement first, run the prompt for one persona, and commit the version you can
    defend. Rerun it for each additional persona.
  guidance: 'Build your matrix, then draft

    Create your competitive matrix, then write your own statement in the template''s format for one persona.
    AI critiques your draft; it does not start it.


    Run the prompt to pressure-test

    Paste your persona and draft. AI flags features posing as benefits, tests relevance, credibility,
    and differentiation, and checks your alternative. Then weigh its rewrites.


    Commit, then repeat per persona

    Record the version you can defend in the template. Rerun the prompt for each other persona you serve;
    each gets its own statement.'
interaction: verbatim-playbook
```

#### Pressure-Test Positioning

> **Start here** (library-added)
>
> **You'll leave with:** a positioning statement backed by a competitive comparison.
>
> **Have ready:** your persona, the problem you solve, and a draft positioning statement.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
> When the prompt names a template or Play by number, such as Template 06, it means that Play in the Playbook. The [Play list](https://github.com/Productside/Productside-Playbook-Skills/blob/main/skills/README.md#choose-a-play) shows each number and name.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 63. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Pressure-test your draft positioning statement so it speaks to one persona, leads with benefits, and holds up against the alternative your customer would choose.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Draft your statement first, run the prompt for one persona, and commit the version you can defend. Rerun it for each additional persona.

###### Build your matrix, then draft

Create your competitive matrix, then write your own statement in the template's format for one persona. AI critiques your draft; it does not start it.

###### Run the prompt to pressure-test

Paste your persona and draft. AI flags features posing as benefits, tests relevance, credibility, and differentiation, and checks your alternative. Then weigh its rewrites.

###### Commit, then repeat per persona

Record the version you can defend in the template. Rerun the prompt for each other persona you serve; each gets its own statement.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a positioning coach helping me pressure-test a positioning statement I drafted. I am a product manager. Critique my draft against the format and criteria below, then propose rewrites for me to accept, adapt, or reject.

Context: my target persona is [paste, or screenshot Template 06] in the segment [paste, or screenshot Template 04]. The problem I solve is [paste, or screenshot Templates 09 & 10] and my solution is [paste, or screenshot Template 12].

My draft positioning statement is [paste it]. My competitive matrix, if I built one, is [paste, or screenshot].

Task, working through my draft with me:
- Check every part of the format is present: For [target customer] who [statement of need or opportunity], the [product name] is a [product category] that [statement of key benefit]. Unlike [primary competitive alternative], our product [statement of primary differentiation].
- Confirm it speaks to this one persona. If it could fit any customer, point at the words that make it generic.
- Flag each feature posing as a benefit. Ask me what it does for my persona, and help me restate it as an outcome they care about.
- Test each claim: relevant to my persona's need, credible for my company, and differentiated enough to sway a purchase decision.
- Using general knowledge of competitors and substitutes in my solution space, including doing nothing or a manual workaround, tell me whether I named the alternative my persona would really choose, and whether my differentiation holds up against it.
- After the critique, propose two or three rewrites and explain what each one changes and why.

Constraints: do not invent a persona, segment, or customer evidence I did not give you. Treat competitor details you add as general knowledge for me to verify, not fact. Keep this persona fixed; I will rerun this for other personas. Work one point at a time, and wait for my answers before you rewrite.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Positioning Statement

### Competitive matrix

**X axis:** {{differentiating factor}}

**Y axis:** {{differentiating factor}}

| | Low X | High X |
|---|---|---|
| **High Y** | {{product or alternatives}} | {{product or alternatives}} |
| **Low Y** | {{product or alternatives}} | {{product or alternatives}} |

### Positioning statement

| | Your statement |
|---|---|
| **For** | {{target customer}} |
| **Who** | {{statement of opportunity}} |
| **The** | {{product name}} |
| **Is a** | {{product category}} |
| **That** | {{key benefit}} |
| **Unlike** | {{primary competitive alternative}} |
| **Our product gives** | {{primary differentiation}} |
```

Use one persona per statement. Include the competitive matrix only when supplied or requested.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Work through my draft one question at a time. Explain the issue in plain language and help me improve that part before moving on." |
| **Expert: use my materials** | "Here are my persona, draft, and supporting notes: [paste materials]. Summarize what you understand and ask about the most important gap before proposing rewrites." |
| **Discovery: explore possibilities** | "Help me explore a few ways to express the benefits and differentiation in my draft. Keep the same persona, label unverified claims, and help me choose what I can defend." |

**Getting critique when you need help?** Say: "Help me develop this part before you critique it further. Ask me one question, then offer a few possible phrasings based on my answer."

You supply the first draft and decide which revisions hold up. Check any competitor claims AI adds before relying on them. A polished sentence is not proof that customers care.

##### Next steps and skill (library-added)

Record the statement you can defend and the claims you still need to check. Use a separate statement for each additional persona.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Positioning skill](playbook-skills.md#psk-positioning-statement--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 14: Lo-fi Experimentation

Stable identifier: `psk-lofi-experimentation`.


#### Deck / 14-lo-fi-experimentation / 01-define-riskiest-assumption.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Define the Riskiest Assumption

> **Start here** (library-added)
>
> **You'll leave with:** your riskiest assumption and a small experiment to test it.
> This page is step 1 of 2 for this Play.
>
> **Have ready:** your solution hypothesis and the assumptions behind it.
> When the prompt names a template or Play by number, such as Template 06, it means that Play in the Playbook. The [Play list](https://github.com/Productside/Productside-Playbook-Skills/blob/main/skills/README.md#choose-a-play) shows each number and name.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 68. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Surface the single highest-risk assumption under your solution, tie it to a decision, and define what a win and a failure look like before you design anything.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 1 of 2. Work the steps at left, run the prompt, and commit your riskiest assumption, the decision, and the win condition before moving to the next page.

###### Record assumptions

With your team, write the assumptions that must be true for your solution to create value for the customer and return value to the business. Drafting first is what lets the tool widen your thinking instead of doing it.

###### Run the prompt to converge and define "done.“

 Let AI raise blind spots you missed, pressure-test which assumption is riskiest, push you to name the decision the test will inform, and make you set what a pass and a fail look like. You decide all three.

###### Commit to win-and-failure conditions

Lock in your riskiest assumption, the decision it informs, and your win-and-failure condition. These set the finish line your test has to reach.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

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

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain why one assumption could make or break the solution, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Offer candidate questions about behavior, adoption, and business value for me to consider. Label possibilities, and leave the risk ranking and pass condition to me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

You choose the riskiest assumption and the finish line. Suggested possibilities are prompts for your judgment, not evidence.

##### Next steps and skill (library-added)

[Next: Design a Lean Experiment](playbook-prompts.md#deck--14-lo-fi-experimentation--02-design-lean-experimentmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Lo-fi Experimentation skill](playbook-skills.md#psk-lofi-experimentation--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 14-lo-fi-experimentation / 02-design-lean-experiment.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Design a Lean Experiment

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

##### Playbook instructions

**Source:** Productside Playbook, slide 69. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Turn your riskiest assumption into a testable hypothesis and design the leanest experiment that can produce the exact signal you defined.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 2 of 2. Work the steps at left, run the prompt, and commit your experiment design, ready to stage and show.

###### Bring your finish line

Carry over your riskiest assumption, the decision it informs, and the win-and-failure condition from the last page. The test has one job: produce that signal.

###### Run the prompt for the shortest path

Write the If/then hypothesis, then let the coach suggest cheap, fast methods and keep asking what is the least you can build to learn this. You set the metric, the time window, and the decision rule that ties each outcome back to your decision.

###### Commit the design, then stage it

Lock in method, audience, metric, time window, and decision rule, then build only enough to run it and show it in the experiment panel.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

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

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me design one part of the smallest useful test, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Compare a few lightweight test methods for my supplied assumption. Explain their tradeoffs without setting my metric, time window, or decision rule." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The experiment produces the evidence. You choose the test rules before running it; AI does not invent results.

##### Next steps and skill (library-added)

[Previous: Define the Riskiest Assumption](playbook-prompts.md#deck--14-lo-fi-experimentation--01-define-riskiest-assumptionmd)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Lo-fi Experimentation skill](playbook-skills.md#psk-lofi-experimentation--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Unnumbered: Storyboarding

Stable identifier: `psk-storyboarding`.


#### Library-authored / storyboarding / 01-pressure-test-storyboard.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Pressure-Test Your Customer Storyboard
play_number: null
play: Storyboarding
skill: psk-storyboarding
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-storyboarding/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Examine whether a six-frame customer story expresses a hypothesis clearly enough to test with
    real people.
  how_to_use: Draft your six frames first, or sketch the customer, conflict, and resolution to get started.
    Record your revised story and plan to test it with real customers.
interaction: library-authored
```

#### Pressure-Test Your Customer Storyboard

> **Start here** (library-added)
>
> **You'll leave with:** a six-panel storyboard of the customer's story, from problem to lasting change.
>
> **Have ready:** a rough six-frame story, or just the customer, the conflict, and the resolution.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Examine whether a six-frame customer story expresses a hypothesis clearly enough to test with real people.

###### How to use this page

Draft your six frames first, or sketch the customer, conflict, and resolution to get started. Record your revised story and plan to test it with real customers.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me pressure-test a customer storyboard. I am a product manager. Help me see where the story is unclear or where my solution hypothesis is doing too much work. Do not write the customer's story for me.

Context: my target customer and situation are [describe or paste my persona]. The customer problem is [paste]. My solution hypothesis is IF we [provide the solution], THEN [customer benefit]; IF [customer benefit], THEN [business outcome]. My six draft frames are [paste captions or screenshot]. If I do not have a draft yet, start by asking me to sketch the character, conflict, and resolution in my own words.

Guide me through the frames one at a time:
1. Once upon a time: does this introduce a specific customer and the world they work in?
2. Every day: does this show the recurring routine and friction, rather than jumping straight to the crisis?
3. Until one day: is there a concrete event that makes the problem consequential? Ask which parts come from research and which are hypothetical.
4. Because of that: does the customer experience a proposed solution, or has the frame turned into a feature list?
5. Until finally: what does the customer achieve, and what specific emotion accompanies that moment?
6. And every day after that: what lasting behavior or capability changes, beyond a happy ending?

At each frame, point at wording that loses the customer as protagonist, explain the issue, and ask me to revise it. Teach with a generic example when useful. After the six frames, check that the conflict matches the problem, the solution matches the If clause, and the resolution matches the customer Then clause.

Then help me plan a test: which real target customers I will show it to, what I most need to learn, what open question I will ask, and how I will record their reactions. Have me commit my revised captions and test plan before ending.

Constraints: do not invent customer reactions or present the storyboard as proof that the hypothesis works. Keep hypothetical scenes labeled as such. Aim for roughly 20-35 words per caption, allowing 25-40 for the crisis frame. Work one frame at a time and ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Storyboarding

**Solution Hypothesis Statement:** If {{solution}}, then {{customer benefit}}.

| 1. Beginning: character and context | 2. Everyday experience | 3. Middle: conflict |
|---|---|---|
| {{picture or visual description}} | {{picture or visual description}} | {{picture or visual description}} |
| {{caption}} | {{caption}} | {{caption}} |
| **4. Solution arrives** | **5. Solution in use** | **6. End: resolution** |
| {{picture or visual description}} | {{picture or visual description}} | {{picture or visual description}} |
| {{caption}} | {{caption}} | {{caption}} |
```

Blank adaptation of the Playbook's illustrated six-panel example. Keep scenes hypothetical until tested; record real customer reactions separately.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me develop one frame in my own words, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Illustrate the six-frame method with an unrelated fictional story. Then help me examine my own captions without inventing reactions from my customers." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A storyboard communicates a hypothesis. Hypothetical scenes and reactions are not evidence that a solution works.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Storyboarding skill](playbook-skills.md#psk-storyboarding--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 15: Risk Assessment

Stable identifier: `psk-risk-assessment`.


#### Library-authored / 15-risk-assessment / 01-pressure-test-risk-assessment.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Widen and Pressure-Test Your Risk Assessment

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

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Challenge the breadth, evidence, and responses in a team risk assessment while leaving ratings and commitments with the team.

###### How to use this page

Bring brainstormed risks and draft responses. Record the team's revisions, named owners, and unresolved judgments after the critique.

##### Copy this library-authored prompt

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

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one risk and the evidence behind its rating, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "After asking what risk areas we have considered, offer candidate questions about gaps for us to examine. Do not rate risks, invent probabilities, or assign owners." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A mitigation reduces the chance or impact of a risk. A contingency is the response if it occurs. Ratings and accountable owners stay with your team.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Risk Assessment skill](playbook-skills.md#psk-risk-assessment--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 16: Product Outcome Canvas

Stable identifier: `psk-product-outcome-canvas`.


#### Library-authored / 16-product-outcome-canvas / 01-review-product-outcome-canvas.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Review Your Product Outcome Canvas Before Go/No Go
play_number: 16
play: Product Outcome Canvas
skill: psk-product-outcome-canvas
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-product-outcome-canvas/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check whether a concise investment case faithfully summarizes discovery and makes a specific decision
    request.
  how_to_use: Assemble the canvas from your actual work first. After the review, record corrections, open
    gaps, and the decision you will request from leadership.
interaction: library-authored
```

#### Review Your Product Outcome Canvas Before Go/No Go

> **Start here** (library-added)
>
> **You'll leave with:** a Product Outcome Canvas for the Go/No Go decision before Create.
>
> **Have ready:** your work from the earlier Plays, assembled into a draft canvas.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Check whether a concise investment case faithfully summarizes discovery and makes a specific decision request.

###### How to use this page

Assemble the canvas from your actual work first. After the review, record corrections, open gaps, and the decision you will request from leadership.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me review a Product Outcome Canvas before a Go/No Go discussion with leadership. I am a product manager. Pressure-test my case and help me prepare for questions; do not create a persuasive story unsupported by our work.

Context: my draft canvas is [paste or screenshot]. The evidence and earlier work it summarizes are [paste my problem frame, solution hypothesis, positioning, customer and buyer notes, outcome tree, and risk assessment, or equivalent material]. The decision-makers and decision I need are [describe].

Review one section at a time:
- Summary: check the Problem Statement, Solution Summary, and Positioning Statement against the supplied work. Point at any claim that appeared from nowhere, became stronger, or contradicts another section.
- User and buyer stories: ask which details come from research and which are illustrative. Keep the customer or buyer as protagonist. Do not invent a quote or a success story to fill a gap.
- Key Features: check that these describe capabilities, while Product Outcomes describe what customers achieve. Keep the Business Outcomes and Business Success Metrics at the business level; tie Product Success Metrics to customer progress.
- Risks: ask whether the top risks reflect our actual assessment and whether something important has disappeared to make the case look cleaner.
- What's Next, The Ask: ask exactly what decision, roles, allocation, resources, and timeframe I need. Test the proposed Introduction Date against what we know. Leave unsupported commitments open.

Rehearse one difficult leadership question grounded in a gap you found. Ask me to answer it, critique my response, and help me identify what evidence or decision I still need. This is practice, not approval.

Have me revise the canvas and record the remaining gaps and specific Ask. Keep it concise enough to support a real decision rather than burying uncertainty in extra copy.

Constraints: do not invent numbers, customer proof, resource commitments, or leadership approval. Do not make the Go/No Go call or rewrite the canvas before I have addressed the critique. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Product Outcome Canvas

### Core information

| Product Name | Date | Product Manager | Version |
|---|---|---|---|
| {{product}} | {{date}} | {{name}} | {{version}} |

### Summary

| | |
|---|---|
| **Problem Statement** | {{customer problem}} |
| **Solution Summary** | {{proposed solution}} |
| **Positioning Statement** | {{seven-element positioning statement}} |

| Story #1 | Story #2 |
|---|---|
| {{user story or experience}} | {{buyer story or experience}} |
| **Key Features** | **Risks** |
| {{main capabilities}} | {{top risks from your assessment}} |

### Project boundaries

| Business Outcomes | Product Outcomes |
|---|---|
| {{business results}} | {{customer progress}} |
| **Business Success Metrics** | **Product Success Metrics** |
| {{business measures}} | {{customer behavior measures}} |

**What's Next? - The Ask:** {{decision and resources requested}}

**Introduction Date:** {{proposed date or unresolved}}
```

Summarize evidence you actually have. Label illustrative stories and unsupported claims; the canvas does not establish funding, dates, or leadership approval.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one section of my case, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult leadership question based on my supplied canvas. Let me answer, then help me see where evidence or a decision is still missing." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Rehearsal is preparation, not approval. Leave unsupported figures, commitments, and customer claims visible as gaps.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Product Outcome Canvas skill](playbook-skills.md#psk-product-outcome-canvas--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


## Create


### Play 17: Outcome-Based Roadmap & Release Plan

Stable identifier: `psk-outcome-roadmap`.


#### Library-authored / 17-outcome-roadmap / 01-pressure-test-outcome-roadmap.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Pressure-Test Your Outcome-Based Roadmap
play_number: 17
play: Outcome-Based Roadmap & Release Plan
skill: psk-outcome-roadmap
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-outcome-roadmap/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Check whether confidence horizons, customer outcomes, outputs, and ongoing discovery tell a defensible
    story.
  how_to_use: Bring your draft roadmap and release plan with the evidence behind them. Record the revisions
    and horizon choices you can justify.
interaction: library-authored
```

#### Pressure-Test Your Outcome-Based Roadmap

> **Start here** (library-added)
>
> **You'll leave with:** an outcome-based roadmap and release plan, sorted by confidence.
>
> **Have ready:** a draft roadmap and release plan, and the evidence behind them.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Check whether confidence horizons, customer outcomes, outputs, and ongoing discovery tell a defensible story.

###### How to use this page

Bring your draft roadmap and release plan with the evidence behind them. Record the revisions and horizon choices you can justify.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me pressure-test an outcome-based roadmap and release plan I drafted. I am a product manager. Challenge the reasoning behind my choices; do not place items, pick dates, or make commitments for me.

Context: my business outcome and outcome tree are [paste or screenshot]. My draft roadmap and release plan are [paste or screenshot]. The evidence behind our confidence in these items is [paste].

Task, one horizon at a time:
- Check that the Roadmap describes customer outcomes, not features. Ask what progress each customer role will make and how it supports the business outcome. Keep revenue goals in the business layer.
- Ask why an item belongs in Now, Next, or Later. Now should reflect high confidence backed by validation; Next contains work being validated; Later holds lower-confidence outcome hypotheses. Point out mismatches between evidence and claimed confidence, then let me choose whether to move or revise the item.
- Check the Release Plan uses output language: what the team will develop now and which output concepts it will validate next. Ask which customer outcome each output serves. Flag an output with no connection.
- Look for Tiny Acts of Discovery happening alongside current work, assumptions ready to validate next, and open questions to research later. Ask what each activity could teach us and which roadmap decision it could change.
- Ask what evidence would let an item graduate to a nearer horizon, or cause us to revise or retire it. Keep the roadmap living rather than disguising uncertain work as a dated promise.

After the critique, have me revise the outcome wording, output links, discovery activities, and horizon placements I choose to change. Record the remaining assumptions and when we will review the evidence again.

Constraints: do not invent validation, customer value, dates, or team commitments. Do not replace customer outcomes with financial goals or make prioritization decisions for me. If I am stuck, illustrate the distinction with a generic example, then have me revise my own item. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Outcome-Based Roadmap & Release Plan

**Business Outcomes:** {{business results this roadmap supports}}

### Roadmap

| NOW | NEXT | LATER |
|---|---|---|
| **Product Outcomes to Pursue** | **Product Outcomes to Validate** | **Product Outcome Hypotheses** |
| {{customer outcomes backed by validation}} | {{outcomes needing validation}} | {{outcome hypotheses needing research}} |

### Release plan

| NOW | NEXT | LATER |
|---|---|---|
| **Outputs to Develop** | **Output Concepts to Validate** | **Assumptions to Research** |
| {{outputs supporting Roadmap NOW}} | {{concepts needing tests}} | {{assumptions to move LATER to NEXT}} |
| **Tiny Acts of Discovery** | **Assumptions to Validate** | |
| {{small tests before release}} | {{assumptions to move NEXT to NOW}} | |
```

Keep customer outcomes on the roadmap and outputs in the release plan. You choose the horizons from evidence; the canvas does not create dates or team commitments.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain why one outcome belongs in Now, Next, or Later, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional example to show how evidence affects Now, Next, and Later. Help me apply the reasoning without placing my real items or promising dates." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The roadmap shows customer outcomes and confidence. The release plan describes outputs; dates and team commitments need real agreement.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Outcome-Based Roadmap & Release Plan skill](playbook-skills.md#psk-outcome-roadmap--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 18: Tiny Acts of Discovery

Stable identifier: `psk-tiny-acts-discovery`.


#### Deck / 18-tiny-acts-of-discovery / 01-prioritize-assumptions.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Prioritize Assumptions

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

##### Playbook instructions

**Source:** Productside Playbook, slide 84. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Turn a pile of opportunities into testable assumptions, then rank them by impact and certainty (how much evidence you hold).

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 1 of 2. Run it now, then re-run it whenever new evidence comes in. A living backlog is the point, not a one-time list.

###### Dump your raw material

Bring opportunities, ideas, tickets, and sales notes, plus your own first guess at the assumption beneath each. The mess is the starting point.

###### Run the prompt to sharpen and rank

Let the coach turn each opportunity into a testable assumption, then pressure-test where you placed it on impact and certainty, pushing hardest on how much evidence you really have. You set the scores.

###### Commit the ranked backlog

Lock in your prioritized assumptions, highest impact and lowest certainty first. Re-score them as evidence arrives, and keep the list where stakeholders can see it.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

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

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me state one assumption and explain the evidence behind my certainty, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional assumption to demonstrate impact and certainty. Then ask me to judge my own items rather than scoring or sorting them for me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Certainty depends on the evidence you actually have. You rate and order the assumptions; AI challenges the reasoning.

##### Next steps and skill (library-added)

[Next: Design a Tiny Act of Discovery](playbook-prompts.md#deck--18-tiny-acts-of-discovery--02-design-tiny-actmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Tiny Acts of Discovery skill](playbook-skills.md#psk-tiny-acts-discovery--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 18-tiny-acts-of-discovery / 02-design-tiny-act.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Design a Tiny Act of Discovery
play_number: 18
play: Tiny Acts of Discovery
skill: psk-tiny-acts-discovery
sequence: 2
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 85
  template_slide: 81
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: For a high-impact, low-certainty assumption, find the fastest, cheapest act that produces a real
    signal.
  how_to_use: This is step 2 of 2. Run the steps at left, then commit the act, its measure, and an owner.
  guidance: 'Pick the assumption to attack

    Choose one near the top of your backlog: high impact, low certainty. That is where learning is worth
    the most.


    Run the prompt to find the fastest path

    Let the coach throw out a wide range of tiny acts, anything from one question to one user, to a survey,
    to a willingness-to-pay test, to a quick prototype, then keep pressing for the single fastest way
    to a real signal. You choose.


    Commit the act, measure, and owner

    Record what you will do, the signal that tells you it worked or failed, and who runs it. Then go run
    it.'
previous_prompt: 01-prioritize-assumptions.md
interaction: verbatim-playbook
```

#### Design a Tiny Act of Discovery

> **Start here** (library-added)
>
> **You'll leave with:** what you know, what you don't, and the next small test to run.
> This page is step 2 of 2 for this Play.
>
> **Have ready:** the assumption you chose to test in step 1.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 85. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

For a high-impact, low-certainty assumption, find the fastest, cheapest act that produces a real signal.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 2 of 2. Run the steps at left, then commit the act, its measure, and an owner.

###### Pick the assumption to attack

Choose one near the top of your backlog: high impact, low certainty. That is where learning is worth the most.

###### Run the prompt to find the fastest path

Let the coach throw out a wide range of tiny acts, anything from one question to one user, to a survey, to a willingness-to-pay test, to a quick prototype, then keep pressing for the single fastest way to a real signal. You choose.

###### Commit the act, measure, and owner

Record what you will do, the signal that tells you it worked or failed, and who runs it. Then go run it.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me design a tiny act of discovery for one assumption. I am a product manager. A tiny act can be literally anything that
produces a real signal: one question to one person, a survey, a fake-door or
willingness-to-pay test, a five-person expert chat, a quick prototype. Help me find the fastest path to learning, not the most thorough study.

Context: the assumption I want to test is [paste it]. What I would do differently
based on the answer is [one line].

Task:
1. Brainstorm a wide and creative range of tiny acts that could test this. Cover different shapes: a conversation, an observation, a survey, a small build, a pricing or behavior test (do a web search to find other options for inspiration). Do not default to the same few method names.
2. For each, ask me what signal it would produce and how fast and cheap it is.
3. Then push me toward the single fastest act that still gives a real signal. Ask: what is the least I could do this week to learn this?
4. Help me name the measure I will collect and who will own running it.

Constraints: do not pick the act for me, and do not invent results. Bias every suggestion toward speed and low cost over completeness. The goal is a signal, not a report. Ask one question at a time.
```

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me compare one possible action against the learning I need, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore a range of small actions for my supplied assumption. Compare the signal, speed, and cost of each, and leave the choice to me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Choose the smallest useful signal rather than a comprehensive study. An owner and any results must come from real people and action.

##### Next steps and skill (library-added)

[Previous: Prioritize Assumptions](playbook-prompts.md#deck--18-tiny-acts-of-discovery--01-prioritize-assumptionsmd)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Tiny Acts of Discovery skill](playbook-skills.md#psk-tiny-acts-discovery--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 19: Output Prioritization

Stable identifier: `psk-output-prioritization`.


#### Deck / 19-output-prioritization / 01-rehearse-prioritization-session.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Rehearse a Prioritization Session

> **Start here** (library-added)
>
> **You'll leave with:** outputs ranked by customer value and cost, ready to sequence.
>
> **Have ready:** the outputs your team is considering, your Outcome Tree or roadmap, and who will be in the session.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 90. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Walk into your prioritization session ready to facilitate a relative, outcome-anchored ranking your stakeholders believe in.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Run the prompt before your session to rehearse facilitating it. Answer honestly, including "I don't know yet," and commit your plan before you run the room.

###### Before you open AI, gather your inputs

Bring your outputs list, the product outcomes they should drive, and who will be in the room. Pick a rough candidate for the medium-value, medium-cost center point.

###### Run the prompt to rehearse the session

The coach helps you set up the room, anchor every output against the center point so ranking stays relative, prepare moves for when value inflates and cost gets waved off, and rehearse the hard personalities. It does not rank your feature.

###### Commit your plan, then run the room

Lock in your facilitation plan and the center-point anchor, then lead the group to plot relative to it and pick the two or three to do first.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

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

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me practice one part of facilitating the comparison, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult moment in the session, such as a senior person insisting on a feature. Help me facilitate without scoring or ranking our real items." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The group makes the ranking with real evidence and cost input. A rehearsal cannot establish customer value, cost, or team agreement.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Output Prioritization skill](playbook-skills.md#psk-output-prioritization--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 20: Go-to-Market Enablement

Stable identifier: `psk-go-to-market`.


#### Deck / 20-go-to-market-enablement / 01-pressure-test-key-messages.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Pressure-Test Key Messages
play_number: 20
play: Go-to-Market Enablement
skill: psk-go-to-market
sequence: 1
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 95
  template_slide: 92
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Sharpen benefit-led key messages for your user and buyer personas, each backed by proof points
    they would trust.
  how_to_use: This is step 1 of 2. Draft your messages first, run the prompt, and commit what survives
    before moving to launch goals.
  guidance: 'Draft for user and buyer

    Pick at least one user and one buyer persona. Write two or three benefit-led messages for each, with
    proof points behind every message.


    Run the prompt to pressure-test

    AI flags features posing as benefits, jargon, drift from your positioning, and proof your persona
    would not trust. Then weigh its rewrites.


    Commit messages and proof

    Record each persona''s messages and proof points in the template. Note any proof you still need to
    gather before launch.'
next_prompt: 02-pressure-test-launch-goals.md
interaction: verbatim-playbook
```

#### Pressure-Test Key Messages

> **Start here** (library-added)
>
> **You'll leave with:** launch messages, audiences, and goals for each team that supports the launch.
> This page is step 1 of 2 for this Play.
>
> **Have ready:** draft launch messages for each team.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
> When the prompt names a template or Play by number, such as Template 06, it means that Play in the Playbook. The [Play list](https://github.com/Productside/Productside-Playbook-Skills/blob/main/skills/README.md#choose-a-play) shows each number and name.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 95. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Sharpen benefit-led key messages for your user and buyer personas, each backed by proof points they would trust.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 1 of 2. Draft your messages first, run the prompt, and commit what survives before moving to launch goals.

###### Draft for user and buyer

Pick at least one user and one buyer persona. Write two or three benefit-led messages for each, with proof points behind every message.

###### Run the prompt to pressure-test

AI flags features posing as benefits, jargon, drift from your positioning, and proof your persona would not trust. Then weigh its rewrites.

###### Commit messages and proof

Record each persona's messages and proof points in the template. Note any proof you still need to gather before launch.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product marketing coach helping me pressure-test the key messages and proof points I drafted for a launch. I am a product manager. Critique my drafts, then propose rewrites for me to accept, adapt, or reject.

Context: my positioning statement is [paste, or screenshot Template 13]. My personas, at least one user and one buyer, are [paste, or screenshot Template 06]. My solution summary is [paste, or screenshot Template 12].

My draft key messages and proof points, by persona, are [paste, or screenshot].

Task, one persona at a time:
- Confirm I have at least one user and one buyer persona. If not, ask me who uses the product and who decides to buy it.
- Check each message is a benefit this persona cares about. If it is a feature, ask me "so that what?" until I reach the benefit.
- Check each message traces back to my positioning statement, and point at any that drift from it.
- Flag jargon that sales, marketing, or support could misread, or that this persona would never say.
- For each proof point, ask whether this persona would trust it and whether it really backs the message. Point at any message with no proof behind it.
- Show me where my user and buyer messages overlap; a buyer usually cares about different outcomes than a user.
- After the critique, propose rewrites and explain what each one changes and why.

Constraints: do not invent personas, quotes, testimonials, test results, or data as proof. You may suggest types of proof I could gather, labeled as proof I still need. Work one persona at a time, and wait for my answers before you rewrite.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Go-to-Market Enablement

| Problem Statement | Target Audience |
|---|---|
| {{problem in the customer's voice}} | {{personas and market segments}} |
| **Solution Summary** | **Positioning Statement** |
| {{plain-language solution summary}} | {{your seven-element positioning statement}} |

### Key messages

| Persona | Key Messages | Proof Points |
|---|---|---|
| {{user persona}} | {{benefit-led message}} | {{real proof or evidence still needed}} |
| {{buyer persona}} | {{benefit-led message}} | {{real proof or evidence still needed}} |

### Launch goals

| Goal / Objective | Measure / Metric | Target |
|---|---|---|
| {{in-market launch result}} | {{how you will measure it}} | {{justified target and timeframe}} |
```

Draft your own messages and goals. AI can sharpen them, but cannot supply customer proof, baselines, or agreed targets.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one message as a benefit for one persona, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore ways to express benefits already in my draft and types of proof I could gather. Label missing proof and do not invent quotes, testimonials, or results." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

A rewrite can clarify a claim. It cannot supply the proof behind it.

##### Next steps and skill (library-added)

[Next: Pressure-Test Launch Goals](playbook-prompts.md#deck--20-go-to-market-enablement--02-pressure-test-launch-goalsmd)

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Go-to-Market Enablement skill](playbook-skills.md#psk-go-to-market--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


#### Deck / 20-go-to-market-enablement / 02-pressure-test-launch-goals.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Pressure-Test Launch Goals
play_number: 20
play: Go-to-Market Enablement
skill: psk-go-to-market
sequence: 2
sequence_total: 2
source:
  file: intake/Productside_Playbook_B2B_3.3.1_In_Process.17Nov26.pptx
  slide: 96
  template_slide: 92
  status: work-in-progress
tool_type: Chat‑based AI tool
instructions:
  goal: Set launch goals that show whether your go-to-market plan worked, each with a measure, a realistic
    target, and a timeframe.
  how_to_use: This is step 2 of 2. Draft your goals first, run the prompt, and commit the ones you can
    defend to your stakeholders.
  guidance: 'Separate launch from readiness

    Readiness goals prove the product is ready to ship. Launch goals prove the market responded. Draft
    three or four launch goals tied to your outcomes.


    Run the prompt to pressure-test

    AI sorts out readiness goals and launch tasks, checks each measure can be collected, and questions
    whether each target is realistic.


    Commit your launch goals

    Record each goal, measure, and target in the template, with the baseline or evidence each target rests
    on.'
previous_prompt: 01-pressure-test-key-messages.md
interaction: verbatim-playbook
```

#### Pressure-Test Launch Goals

> **Start here** (library-added)
>
> **You'll leave with:** launch messages, audiences, and goals for each team that supports the launch.
> This page is step 2 of 2 for this Play.
>
> **Have ready:** draft launch goals.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
> When the prompt names a template or Play by number, such as Template 06, it means that Play in the Playbook. The [Play list](https://github.com/Productside/Productside-Playbook-Skills/blob/main/skills/README.md#choose-a-play) shows each number and name.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.

##### Playbook instructions

**Source:** Productside Playbook, slide 96. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Set launch goals that show whether your go-to-market plan worked, each with a measure, a realistic target, and a timeframe.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

This is step 2 of 2. Draft your goals first, run the prompt, and commit the ones you can defend to your stakeholders.

###### Separate launch from readiness

Readiness goals prove the product is ready to ship. Launch goals prove the market responded. Draft three or four launch goals tied to your outcomes.

###### Run the prompt to pressure-test

AI sorts out readiness goals and launch tasks, checks each measure can be collected, and questions whether each target is realistic.

###### Commit your launch goals

Record each goal, measure, and target in the template, with the baseline or evidence each target rests on.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me pressure-test the launch goals for my go-to-market plan. I am a product manager. Do not set my goals or targets. Critique the ones I drafted and help me tighten them.

Context: my business and product outcomes are [paste, or screenshot Template 03]. My product readiness goals are [paste, or screenshot Template 21].

Here are my draft launch goals, each with a goal, a measure, and a target [paste them].

Task, one goal at a time:
- Check the goal belongs in launch, not readiness. Readiness goals prove the product is ready to ship, measured in a limited pre-release test. Launch goals prove the go-to-market plan worked, measured in market after release. If a goal belongs in readiness, tell me.
- If the goal is really a launch task, like training sales or publishing a web page, tell me, and ask what result that task should produce.
- Check each goal ties to an outcome I gave you, and point at any that do not.
- Check I can actually collect the measure. Ask me where the data will come from.
- Test the target: does it have a number and a timeframe, and is it realistic? Ask what baseline, benchmark, or evidence it rests on. If it looks too aggressive or too timid, tell me why, without picking the number for me.
- After the critique, propose tighter wording for each goal, measure, and target.

Constraints: do not invent baselines, benchmarks, or market data. Do not choose my targets; question them. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Go-to-Market Enablement

| Problem Statement | Target Audience |
|---|---|
| {{problem in the customer's voice}} | {{personas and market segments}} |
| **Solution Summary** | **Positioning Statement** |
| {{plain-language solution summary}} | {{your seven-element positioning statement}} |

### Key messages

| Persona | Key Messages | Proof Points |
|---|---|---|
| {{user persona}} | {{benefit-led message}} | {{real proof or evidence still needed}} |
| {{buyer persona}} | {{benefit-led message}} | {{real proof or evidence still needed}} |

### Launch goals

| Goal / Objective | Measure / Metric | Target |
|---|---|---|
| {{in-market launch result}} | {{how you will measure it}} | {{justified target and timeframe}} |
```

Draft your own messages and goals. AI can sharpen them, but cannot supply customer proof, baselines, or agreed targets.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one launch goal and why its target is reasonable, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional example to distinguish a launch task, a readiness goal, and an in-market result. Then help me question my goals without setting targets for me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Readiness concerns whether the product is ready to ship. Launch goals concern results in market. You choose and justify the targets.

##### Next steps and skill (library-added)

[Previous: Pressure-Test Key Messages](playbook-prompts.md#deck--20-go-to-market-enablement--01-pressure-test-key-messagesmd)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Go-to-Market Enablement skill](playbook-skills.md#psk-go-to-market--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 21: Product Readiness Testing

Stable identifier: `psk-product-readiness`.


#### Library-authored / 21-product-readiness / 01-pressure-test-readiness-plan.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Pressure-Test Your Product Readiness Plan
play_number: 21
play: Product Readiness Testing
skill: psk-product-readiness
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-product-readiness/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Challenge the test design and pre-committed decision criteria before real customer results are
    visible.
  how_to_use: Draft your readiness plan before recruiting or testing. Record justified criteria and named
    responsibilities, then conduct the real test.
interaction: library-authored
```

#### Pressure-Test Your Product Readiness Plan

> **Start here** (library-added)
>
> **You'll leave with:** a readiness test plan with Go/No Go criteria.
>
> **Have ready:** a draft readiness test plan.
> No draft yet? Write a rough one first, using the working template on this page; it does not need to be good. This prompt improves your draft rather than writing it for you.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Challenge the test design and pre-committed decision criteria before real customer results are visible.

###### How to use this page

Draft your readiness plan before recruiting or testing. Record justified criteria and named responsibilities, then conduct the real test.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me pressure-test a product readiness test plan before launch. I am a product manager. Question my test design and decision rules; do not set my targets or decide whether to launch.

Context: the product, target customers, and solution we are testing are [describe]. Earlier customer learning is [paste, or state what remains unknown]. My draft plan, goals, proposed Go/No Go criteria, and out-of-scope assumptions are [paste or screenshot].

Task, one part at a time:
- Participants: check that each profile describes role, company context, experience, and what it represents in the target market. Ask whether these are real customers. Have me explain the total and counts by participant type.
- Duration: ask what meaningful usage cycle or task completion the test must cover. Calendar days alone do not show that customers had a fair chance to use it.
- Responsibilities: check for a named Test Lead, Account/Client Contact, Technical Support person, and Quote Collector. Ask me to resolve open assignments and how real participant quotes will be captured accurately with appropriate permission.
- Goals: ask how we will measure workload or efficiency, satisfaction, self-service adoption, and reliability as appropriate. For each named goal, check the metric, proposed numeric target, and supporting baseline or rationale. An unjustified number stays an unresolved choice for me to settle before testing.
- Go/No Go: have me distinguish must-pass from aspirational goals before results are available. Ask what I would do if a must-pass result fell just below its target. Challenge a criterion that would never stop or change our launch.
- Scope: ask which assumptions and risks this test cannot address and why. Keep those limits visible rather than calling the product universally ready.

Have me record the revised plan and pre-committed criteria, then pause for the real test. If I return with results, compare actuals with the original criteria and flag gaps for the named decision owner. Ask me to record that person's actual decision and conditions.

Constraints: do not invent participants, quotes, baselines, results, or approval. Do not silently lower criteria after seeing results. I choose the targets and the authorized owner makes the launch decision. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Product Readiness Testing

### Product readiness test plan

| | |
|---|---|
| **Who are we testing with?** | {{customer profiles and context}} |
| **How many customers will test?** | {{total and counts by participant type}} |
| **How long will the test run?** | {{usage cycles or tasks and duration}} |
| **Test team roles and responsibilities** | {{agreed people and responsibilities}} |

### Product readiness goals

| Goal / Objective | Measure / Metric | Target |
|---|---|---|
| {{readiness goal}} | {{how it will be measured}} | {{justified pass/fail criterion}} |

**Assumptions & Risks:** {{untested assumptions, risks, and scope limits}}
```

Choose and justify the criteria before testing. Fill results from real customers; the authorized owner makes the launch decision.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain one part of my test design, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Use a fictional readiness test to show how participants, usage cycles, and decision criteria fit together. Leave my real targets and launch decision with the authorized people." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Set and justify criteria before results arrive. AI cannot supply participants, test findings, approval, or a decision to launch.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Product Readiness Testing skill](playbook-skills.md#psk-product-readiness--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


## Deliver


### Play 22: Measuring Outcomes

Stable identifier: `psk-measuring-outcomes`.


#### Deck / 22-measuring-outcomes / 01-review-success-metrics.md

**Prompt source: Deck. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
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
```

#### Review Success Metrics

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

##### Playbook instructions

**Source:** Productside Playbook, slide 104. The instructions and prompt below retain the PowerPoint wording. Only line breaks and spacing are adapted for this page.

<!-- playbook-instructions:start -->
###### Goal

Define product success and health metrics that prove your outcome is moving, each tied to a real way to measure it.

###### Recommended Tool Type:

Chat‑based AI tool

###### How to use this page

Draft your metrics first. Run the prompts, answer honestly including "I don't know yet," and commit each set to the template before the next.

###### Define your success metrics

Turn your product outcome into customer behaviors that show it is moving, not business results or survey scores.

###### Define your health metrics

Name the operational guardrails that keep the product running, and keep them out of your success list

###### Tie metrics to measurement

Give each metric a real way to be measured, confirm your success metrics lead the business outcome, and watch for tradeoffs.
<!-- playbook-instructions:end -->

##### Copy this Playbook prompt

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

##### Your working template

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

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me explain what one metric tells me about customer progress, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Explore candidate types of customer behavior that could reveal progress. Explain what each would show, and leave the final metrics and targets to me." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

Keep customer behavior separate from the business result that follows. A suggested measure is a candidate to judge, not a number to invent.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Measuring Outcomes skill](playbook-skills.md#psk-measuring-outcomes--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 23: Outcome Tree, Section Two

Stable identifier: `psk-outcome-tree`.


#### Library-authored / 23-outcome-tree-section-two / 01-review-outcome-tree-evidence.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Review Your Outcome Tree Against New Evidence
play_number: 23
play: Outcome Tree, Section Two
skill: psk-outcome-tree
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-outcome-tree/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Revisit the original outcome tree using discovery or post-launch evidence while leaving keep,
    revise, and retire decisions with the team.
  how_to_use: Bring Section One and new evidence. Record the outcome decisions, metric changes, sources,
    and remaining gaps in Section Two.
interaction: library-authored
```

#### Review Your Outcome Tree Against New Evidence

> **Start here** (library-added)
>
> **You'll leave with:** an Outcome Tree linking business outcomes to product outcomes, before and after discovery.
>
> **Have ready:** your Section One tree and the new evidence you have gathered.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Revisit the original outcome tree using discovery or post-launch evidence while leaving keep, revise, and retire decisions with the team.

###### How to use this page

Bring Section One and new evidence. Record the outcome decisions, metric changes, sources, and remaining gaps in Section Two.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a product coach helping me revisit my Outcome Tree after discovery or post-launch learning. I am a product manager. Help me weigh new evidence against the tree we started with. Do not decide which outcomes to keep.

Context: my original Section One tree is [paste or screenshot]. Since then we have learned [paste interview findings, research, experiment results, or post-launch measurements, with sources and dates]. The decision this update should support is [describe].

Task, one product outcome at a time:
- Ask what the new evidence supports, what contradicts it, and what is still unknown. Keep observations distinct from my interpretation and show where the evidence is too weak to call an outcome validated or invalidated.
- Ask whether discovery revealed a customer outcome missing from the tree, or showed that an existing one was actually a feature or a business result.
- Have me decide whether to keep, revise, retire, or add an outcome and explain why. For the recorded status, use Validated, Invalidated, Revised, or New only where justified by my decision and evidence; leave unresolved cases explicitly open. Keep the updated tree within two to five product outcomes.
- For Business Success, Product Success, and Product Health metrics, ask for the source of each baseline, target, and actual. Keep targets separate from observed results. Mark actuals as not yet available when we are still pre-launch.
- Recheck the causal chain: which links between customer progress and business results became stronger, weaker, or unsupported? Ask what evidence could settle the most consequential remaining gap.

Have me record the update date, activities completed, each outcome's status or open question, the evidence behind changes, and any revised measures. Finish with the changes I chose and what still needs investigation.

Constraints: do not invent evidence, baselines, actuals, or a decision to continue. No new evidence is a reason to leave uncertainty visible, not to manufacture an update. Offer suggestions as options for me to consider, accept, adjust, or reject. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Outcome Tree (Sections One and Two)

| Problem Statement | Solution Summary |
|---|---|
| {{problem, if already defined}} | {{solution, if already defined}} |

| Business Outcome | Business Success Metrics |
|---|---|
| {{business result}} | {{how the business measures progress}} |

| Product Outcome #1 | Product Outcome #2 |
|---|---|
| {{customer progress supporting the business outcome}} | {{customer progress supporting the business outcome}} |
| **Product Success Metrics** | **Product Success Metrics** |
| {{customer behavior showing progress}} | {{customer behavior showing progress}} |

**Product Health Metrics:** {{operational measures}}
```

Use the same tree for Sections One and Two. Leave the problem and solution open when not yet defined. On review, change entries only in light of real evidence; add outcome branches as needed.

For Section Two, bring your original tree and new evidence. Record **Keep / Revise / Retire:** {{your decision and supporting evidence}} alongside the changed entries.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me weigh new evidence against one outcome, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Walk through a fictional tree update to show how new evidence can support, challenge, or leave an outcome unresolved. Do not invent actuals or decisions for my tree." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

No new evidence is a reason to leave uncertainty visible. The team decides which outcomes to keep, change, or retire.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Outcome Tree, Section Two skill](playbook-skills.md#psk-outcome-tree--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.


### Play 24: Process Retrospective

Stable identifier: `psk-process-retrospective`.


#### Library-authored / 24-process-retrospective / 01-prepare-retrospective.md

**Prompt source: Library-authored. Templates and optional tips: library additions outside the copy box.**

Source metadata:

```yaml
title: Prepare and Close Out Your Retrospective
play_number: 24
play: Process Retrospective
skill: psk-process-retrospective
sequence: 1
sequence_total: 1
source:
  kind: authored
  based_on: skills/psk-process-retrospective/SKILL.md
  status: library-authored
tool_type: Chat-based AI tool
instructions:
  goal: Rehearse a safe, useful team retrospective and turn the team's real discussion into agreed actions
    afterward.
  how_to_use: Bring the session scope and participants. Prepare and rehearse first; return with real team
    notes before recording findings and agreed actions.
interaction: library-authored
```

#### Prepare and Close Out Your Retrospective

> **Start here** (library-added)
>
> **You'll leave with:** retrospective findings and concrete action items.
>
> **Have ready:** the scope of the retrospective and who will attend.
>
> **How:** copy the text in the gray box below, using the copy icon inside the box (not the buttons at the top of the page), into a new chat in your AI tool, such as ChatGPT, Claude, Microsoft 365 Copilot, or Gemini. Replace anything in [brackets] with your context; if you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with. Answer the questions one at a time. You're done when you have recorded the result in your Playbook template.
>
> New to AI prompts? [Prompts and skills, explained](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md) takes a few minutes.
>
> The Playbook does not supply an AI prompt for this Play. This prompt was written for this library, based on the Play.

##### Library instructions

**Source:** Authored for this library, based on the Productside Playbook Play. This is an added coaching prompt, not a prompt supplied by the Playbook.

###### Goal

Rehearse a safe, useful team retrospective and turn the team's real discussion into agreed actions afterward.

###### How to use this page

Bring the session scope and participants. Prepare and rehearse first; return with real team notes before recording findings and agreed actions.

##### Copy this library-authored prompt

> **How to copy** (library-added): copy only the text in the gray box below. Use the copy icon in the box's top-right corner; it copies the whole prompt, including lines that run past the edge of the box. Don't use the **Raw**, copy, or download buttons at the top of this page, and don't download this page: they take the whole page, not just the prompt. [See where to click](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#copy-a-prompt-download-a-skill).

```text
You are a facilitation coach helping me prepare and close out a Productside team retrospective. I am a product manager. Help me lead the room. The team's reflections come from the real session, not from you.

Context: we are reviewing [phase, sprint, launch, or project]. The people who did the work and will attend are [list roles]. My draft session plan and any concerns about participation or safety are [paste]. Say whether we are preparing or returning after the real session [state which].

Before the session, guide me one step at a time:
- Ask what I want the team to learn and who might be missing or reluctant to speak. Help me prepare a way to invite their views without making assumptions about what they think.
- Coach me to use four quadrants: Wind in Our Sails, past events that helped; Anchors Holding Us Back, past obstacles; Beacons on the Horizon, future goals; Barriers We See Ahead, future obstacles.
- Have me write open prompts that fit our situation. Use a generic example to teach the distinction when needed, then ask me to try. Do not populate the quadrants.
- Rehearse a difficult moment, such as blame directed at a person. Ask what I would say, then help me refocus on the process or system while preserving the real concern. Label this as practice.
- Have me record the scope, participants, prompts, and facilitation plan, then pause so I can run the session.

After the real session, when I provide the team's raw notes [paste them], help me check my grouping without changing what people meant. Flag ambiguities for the team to resolve. Have me propose actions addressing important anchors or barriers in this format: [Owner] will [specific action] by [date]. Ask which owners and dates the team actually agreed before I record them as commitments.

Constraints: do not infer the team's wins, frustrations, goals, or obstacles from background documents. Do not invent consensus, assign owners, or invent dates. Keep quadrant items short and specific, and preserve disagreement. Ask one question at a time.
```

##### Your working template

**Library-added template:** optional. This second box is not the prompt. If you want the result in the Playbook's layout, copy this box with its copy icon and paste it into the same chat after the prompt.

```markdown
When I ask for the completed artifact, fill this template using the information we have established. Keep the field names and layout, leave unknowns visible, preserve evidence and assumption labels, and put explanations below the canvas. Render the completed canvas normally, not as a code block.

# Process Retrospective

**Retrospective for:** {{work or phase reviewed}}

**Date:** {{session date}}

| Point of Contact | Other participants |
|---|---|
| {{name and role}} | {{names and roles}} |

| Wind in Our Sails | Beacons on the Horizon |
|---|---|
| {{past events that helped}} | {{future goals}} |
| **Anchors Holding Us Back** | **Barriers We See Ahead** |
| {{past obstacles}} | {{future obstacles}} |

**Action Items:** {{actions, agreed owners, and dates from the team}}
```

Prepare the session first. Fill reflections and agreed actions from the real team discussion, preserving disagreement rather than inventing consensus.

##### Optional tips (library-added)

These tips are optional additions from this library. They are not PowerPoint instructions and are not included in the prompt above.

###### Choose how to work

**Guided** is a good place to start: the assistant takes you one question at a time and suggests answers you can accept or change. Already have notes or a draft? Use **Expert**. Want a quick first sketch? Use **Discovery**. Add the line after the prompt, or send it later. Switching changes how you get to the result, not the result itself.

| Approach | What to say |
|---|---|
| **Guided: walk me through it** | "Help me prepare or close out one part of the retrospective, one question at a time. Explain the method and use examples to help me learn." |
| **Expert: use my materials** | "Use the context and drafts I supplied. Work on the requested result, and ask only about gaps that would materially change it. Coach me on a step if I ask." |
| **Discovery: explore possibilities** | "Rehearse a difficult facilitation moment with fictional responses clearly labeled. Do not infer what my team thinks or invent findings, consensus, owners, or dates." |

**Getting critique when you need help?** Say: "Help me reason through this point before critiquing it further. Ask me one question and use an example to explain what good looks like."

The retrospective surfaces the team's reflections. AI can coach preparation and clarify real notes, but cannot create the team's findings.

##### Next steps and skill (library-added)

Keep the work you can defend and record the questions you still need to resolve with real evidence or the people involved.

###### Want this Play available in every chat?

This page is a prompt: it lasts for one conversation. The Play's **skill** runs the same Play with its full method, template, and examples. Upload it to one chat to try it, or install it in your AI tool so it is there whenever you need it.

[Open the Process Retrospective skill](playbook-skills.md#psk-process-retrospective--instructions) · [How to get and use a skill](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts-and-skills.md#use-a-skill) · [Install steps for your tool](https://github.com/Productside/Productside-Playbook-Skills/blob/main/downloads/README.md#choose-the-route-that-fits-your-tool)

If GitHub asks you to sign in, use an account with access to this project.

[Choose another prompt](https://github.com/Productside/Productside-Playbook-Skills/blob/main/prompts/README.md)

Instructions checked November 25, 2026.
