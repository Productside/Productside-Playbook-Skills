# Copy and paste prompts

Choose a task below, open its first prompt, and copy the text inside the box into a new chat in your AI tool. Replace bracketed placeholders, such as [your product], with your own context. Nothing to install, and no GitHub experience needed.

**A prompt is the place to start with any Play.** It lasts for one conversation. A skill runs the same Play and can be installed so it is available in every chat. [Prompts and skills, explained](../prompts-and-skills.md) covers when to use each.

Before you paste, decide what you want to leave with, such as a stakeholder map or a first persona, and say so in your first message.

On the prompt page, find the gray box under **Copy this Playbook prompt** (or **Copy this library-authored prompt**). Use the copy icon in the box's top-right corner; it copies the whole prompt, even lines cut off at the box's edge. Do not download the prompt page or use the **Raw**, copy, or download buttons at the top of the page: they take the whole page, not just the prompt. Then paste into a new chat. You can return to this page with your browser's Back button.

![On a prompt page, use the copy icon inside the gray prompt box, not the buttons at the top of the page. On a skill page, use the download button.](../images/copy-a-prompt-download-a-skill.svg)

You do the thinking, and AI pressure-tests it. Review its suggestions and record what you decide to keep in your notes or Playbook template. Customer evidence comes from real customers.

Start with prompt 1 in a row. Continue in the same chat when the next prompt builds on your answer.

Playbook-supplied pages reproduce the PowerPoint's instructions and prompt verbatim. Library-authored prompts have their own clearly labeled instructions. Its **Your working template** section gives you a simple canvas to copy into your notes or chat, with `{{placeholders}}` to replace as you work. Its **Choose how to work** section includes phrases you can paste to ask for Guided coaching, use your own materials in Expert mode, or explore possibilities in Discovery mode. You can switch during the conversation.

## What's on a prompt page

Every prompt page has the same parts. Only the prompt in the gray box is required.

![A prompt page has five parts: 1, Start here, which says what you will leave with, what to have ready, and how to run it; 2, the prompt in a gray box, copied with the icon inside the box; 3, an optional working template box; 4, optional mode lines for Guided, Expert, or Discovery; 5, the matching skill, for later. The Raw, copy, and download buttons at the top take the whole page.](../images/prompt-page-at-a-glance.svg)

After you paste the prompt, fill in its brackets and add your goal in the same message.

![Before and after: the copied prompt has bracketed placeholders; in the message you send, each bracket is replaced with your own context, and a final line states your goal.](../images/fill-in-the-brackets.svg)

## How a prompt helps you work

```mermaid
flowchart TD
    C["Bring context, a draft,<br/>or an early idea"] --> P["Paste your chosen prompt"]
    P --> A["AI coaches, critiques,<br/>or rehearses with you"]
    A --> R["You examine suggestions<br/>and revise your work"]
    R -->|Another pass| A
    R --> D["You decide what to keep"]
    D --> T["Record it in your<br/>template or notes"]

    classDef human fill:#eef2ff,stroke:#4f46e5,color:#111827
    class C,R,D,T human
```

## Choose your mode

```mermaid
flowchart LR
    G["Guided<br/>One question at a time"] --> E["Expert<br/>Bring your notes or draft"]
    G --> D["Discovery<br/>Quick sketch, assumptions labeled"]
```

- **Guided:** work through the Play step by step. The assistant explains each step and suggests answers you can accept, change, or reject. A good place to start, and a quick refresher if it has been a while since training.
- **Expert:** bring your notes, draft, or materials and ask for the result. The assistant uses what you supplied and asks only about important gaps. Ask for help on any step without restarting.
- **Discovery:** get an early sketch when you do not have all the context. The assistant fills gaps with labeled assumptions for you to check.

Each prompt page has a **Choose how to work** section with a line to paste for each mode. Switch at any time; switching changes how you get to the result, not the result itself. Every mode ends with a summary, and the decisions stay with you.

