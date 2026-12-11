---
name: psk-product-outcome-canvas
description: >-
  Consolidate all discovery and define artifacts into the Product Outcome
  Canvas, the Go/No Go decision document presented to leadership before entering
  the Create phase.
intent: >-
  Help a Product Manager synthesize the outputs of the Discover + Define phase
  into a single executive presentation artifact that makes the business case for
  investment. This is the key decision point document that enables leadership to
  approve entering the Create (build) phase.
type: component
blueprint_stage: Discover + Define
best_for:
  - "Consolidating all Discover + Define artifacts into a single Go/No Go decision surface"
  - "Practicing the business case presentation before pitching to leadership"
  - "Gating entry to the Create phase with a structured investment review"
scenarios:
  - "I need to consolidate all our discovery artifacts into one canvas for the Go/No Go review"
  - "Help me prepare the business case presentation for leadership before we enter the Create phase"
---


## Purpose

Create a **Productside-style Product Outcome Canvas** from the artifacts produced during the Discover + Define phase.

[Open the working template](#output-template)

This skill is used at the **Go/No Go decision point** before the team enters the Create phase. Leaders use it to approve investment. PMs use it to practice presenting the business case to their sponsors and stakeholders.

The canvas brings together problem framing, solution positioning, customer stories, outcome targets, metrics, risks, and resource asks into a single, cohesive document. It is the artifact that answers the question leadership always asks: "Why should we build this, what will it do for us, and what do you need from us to make it happen?" It is not a summary slide.

## Key Concepts

### Why This Is a Go/No Go Document

The Product Outcome Canvas marks the formal end of the Discover + Define phase. At this point, the team has validated a problem, generated and explored solutions, formed a hypothesis, positioned the product, and assessed risks. The canvas consolidates all of that work into the form that leadership can evaluate and approve.

A canvas completed before this point is speculative. A canvas completed after this point is retrospective. The right moment is when the team has enough evidence to make a credible case but still needs authorization to proceed.

### The Three-Section Structure

**Section 1: Core Information** anchors the document. Product Name, Date, Product Manager, and Version tell the reader what they are looking at and when.

**Section 2: Summary (left column)** tells the story of the problem and solution. It includes the Problem Statement, Solution Summary, Positioning Statement, two customer stories (one per persona), and the Key Features of the proposed solution.

**Section 3: Project Boundaries (right column)** frames the business case with measurable targets and honest constraints. It includes Business Outcomes, Product Outcomes, Business Success Metrics, Product Success Metrics, top Risks, The Ask, and the Introduction Date.

The two-column design is intentional: the left column persuades through narrative and context; the right column justifies through numbers and commitments.

### Stories vs. Data

The two customer stories in the Summary section serve a purpose that data cannot: they make the problem real. A well-written story puts leadership in the room with the customer and makes the problem visceral. Data confirms the problem is worth solving; stories make people want to solve it.

Each story should anchor to a concrete moment in the customer's experience: a specific situation where the product either fails or succeeds. The before/after structure is the most reliable format: show the customer without the product, then show the same customer with it.

Stories are about the customer. Not the PM. Not the team. Not the development process. If the story protagonist is writing a PRD, facilitating a sprint, or reviewing a roadmap, the story is about the wrong person.

### The Ask: Winning Approval

The Ask section is the resource request. Leadership needs to know three things: who you need, how much of their time, and for how long. A vague Ask ("we need engineering and design resources") is not an Ask. It is a wish. A credible Ask names roles, estimates percentage of time, gives a timeline, and flags any change management or infrastructure requirements.

An Ask that is too small under-allocates and sets the project up to slip. An Ask that is too large lacks credibility. Calibrate to the scope of what the canvas describes.

### Loose Coupling to Upstream Plays

This skill draws from six upstream plays. Every field on the canvas can be populated from an upstream play artifact or from direct input, whichever the PM has available. The skill never blocks a field because an upstream play has not been run. If the PM has a problem statement from a workshop, a spreadsheet, or a prior document, that input is as valid as a psk-framing-the-problem output.

The upstream plays and their contributions:

| Canvas Field | Primary Upstream Source |
|---|---|
| Problem Statement | psk-framing-the-problem |
| Solution Summary | psk-solution-hypothesis |
| Positioning Statement | psk-positioning-statement |
| Business Outcomes, Product Outcomes, Metrics | psk-outcome-tree |
| Risks | psk-risk-assessment |
| Stories | psk-proto-persona (for persona context) |

If an upstream play has not been run, offer to run it before filling the field. If the PM has equivalent input from another source, accept it and proceed.

### How AI Supports This Play

This Play has no AI page in the B2B work-in-progress deck. This guidance applies the deck's global rule (the PM does the thinking, AI pressure-tests it) to this Play. Here AI works as a **reviewer of the canvas before the Go/No Go decision**. It checks that each section is consistent with the upstream work it summarizes, that the user and buyer stories are grounded, that outcomes and metrics are measurable, and that the Ask is specific. Every claim on the canvas must come from the PM's work, because leadership will decide on it.

- **Use it when:** the PM has assembled the canvas from upstream artifacts and wants it reviewed before presenting it.
- **Avoid it when:** the upstream work doesn't exist yet. A canvas assembled from guesses becomes a Go decision on a guess.
- **Return:** inconsistencies between sections flagged, stories checked against evidence, outcomes and metrics checked for measurability, and the Ask sharpened into a specific decision and resource request.

### Working With AI

The Product Manager does the thinking, and AI pressure-tests it. Critique a supplied draft against this Play before offering rewrites. Never invent customer quotes, research findings, or unsupported figures. Label inferred customer details as hypotheses, mark unknown numbers as blanks, and keep decisions with the user or team. Rehearsal is practice, not evidence. Follow this Play's specific AI boundaries below and in the Application.

### Guided Mode

These three modes support different ways of learning and doing the work. Reuse the chosen mode and supplied context; do not restart intake on every turn.

1. **Offer the right way to work.** Guided coaches the user through the process one step at a time, so they complete the work and learn the method, including steps they missed or forgot. Expert accepts a context dump, draft, or artifacts from an experienced user and gets on with the requested result; guidance is available on any step. Discovery synthesizes missing context provisionally and quickly sketches the outcomes sought, using just enough guidance to simulate a useful walkthrough. Default to Guided when context is missing and no mode was chosen. With sufficient context, proceed directly unless the user chose Guided to learn. For Guided, state the output, approximate remaining question count, and where the user decides. For a simple Blueprint navigator request, help first without a mandatory intake.
2. **Use what is already supplied.** Treat the request, notes, attachments, prior artifacts, and earlier decisions as context already given. Do not ask for it again. In Expert mode, briefly show Known / Assumed / Missing / Conflicting with source credit, distinguishing reported claims from verified evidence. If context is sufficient, produce the requested result without a questionnaire or extra confirmation. Ask only about gaps that would materially change it. If the user asks for help on a step, coach that step and then resume Expert mode without restarting.
3. **Coach, one question at a time.** In Guided mode, explain the current step and why it matters, then use an honest progress label such as Context Q2/5, one bolded question, three context-relevant numbered best-guess recommendations, option 4 Other (specify), and an input hint allowing multiple selections or free text. Explain the reasoning behind recommendations so the user learns; they are possibilities to consider, accept, adjust, or reject, not presumed facts or the user's answer. Adapt them to the Play, domain, and prior answers; use research only where appropriate and available. For facts only the user can supply, ask openly without suggested answers and explain why.
4. **Synthesize just enough in Discovery.** Do not demand a complete brief. Use the available context to synthesize what is missing, label inferred details inline, and quickly provide a provisional sketch or simulated skill walkthrough. Ask one question only when it would materially improve that sketch; otherwise proceed. Where a Play needs real research, a team session, or an unavailable draft, illustrate the method with clearly labeled synthesized assumptions rather than claim the real activity occurred. Keep simulated outcomes separate from actual findings, commitments, and decisions. Context-relevant suggestions in every mode remain open to correction.
5. **Handle interruptions and switches.** Answer a meta question, restate progress and any pending question, then wait. Honor corrections and switch modes immediately. Accept context dump as Expert and spitball or best guess as Discovery, not extra modes. Stop when asked; on resume, recap captured context, open gaps, and the next step. A request for guidance on one step in Expert mode is not a request to restart the whole process in Guided mode.
6. **Finish visibly in every mode.** Summarize what was supplied, what was synthesized or inferred, what remains unknown or disputed, and whether the work is ready for a decision. In Guided mode, confirm the captured context before generating an artifact when the Play calls for one. Expert delivers the requested work using sufficient supplied context; Discovery delivers a fast provisional sketch with just enough walkthrough to make it useful. If anything was inferred, end with Assumptions to Validate ranked by decision impact.
7. **Hand the decision back.** When there is a real choice, show a numbered decision ladder: the option the evidence favors first, labeled (Recommended), then distinct alternatives with a one-sentence tradeoff, then Other. Allow combinations where sensible. If evidence does not favor an option, say so. Do not turn a factual question into invented choices. The user decides.
8. **Start from the user's goal, and coach with respect.** If the user has not said what they want to leave with, name this Play's result and ask whether that is their goal. If their goal differs, such as reviewing why past work went wrong, say how the Play's method applies and adapt it openly, or suggest a better-fitting Play; do not keep steering back to the original artifact. When reviewing past events or the user's own decisions, examine the situation, the system, and the decisions, and keep judgments about the person to what the user asks for. Do not search for information about the user's organization, colleagues, or other people unless the user asks.

Guided teaches while completing the work. Expert moves experienced users from context to result and offers coaching on demand. Discovery fills gaps provisionally to sketch and simulate, not to claim customer research, team agreement, test results, or approval. These are interaction modes, distinct from the Blueprint phases; real evidence and decisions remain with people.

## Application

Use [Output Template](#output-template) for the scaffold.



### If the PM Brings a Draft

When the PM arrives with a draft (or, for a session-based Play, with notes from the session), review it before writing anything new. Work through the checks in the critique guidance in this Play one at a time, quote the words at fault, and offer rewrites last, as options to accept, adapt, or reject. If the PM asks you to draft instead, or chooses Discovery mode, tag what you supply `[AI-SUGGESTED, VALIDATE THIS]` and never invent evidence, data, or what other people said. Numbers stay the PM's even then: leave every target, threshold, baseline, and rating as `[PM TO SET]` with a note on what evidence would anchor it.

### Step 1: Tech-Role Bias Guard

Before writing any content, confirm who the product serves.

Most products serve people who do not write code: clinicians, logistics coordinators, field technicians, operations managers, procurement analysts, regulatory leads. LLMs default to developer/engineer protagonists when context is thin. The stories in this canvas will be wrong if the protagonist is a software engineer when the product serves a supply chain manager.

Ask the PM: "Who is the primary user of this product in the field? What is their job title? What does their day look like before this product exists?"

Use the answer to anchor both stories. If the PM cannot answer this question, offer to run psk-proto-persona before proceeding.

### Step 2: Gather Upstream Artifacts

Ask the PM which of the following artifacts are available:

- Problem Statement (from psk-framing-the-problem or equivalent)
- Solution Summary or hypothesis (from psk-solution-hypothesis or equivalent)
- Positioning Statement (from psk-positioning-statement or equivalent)
- Business Outcomes, Product Outcomes, and Metrics (from psk-outcome-tree or equivalent)
- Risk Assessment (from psk-risk-assessment or equivalent)
- Persona descriptions (from psk-proto-persona or equivalent, for story context)

For each artifact that is not available, offer to run the corresponding skill or ask the PM to provide the information directly. Do not invent content for any field. If a field must be left incomplete, mark it clearly and note what is needed to complete it.

### Step 3: Complete Core Information

Capture:

- Product Name (the actual product name, not a placeholder)
- Date (today's date, or the date of the Go/No Go session)
- Product Manager (the PM's name and role)
- Version (start at v1.0 unless the PM specifies otherwise)

### Step 4: Write the Problem Statement

Use the final Problem Statement from psk-framing-the-problem if available. If not, ask the PM to describe the problem in 2-4 sentences covering: who is affected, what they are trying to do, what is blocking them, and why it matters to the business.

Do not write a problem statement that contains solution language. The problem statement describes the current state, not the desired future state.

Target: 40-60 words.

### Step 5: Write the Solution Summary

Use the If/Then hypothesis format from psk-solution-hypothesis if available.

If not, ask the PM: "In one or two sentences, what does this product do and what does it enable the customer to do that they cannot do today?"

The Solution Summary describes the proposed solution at a level of specificity that makes the concept clear: specific enough to be meaningful, general enough not to lock in implementation details.

Target: 30-50 words.

### Step 6: Write the Positioning Statement

Use the seven-element Positioning Statement from psk-positioning-statement if available. The seven elements are: For (target customer), Who (need or opportunity), The (product name), Is a (product category), That (key benefit), Unlike (primary competitive alternative), Our product gives (primary differentiation).

If the upstream artifact is not available, ask the PM to provide the positioning elements directly and assemble them using the formula.

Target: 50-70 words.

### Step 7: Write Story 1 (User Persona)

Story 1 uses the user persona: the person who uses the product directly in the field.

Write a 2-4 sentence close-third or first-person narrative that anchors to a specific moment. Use a concrete time anchor ("Six weeks after the launch of X, Priya...") to make the story feel real. Show life before and after the product, or show a specific moment where the product makes a critical difference.

The story should make the problem tangible and the solution credible: not by listing features, but by showing the customer's experience.

Do not use the PM or the product team as the protagonist. Do not write a story about building, shipping, or configuring the product.

Target: 50-80 words.

### Step 8: Write Story 2 (Buyer Persona)

Story 2 uses the buyer persona: the person who approves or funds the product, which may be a manager, director, procurement lead, or executive sponsor.

Use the same format as Story 1 but from the buyer's perspective. The buyer's story often centers on visibility, accountability, risk reduction, or efficiency rather than day-to-day task completion.

If no distinct buyer persona has been defined, ask whether the user and buyer are the same person. If so, note this in the artifact and write a single extended story, or ask the PM whether to differentiate.

Target: 50-80 words.

### Step 9: Complete Project Boundaries (Outcomes and Metrics)

Use the psk-outcome-tree output if available. Populate:

- Business Outcomes: what the business gains from the product's success (revenue, efficiency, compliance, retention)
- Product Outcomes: what the customer achieves through using the product (role-based, not persona-named)
- Business Success Metrics: 2-3 measurable business-level indicators
- Product Success Metrics: 2-3 measurable product-level indicators

If the outcome tree has not been run, ask the PM to provide the outcomes and metrics directly. Outcomes must use outcome language (not feature language). Metrics must be specific and measurable: not "improve NPS" but "NPS increases from 32 to 45 within 12 months of launch."

Targets: Business Outcomes 15-25 words; Product Outcomes 15-25 words (bulleted); Metrics 2-3 items at 10-15 words each.

### Step 10: List Key Features

List the top 3-5 features of the proposed solution. These are the capabilities the product will have: what it does, not what the customer achieves. Keep each item short and paste-ready.

Key Features are not outcomes. "Real-time shipment tracking dashboard" is a feature. "Logistics coordinators reduce shipment exception resolution time by 40%" is an outcome.

If the PM has not yet defined features, ask for the top 3-5 things the product will do. Do not infer features from the solution summary or positioning statement without confirmation.

Target: 3-5 bullets at 5-8 words each.

### Step 11: List Top 3 Risks

Use the psk-risk-assessment output if available. Identify the top 3 risks by priority (Critical first) and list their names only. Do not include the full mitigation and contingency plans.

Risk names in the canvas are labels, not plans. The full risk management detail lives in the Risk Assessment artifact. The canvas shows leadership that the team has a risk picture; it does not replace the risk document.

If the risk assessment has not been run, ask the PM to name the 3 most significant threats to success. Use the format: [Risk Type]: [Specific Concern].

Target: 3 items at 5-8 words each.

### Step 12: Write The Ask

The Ask is the resource request for the Create phase. It must include:

- Team composition: roles needed (e.g., Senior Engineer, UX Designer, Data Analyst)
- Time allocation: percentage of each role's time committed to this product
- Timeline: duration of the initial build phase (e.g., "8-week build sprint starting Q3 2026")
- Change management or infrastructure requirements: anything outside standard team capacity

If the PM does not have this information, prompt them with: "To give leadership a concrete Ask, I need to know: what roles do you need, how much of their time, and for how long?" Do not leave The Ask as TBD. It is the reason the canvas is presented.

Target: 30-50 words.

### Step 13: Record the Introduction Date

The Introduction Date is the target launch or release date, meaning when the product reaches customers.

If the PM does not have a specific date, accept a target quarter or milestone ("Q4 2026" or "before annual customer conference in November"). Do not use TBD. If the date is genuinely unknown, flag it and note what decision would unlock it.

Target: 5-10 words.

### Step 14: Offer Next Steps

After delivering the artifact, offer three options:

1. Share the canvas with the leadership sponsor or investment committee for the Go/No Go decision
2. Enter the Create phase by transitioning to build planning, user story mapping, or roadmap work
3. Schedule a structured review session to pressure-test The Ask and the risk picture before presenting

## Output Template

**Library-added output template:** Use this canvas-inspired layout for the completed artifact. During coaching or critique, stay with the current field until the user asks for the full canvas.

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

- Summarize evidence you actually have. Label illustrative stories and unsupported claims; the canvas does not establish funding, dates, or leadership approval.
- Include two time-anchored stories, 3-5 key features, the top three risks, and an Ask with roles, allocation, and timeline. Label illustrative stories and distinguish proposed dates and requests from approved commitments.
- Fill supported fields only. Keep evidence gaps, assumptions, explanations, and validation plans visible below the canvas; do not invent evidence or team decisions to complete it.
- **Field capacity:** Problem Statement: 40-60 words; Solution Summary: 30-50 words; Positioning Statement: 50-70 words; Story 1: 50-80 words; Story 2: 50-80 words; Key Features: 3-5 bullets, 5-8 words each; Business Outcomes: 15-25 words; Product Outcomes: 15-25 words; Business Success Metrics: 2-3 items, 10-15 words each; Product Success Metrics: 2-3 items, 10-15 words each; Risks: 3 items, 5-8 words each; The Ask: 30-50 words; Introduction Date: 5-10 words.

## Examples

Illustrative and fictional, not customer evidence.

- **Strong:** For a hospital bed-coordination concept, consolidate the charge nurse's problem, tested hypothesis, outcomes, evidence, and risks for leadership's Go/No Go decision.
- **Weak:** A persuasive feature pitch without discovery evidence cannot support an informed investment decision.
- **Drift to avoid:** Decision substitution: a polished canvas does not constitute leadership approval or permission to proceed.


## Common Pitfalls

- **Stories About the PM's Process Instead of the Customer's Experience:** The protagonist of every story is the customer or buyer. Read the first sentence of each story. If the subject is a PM, a designer, a developer, or a team, rewrite it. The story must anchor to the customer's day and the customer's experience.

- **Listing Every Risk Instead of the Top Three:** The canvas shows the top 3 risks by priority. Accept-priority risks belong in the full Risk Assessment artifact, not on the canvas. The canvas is a summary, not a transcript of the assessment.

- **The Ask Is Too Vague:** The Ask names specific roles ("2 Senior Engineers, 1 UX Designer, 1 Data Analyst at 80% time"), gives a percentage allocation, and names a timeline. If this information is not yet available, the canvas is premature. Run the planning work before presenting.

- **Treating the Canvas as a One-Time Artifact:** Treat the canvas as a living document. Update the Version number and Date when outcomes shift, risks change, or The Ask needs revision. The canvas should reflect the current state of the product investment, not just its initial framing.

- **Using Generic Placeholder Persona Names in Stories:** Use a specific, realistic name that reflects the persona's role and demographic diversity. Pair the name with a concrete job title and situation. "Priya Nair, a logistics coordinator at a mid-market distribution company, spends the first two hours of every morning..." is credible. "The user opens the dashboard..." is not.

- **Filling the Canvas Without Any Upstream Artifacts:** Before drafting any field, ask for the upstream artifacts or equivalent direct input. If no artifacts exist, flag the gap and offer to run the relevant upstream skill. Never invent the content of a field that is supposed to come from customer research or team validation.

- **Tech-Role Bias in the Customer Stories:** Run the tech-role bias guard in Step 1 before writing any content. Confirm the customer's job title and daily workflow. If the product serves non-technical users, the story must reflect non-technical concerns: task completion, time, accuracy, confidence, and visibility rather than system architecture or code quality.

- **Confusing Key Features with Product Outcomes:** Key Features are capabilities (what the product does). Product Outcomes are results (what the customer achieves). Each field serves a different purpose. If the same content appears in both sections, one of them is wrong.

- **A Canvas Built From Nothing:** Assemble the canvas only from upstream artifacts. Mark any section with no source as a gap, and say which play fills it.

## References

Based on materials from Productside, licensed under CC BY-NC-SA 4.0 with Additional Internal Business Use Permissions. November 2026 B2B work-in-progress Playbook; not yet ratified. See the [original Play reference](https://github.com/Productside/productside-playbook-skills-advanced/tree/main/reusable-agent-skills/ps-product-outcome-canvas) for supporting source material and expanded examples.
