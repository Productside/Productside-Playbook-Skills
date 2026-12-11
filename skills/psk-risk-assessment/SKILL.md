---
name: psk-risk-assessment
description: >-
  Identify, prioritize, and plan for product risks in Productside format. Use
  when you need to surface potential threats to product success, classify them
  by severity and likelihood, and build mitigation and contingency plans before
  committing to a build or launch.
intent: >-
  Help a Product Manager and their team proactively surface and manage the risks
  that threaten a product's development and adoption, so that costly surprises
  are predictable checkpoints rather than emergencies.
type: component
blueprint_stage: Discover + Define
best_for:
  - "Identifying potential threats to a product build or launch with your team"
  - "Classifying risks by severity and likelihood on a heat map"
  - "Building specific mitigation and contingency plans for high-priority risks"
scenarios:
  - "We are about to enter development and I need the team to identify what could go wrong"
  - "Help me run a risk assessment session and build mitigation plans for the top threats"
---


## Purpose

Create a **Productside-style Risk Assessment artifact** from a collaborative team review of a product in development.

[Open the working template](#output-template)

This skill helps a Product Manager and their project manager identify potential threats to a product build or launch, classify those threats by severity and likelihood, and build specific mitigation and contingency plans for the highest-priority risks.

The point is not to list everything that could go wrong. The point is to help the team complete the play with a prioritized, actionable risk plan.

## Key Concepts

### This Play Is Collaborative, Not Solo

The playbook is explicit: do not run this assessment alone. Partner with your project manager, who can lead the collaborative effort, and involve relevant stakeholders. A solo PM risk list misses organizational, technical, and customer-facing blind spots that surface in a group session.

### Mitigation and Contingency Are Not the Same

Every risk needs two plans, not one:

- **Mitigation Tactics**: what the team does to reduce the chance the risk occurs. These are proactive actions taken before the risk materializes.
- **Contingency Plans**: what the team does if the risk occurs despite mitigation. These are reactive responses to the risk having already happened.

A plan where both columns contain the same kind of content has not done the work.

### Risk Breadth Matters More Than Risk Count

Six risks that are all technical is not a complete assessment. A well-formed risk list covers:

- Customer adoption and behavior change
- Technical implementation and integration
- Organizational readiness and change management
- Market or competitive timing
- Data, privacy, or compliance
- Resource or capacity constraints

### Point of Contact Is the Risk Owner, Not the Task Doer

The Point of Contact is the person accountable for monitoring and managing the risk. This is not necessarily the PM or the person completing the assessment. For adoption risks it may be a change management lead. For technical risks it may be an engineering lead. For compliance risks it may be a legal or security owner.

### Six Is the Canonical Count

The template has six rows in the identification table. Fill all six. Fewer usually means the team has not looked broadly enough.

### Risk Assessment Is a Living Document

The assessment is not a one-time checkpoint. Risks change as the product is built, tested, and launched. At minimum, revisit at the first major build decision.

### Template Capacity Matters

Risk names, mitigation tactics, and contingency plans should be paste-ready for the playbook template. Keep entries specific but compact.

See [Template and capacity guidance](#output-template) for canonical field budgets.

### How AI Supports This Play

This Play has no AI page in the B2B work-in-progress deck. This guidance applies the deck's global rule (the PM does the thinking, AI pressure-tests it) to this Play. Here AI works as a **a widening and pressure-testing partner for the risks the PM's team brainstormed**. It asks whether the list covers enough ground, offers risk categories (and, after the PM answers, candidate risks marked as candidates), and checks that each mitigation, contingency, and owner is real. Severity, likelihood, and the plan stay with the team.

- **Use it when:** the team has brainstormed risks and wants the list widened and the management plan pressure-tested.
- **Avoid it when:** the request is for a finished risk register for a product the team hasn't discussed. The risks that matter are the ones only the team can see.
- **Return:** gaps in breadth named, candidate risks offered as candidates, each mitigation separated from its contingency, and each risk given a real owner.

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

### Step 1: Apply Tech-Role Bias Guard

Before starting, ask: is the product being evaluated built for a technical or engineering user? If yes, note it and proceed. If not, flag it as you work - risk lists generated for non-technical customer contexts often cluster around implementation concerns (performance, integration, security) because those are the risks the product team lives with, not the risks the customer faces.

This is especially important for risks in the customer adoption and change management categories. The team running this assessment is not the customer. Risks should span customer-facing failure modes, not just build-side concerns.

### Step 2: Confirm Scope Beyond Technical Risks

Before brainstorming risks, ask the user to consider whether their current thinking is skewed toward engineering concerns. Product teams commonly produce risk lists that are almost entirely technical (performance, integration, security) while missing the risks that most often cause product failures: customer behavior change, organizational resistance, market timing, and adoption barriers.

Prompt the user to think across these categories:

- What adoption or behavior-change risks exist?
- What organizational or change management risks exist?
- What technical or integration risks exist?
- What market or competitive timing risks exist?
- What data, privacy, or compliance risks exist?
- What resource or capacity risks exist?

### Step 3: Collect Available Artifacts

Before drafting, ask whether the user has materials to share:

- Solution hypothesis from psk-solution-hypothesis (defines what is being de-risked)
- Problem framing from psk-framing-the-problem (gives customer and problem context)
- Any early customer feedback or field observations
- Stakeholder concerns surfaced in prior conversations
- A Stakeholder Alignment artifact (useful for identifying Points of Contact)

The more context about what is being built and for whom, the more targeted the risk identification. Also confirm who will participate in the risk review session.

### Step 4: Identify Six Risks

Work with the user to identify exactly six risks. For each, capture:

**Risk Name**: a short label that names the type of risk and the specific concern. Follow the pattern: `[Risk Type]: [Specific Concern]`. Example: "Workflow Disruption: surgeons resist new documentation steps."

**Risk Raised By**: the team member or stakeholder who surfaced this risk during the session.

Spread the six risks across at least three distinct categories. Do not let all six cluster in one area.

### Step 5: Plot Level of Risk

For each of the six risks, classify two dimensions:

**Impact Severity** (if this risk occurs, how severely does it affect the business or product outcome?):
- High: threatens the product goal or business outcome directly
- Medium: causes significant delays, cost increases, or partial goal failure
- Low: creates friction or rework but does not threaten the goal

**Occurrence Probability** (how likely is this to occur given what we know?):
- High: likely without active intervention
- Medium: possible; some conditions that could trigger it exist
- Low: unlikely given current context, but worth tracking

Derive a priority from the combination:

| Impact | Probability | Priority |
|--------|-------------|----------|
| High | High | Critical |
| High | Medium | Critical |
| High | Low | Monitor |
| Medium | High | Critical |
| Medium | Medium | Manage |
| Medium | Low | Accept |
| Low | High | Manage |
| Low | Medium | Accept |
| Low | Low | Accept |

Present the classification as a structured list per risk, not as a visual grid.

### Step 6: Build the Risk Management Table

For each Critical or Monitor priority risk, and optionally for Manage-priority risks, complete the risk management table:

- **Risk Name**: match exactly the name from Step 3
- **Mitigation Tactics**: specific actions that reduce the chance the risk occurs. Not "test more" or "communicate better." What specifically will the team do, when, and with whom?
- **Contingency Plans**: specific response if the risk occurs despite mitigation. What will the team do? Who decides? What is the timeline?
- **Point of Contact**: the named accountable owner for this risk. If no one can be named, that is a signal the risk is unowned.
- **Notes**: timing dependencies, escalation paths, or open questions

At minimum, complete rows for all Critical-priority risks. Leave Accept-priority risks out if needed to keep the artifact focused.

### Step 7: Review the Completed Artifact

Before presenting the artifact, check:

- Do higher-priority risks have stronger, more specific plans than lower-priority ones?
- Is every Contingency Plan clearly different from its paired Mitigation Tactic?
- Is every Point of Contact a named individual, not a team or function?
- Are there risks that are actually testable assumptions? If so, flag them as candidates for psk-lofi-experimentation.
- Are priorities meaningfully differentiated? If everything is Critical, the classification has not done its job.

### Step 8: Flag the Assessment as a Living Document

After delivering the artifact, note that this assessment should be revisited at key decision points. At minimum, flag one specific time to revisit: at the first major build or delivery decision.

### Step 9: Offer Next Steps

At the end of the artifact, offer three options:

1. Convert the most critical testable assumption into a lo-fi experiment using psk-lofi-experimentation
2. Carry the risk summary forward into psk-product-outcome-canvas when that play is run
3. Share the assessment with stakeholders identified in the Risk Raised By column to validate completeness and confirm Points of Contact

## Output Template

**Library-added output template:** Use this canvas-inspired layout for the completed artifact. During coaching or critique, stay with the current field until the user asks for the full canvas.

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

- The grid keeps the Playbook's high/low axis direction. Your team judges severity, likelihood, placement, and responses; placeholders are not probability estimates.
- Identify six specific risks, then record management responses for the team’s 2-3 highest priorities. Mitigation is proactive; contingency is the response if the risk occurs. Leave unknown risks or ratings visible rather than inventing them.
- Fill supported fields only. Keep evidence gaps, assumptions, explanations, and validation plans visible below the canvas; do not invent evidence or team decisions to complete it.
- **Field capacity:** Risk Name: 5-8 words; Risk Raised By: 2-3 words; Mitigation Tactics: 15-25 words; Contingency Plans: 15-25 words; Notes: 10-20 words.

## Examples

Illustrative and fictional, not customer evidence.

- **Strong:** For shipment tracking, name a specific threat, assess severity and likelihood, and distinguish prevention from the contingency if it occurs.
- **Weak:** "Technical risk: high" gives no event, consequence, or response.
- **Drift to avoid:** Response confusion: mitigation reduces likelihood or impact; contingency says what to do if the risk happens.


## Common Pitfalls

- **All Technical Risks, No Adoption Risks:** Before finalizing the list, explicitly ask: what are the customer behavior change risks? What are the organizational readiness risks? What could cause the product to be technically correct but commercially unsuccessful?

- **Confusing Mitigation with Contingency:** Mitigation happens before the risk occurs and reduces the chance it will. Contingency happens after the risk occurs and limits the damage. Both are required.

- **Point of Contact as a Role, Not a Person:** Name a specific individual. If you cannot name one, that is a signal that the risk is unowned and needs an owner before the assessment is complete.

- **Risk Names That Are Categories, Not Concerns:** Follow the pattern: `[Risk Type]: [Specific Concern]`. "Market Risk" becomes "Competitive Timing: new entrant launches similar feature before our release."

- **Completing Risk Management Only for Easy Risks:** Start the Risk Management table with the Critical-priority risks. If time is limited, leave Accept-priority risks without management rows rather than leaving Critical ones blank.

- **Treating the Assessment as a One-Time Artifact:** Mark at least one specific future date or decision point where the assessment will be reviewed and updated.

- **Inflating Everything to High Severity:** Push the team to differentiate. If more than three risks are truly Critical, the team needs to re-examine whether the ratings reflect business impact or anxiety. Not every risk deserves equal attention.

- **Running the Assessment Alone:** Run this as a collaborative session. The project manager leads the facilitation. Stakeholders surface risks the PM team would not see from inside the product team.

- **A Risk List the Team Never Discussed:** The team brainstorms first. The skill widens the list with categories and candidates, and the team places and owns each risk.

## References

Based on materials from Productside, licensed under CC BY-NC-SA 4.0 with Additional Internal Business Use Permissions. November 2026 B2B work-in-progress Playbook; not yet ratified. See the [original Play reference](https://github.com/Productside/productside-playbook-skills-advanced/tree/main/reusable-agent-skills/ps-risk-assessment) for supporting source material and expanded examples.