Copy only the prompt in the text box. Mode lines and working templates are optional library additions outside the box; add them after the prompt when you want them.

## Prompts supplied by the Playbook

The pages below include the instructions and prompt wording from their recorded PowerPoint slides. Source wording, punctuation, and typos are preserved; line breaks and spacing are adapted for Markdown.

| I want to…                                                             | Playbook template                | Open a prompt                                                                                          |
| ---------------------------------------------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Choose a market and estimate its size                                  | 04: Market Selection & Sizing    | 1. [Pressure Test the Market](04-market-selection-sizing/01-pressure-test-the-market.md)               |
|                                                                        |                                  | 2. [Build the PESTEL together](04-market-selection-sizing/02-build-the-pestel-together.md)             |
|                                                                        |                                  | 3. [Segment the Market](04-market-selection-sizing/03-segment-the-market.md)                           |
|                                                                        |                                  | 4. [First Pass Market Sizing](04-market-selection-sizing/04-first-pass-market-sizing.md)               |
| Separate what customers are trying to do from how they measure success | 05: Jobs-to-Be-Done & Outcomes   | 1. [Check Job Statements](05-jobs-to-be-done-outcomes/01-check-job-statements.md)                      |
|                                                                        |                                  | 2. [Check Product Outcomes](05-jobs-to-be-done-outcomes/02-check-product-outcomes.md)                  |
| Describe the people who use or buy my product                          | 06: Personas & Proto-Personas    | 1. [Draft a Proto-Persona](06-personas-proto-personas/01-draft-proto-persona.md)                       |
|                                                                        |                                  | 2. [Review a Research-Based Persona](06-personas-proto-personas/02-review-research-based-persona.md)   |
| Prepare for customer interviews and practice listening                 | 07: Empathy Interviews           | 1. [Prepare interview guide](07-empathy-interviews/01-prepare-interview-guide.md)                      |
|                                                                        |                                  | 2. [Rehearse your technique](07-empathy-interviews/02-rehearse-your-technique.md)                      |
| Find patterns in my interview notes                                    | 08: Affinity Mapping             | 1. [Learn Affinity Mapping](08-affinity-mapping/01-learn-affinity-mapping.md)                          |
| Turn customer research into clear problems                             | 09: Problem Identification       | 1. [Refine Problem Statements](09-problem-identification/01-refine-problem-statements.md)              |
| Prepare a team brainstorm and sharpen the solution we choose           | 11: Exploring the Solution Space | 1. [Scope How Might We Questions](11-exploring-the-solution-space/01-scope-how-might-we-questions.md)  |
|                                                                        |                                  | 2. [Plan an Ideation Session](11-exploring-the-solution-space/02-plan-ideation-session.md)             |
|                                                                        |                                  | 3. [Sharpen a Solution Summary](11-exploring-the-solution-space/03-sharpen-solution-summary.md)        |
| Explain who my product is for and why they would choose it             | 13: Positioning Statement        | 1. [Pressure-Test Positioning](13-positioning-statement/01-pressure-test-positioning.md)               |
| Test a risky assumption before building more                           | 14: Lo-fi Experimentation        | 1. [Define the Riskiest Assumption](14-lo-fi-experimentation/01-define-riskiest-assumption.md)         |
|                                                                        |                                  | 2. [Design a Lean Experiment](14-lo-fi-experimentation/02-design-lean-experiment.md)                   |
| Find something small I can do to learn this week                       | 18: Tiny Acts of Discovery       | 1. [Prioritize Assumptions](18-tiny-acts-of-discovery/01-prioritize-assumptions.md)                    |
|                                                                        |                                  | 2. [Design a Tiny Act of Discovery](18-tiny-acts-of-discovery/02-design-tiny-act.md)                   |
| Prepare to prioritize with stakeholders                                | 19: Output Prioritization        | 1. [Rehearse a Prioritization Session](19-output-prioritization/01-rehearse-prioritization-session.md) |
| Sharpen launch messages and goals                                      | 20: Go-to-Market Enablement      | 1. [Pressure-Test Key Messages](20-go-to-market-enablement/01-pressure-test-key-messages.md)           |
|                                                                        |                                  | 2. [Pressure-Test Launch Goals](20-go-to-market-enablement/02-pressure-test-launch-goals.md)           |
| Choose measures that show whether customers are making progress        | 22: Measuring Outcomes           | 1. [Review Success Metrics](22-measuring-outcomes/01-review-success-metrics.md)                        |

