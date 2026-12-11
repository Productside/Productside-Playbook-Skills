# Productside Playbook skills and prompts

Practical help for product discovery, strategy, planning, and learning, based on the Productside Playbook. Works with ChatGPT, Claude, Microsoft 365 Copilot, Gemini, and other AI chat tools.

You can use everything here from your browser. No GitHub account or experience needed.

**Already use AI skills?** Go straight to the [install steps for your tool](downloads/README.md#choose-the-route-that-fits-your-tool), the [full bundle ZIP](https://github.com/Productside/Productside-Playbook-Skills/raw/main/downloads/bundles/psk-bundle-full-library.zip), or the [skills list](skills/README.md#choose-a-play).

## Came from the Playbook? Start with the prompt

The prompt page you were linked to is all you need. You can stop when your Playbook template is filled in.

```mermaid
flowchart LR
    O["Open your Play's<br/>prompt page"] --> C["Copy the text<br/>in the box"]
    C --> P["Paste it into a<br/>new AI chat"]
    P --> F["Fill in the [brackets]<br/>and answer the questions"]
    F --> T["Record the result in<br/>your Playbook template"]
```

1. Decide what you want to leave with, such as a stakeholder map or a first persona.
2. [Choose a prompt](prompts/README.md) for your Play. Copy the text inside its gray box with the copy icon in the box's corner. You do not download a prompt; you copy it off the page. [See where to click](prompts-and-skills.md#copy-a-prompt-download-a-skill).
3. Paste it into a new chat in your AI tool, replace anything in [brackets] with your context, and send it.
4. Answer one question at a time. The assistant starts in **Guided** mode and suggests answers you can accept or change.
5. Record what you decide to keep in your Playbook template.

![A prompt page has five parts: 1, Start here, which says what you will leave with, what to have ready, and how to run it; 2, the prompt in a gray box, copied with the icon inside the box; 3, an optional working template box; 4, optional mode lines for Guided, Expert, or Discovery; 5, the matching skill, for later. The Raw, copy, and download buttons at the top take the whole page.](images/prompt-page-at-a-glance.svg)

Nothing to install. You do the thinking, and AI pressure-tests it.

## Prompts and skills

A **Play** is an exercise from the Playbook that produces a specific result. A **prompt** is text you copy into a chat; it lasts for that conversation. A **skill** is a file of instructions your assistant reads; you can upload it to one chat, or install it so the Play is available in every chat.

| | Prompt | Skill |
|---|---|---|
| **Lasts** | One conversation | One conversation if uploaded; every conversation if installed |
| **Setup** | None | A minute to upload; a few minutes to install |
| **Use it when** | You are running a Play, especially for the first time | You want a Play available again without copying |

Try the prompt first. Move to the skill once you know the Play and want it on hand. [Prompts and skills, explained](prompts-and-skills.md) covers the difference, how to get the right file, and how to upload or install a skill.

## Use a skill

[Browse the 25 skills](skills/README.md) for all 24 Playbook Plays. Each one names what the Play produces and links to its prompt so you can try that first. Each skill is a single `SKILL.md` file containing the Play's method, working template, examples, and quality checks.

To install a skill in your AI tool, follow the [steps for your tool](downloads/README.md#choose-the-route-that-fits-your-tool). To try one in a single chat first, see [uploading a skill to a chat](prompts-and-skills.md#upload-it-to-a-chat-short-term).

## Use the library in a project, notebook, or assistant

[Use the shared reference kit](projects/README.md) in a Claude Project, ChatGPT Project, Microsoft 365 Copilot Notebook or Agent, or Gemini Skill (formerly Gem). The setup guide explains each tool's file and instructions options.

## Find the right download or setup

[Start with the downloads guide](downloads/README.md) for skill-and-prompt bundles, Claude plugin ZIPs, and the shared Project kit. It explains the paths for Claude, ChatGPT, Microsoft 365 Copilot, Gemini, Cursor, and other assistants.

## Choose a way to use the library

```mermaid
flowchart TD
    Q["How would you like to work?"]
    Q --> P["Copy a prompt<br/>Nothing to install"]
    Q --> U["Upload a skill<br/>to one chat"]
    Q --> I["Install skills<br/>in your AI tool"]
    Q --> R["Use the shared reference kit<br/>Project, Notebook, Agent, or Gemini Skill"]
    P --> G["Start in Guided mode<br/>and name your goal"]
    U --> G
    I --> G
    R --> G

    classDef route fill:#eef2ff,stroke:#4f46e5,color:#111827
    class P,U,I,R route
```

[Prompts](prompts/README.md) · [Prompts and skills, explained](prompts-and-skills.md) · [Install steps by tool](downloads/README.md#choose-the-route-that-fits-your-tool) · [Project reference kit](projects/README.md)

## Share a prompt library with your team

A shared folder of prompts can be enough. Unpack the [full-library bundle](downloads/bundles/README.md), review its `prompts/` folder, and place the prompts your team wants in an approved SharePoint document library, shared drive, or wiki. Add a simple index by task and link colleagues to it.

```mermaid
flowchart LR
    P["Choose prompts<br/>from the bundle"] --> V["Review and adapt<br/>for your team"]
    V --> S["Publish to SharePoint,<br/>a shared drive, or wiki"]
    S --> C["A colleague copies<br/>a prompt into an AI chat"]
    C --> R["They review the result<br/>and record their decision"]
    R -.->|Feedback for the next version| V

    classDef shared fill:#eef2ff,stroke:#4f46e5,color:#111827
    class S shared
```

Name an owner for updates and keep source labels, assumptions, and Productside attribution visible. A shared prompt library provides copy-and-paste access; connecting an agent or notebook to it is a separate setup. Keep your organization's private context out of the reusable public files.

## How the Plays fit together

The **Productside Blueprint** connects strategy and customer understanding to discovery, creation, and learning. Start where your work needs help. Phases can overlap, and new evidence can send you back to an earlier question.

```mermaid
flowchart LR
    C["Context<br/>Strategy, market, customers"]
    I["Discover + Investigate<br/>Understand the problem"]
    D["Discover + Define<br/>Test solution hypotheses"]
    B["Create<br/>Build and prepare"]
    L["Deliver<br/>Launch, measure, learn"]

    C --> I
    I <--> D
    D <--> B
    B <--> L
    L -.->|Customer learning| I
    L -.->|Revisit outcomes and strategy| C

    classDef phase fill:#eef2ff,stroke:#4f46e5,color:#111827
    class C,I,D,B,L phase
```

Use the Plays to examine evidence and make decisions throughout this cycle. Discovery continues after launch.

## From training to everyday product work

Born out of the **Productside Playbook**, this library turns its Plays, templates, and Productside Blueprint into prompts and reusable AI skills for everyday product work. It carries the Playbook's reasoning into the conversation: understand the customer, examine the evidence, connect work to outcomes, and make deliberate decisions.

The library complements Productside's **Optimal Product Management (OPM)** and **AI Product Management** training by helping you apply what you learn to your own product and team. Use it during exercises, revisit a method after class, or bring a Play into your next discovery, strategy, or planning conversation.

**Guided** helps you learn and complete the method with coaching. **Expert** helps you put a familiar method to work with the context you already have. **Discovery** helps you explore a provisional sketch when context is incomplete. In every mode, you do the thinking and own the decisions; AI helps you practice, structure, and pressure-test the work.

Content follows the November 2026 work-in-progress Playbook. Treat AI-generated customer details and numbers as assumptions to validate.

Based on materials from Productside, licensed under CC BY-NC-SA 4.0 with Additional Internal Business Use Permissions. See [LICENSE](LICENSE) for permissions and restrictions.

For Productside contributors: source analysis, expanded methods, and experiments live in the separate [internal advanced workspace](https://github.com/Productside/productside-playbook-skills-advanced). Changes there are reviewed and adapted before entering this library.