## Additional coaching prompts

These prompts are **authored for this library**, based on the corresponding Playbook Plays. They extend the same coaching approach to work without a supplied AI-Enabled prompt. They follow the same coaching style; they are labeled separately so you can tell which prompts came directly from the Playbook.

Bring your own context and draft where requested. AI helps you learn, rehearse, or critique; you or your team make the judgments and record the result.

| I want to… | Playbook template | Open a prompt |
|---|---|---|
| Prepare an outcome and strategy discussion with my sponsor | 01: Outcome & Strategy Discussion | [Prepare Your Outcome and Strategy Discussion](01-outcome-strategy-discussion/01-prepare-the-strategy-discussion.md) |
| Check who to involve and how to engage them | 02: Stakeholder Alignment | [Pressure-Test Your Stakeholder Map](02-stakeholder-alignment/01-pressure-test-stakeholder-map.md) |
| Connect business outcomes to customer progress | 03: Outcome Tree, Section One | [Check Your Outcome Tree Before Discovery](03-outcome-tree-section-one/01-check-outcome-tree.md) |
| Check my customer problem frame and root cause | 10: Framing the Problem | [Pressure-Test Your Problem Frame](10-framing-the-problem/01-pressure-test-problem-frame.md) |
| Test the reasoning in my solution hypothesis | 12: Solution Hypothesis | [Pressure-Test Your Solution Hypothesis](12-solution-hypothesis/01-pressure-test-solution-hypothesis.md) |
| Challenge our risk list, ratings, and responses | 15: Risk Assessment | [Widen and Pressure-Test Your Risk Assessment](15-risk-assessment/01-pressure-test-risk-assessment.md) |
| Prepare a defensible investment decision with leadership | 16: Product Outcome Canvas | [Review Your Product Outcome Canvas Before Go/No Go](16-product-outcome-canvas/01-review-product-outcome-canvas.md) |
| Check the outcomes and confidence behind my roadmap | 17: Outcome-Based Roadmap & Release Plan | [Pressure-Test Your Outcome-Based Roadmap](17-outcome-roadmap/01-pressure-test-outcome-roadmap.md) |
| Check our readiness test and launch decision criteria | 21: Product Readiness Testing | [Pressure-Test Your Product Readiness Plan](21-product-readiness/01-pressure-test-readiness-plan.md) |
| Revisit our outcome tree using new evidence | 23: Outcome Tree, Section Two | [Review Your Outcome Tree Against New Evidence](23-outcome-tree-section-two/01-review-outcome-tree-evidence.md) |
| Prepare a retrospective and close out real team actions | 24: Process Retrospective | [Prepare and Close Out Your Retrospective](24-process-retrospective/01-prepare-retrospective.md) |
| Choose the Play that helps with my next decision | Unnumbered: Blueprint navigator | [Choose Your Next Play](blueprint-navigator/01-choose-the-next-play.md) |
| Check a customer story before testing it with real people | Unnumbered: Storyboarding | [Pressure-Test Your Customer Storyboard](storyboarding/01-pressure-test-storyboard.md) |

The numbered Plays follow the November 2026 work-in-progress Playbook. Outcome Tree Sections One and Two are Plays 03 and 23. The Blueprint navigator and Storyboarding are unnumbered.

The collection now has 38 prompts covering every numbered Play plus the navigator and Storyboarding. For full instructions, templates, and examples, see the [single-file skills](../skills/README.md).
