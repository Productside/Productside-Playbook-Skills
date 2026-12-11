# Prompts and skills: which to use, and when

There are two ways to run a Playbook Play with an AI assistant: a **prompt** or a **skill**. They work in any AI chat tool, including ChatGPT, Claude, Microsoft 365 Copilot, and Gemini.

**Start with the prompt.** It needs no setup and takes you through the Play the way the Playbook intends. Move to the skill when you want the Play available again without copying anything.

```mermaid
flowchart LR
    G["Know your goal<br/>for the Play"] --> P["Run its prompt"]
    P --> T["Record the result<br/>in your Playbook template"]
    T --> Q{"Want this Play<br/>available again?"}
    Q -->|Yes| S["Install its skill"]
    Q -->|Not now| D["Done"]
```

## Copy a prompt, download a skill

A prompt and a skill are taken off the page differently. For a prompt, you **copy the text** in the gray box on the prompt page. For a skill, you **download the file**.

![Two sketches of a GitHub page. On a prompt page, use the copy icon inside the gray prompt box, not the Raw, copy, or download buttons at the top of the page. On a skill page, use the download button at the top of the page.](images/copy-a-prompt-download-a-skill.svg)

| | Prompt | Skill |
|---|---|---|
| **What you take** | The text in the gray box | The whole `SKILL.md` file |
| **How** | The copy icon inside the box, at its top right | The download button at the top right of the page, next to **Raw** |
| **Not this** | Downloading the prompt page, or the **Raw**, copy, or download buttons at the top of the page. They take the whole page: notes for people, optional templates, and tips. | Saving the web page from your browser. That gives you an `.html` page, not the skill. |

The gray box may cut off long lines at its right edge. The copy icon still copies all of it.

## The difference in one table

| | Prompt | Skill |
|---|---|---|
| **What it is** | Text you copy into a chat | A file of instructions your assistant reads: the Play's method, template, examples, and checks |
| **How long it lasts** | One conversation | One conversation if you upload it to a chat; every conversation if you install it |
| **What you do** | Copy, paste, and fill in the [brackets] | Upload it to a chat, or install it once in your assistant |
| **Setup** | None | Uploading takes a minute. Installing takes a few minutes, and the steps differ by tool |
| **Best for** | Your first time with a Play, in any chat tool | Plays you run often, or moving between Plays in one conversation |
| **Where it comes from** | The Playbook, word for word, or a clearly labeled library addition | This library, built on the Playbook |

## Short term and long term

```mermaid
flowchart LR
    P["Copy a prompt"] --> One["Lasts for<br/>this conversation"]
    U["Upload a skill<br/>to this chat"] --> One
    I["Install a skill<br/>in your assistant"] --> Every["Available in<br/>every conversation"]
```

- **Prompt:** lasts for one conversation. Copy it again next time.
- **Skill uploaded to a chat:** also lasts for one conversation. This is a good way to try a skill before you install it, or to keep it out of your assistant's saved settings.
- **Skill installed in your assistant:** available in every conversation. When you ask for the Play, or your conversation moves into it, the assistant can use the skill without your copying anything.

## Know your goal first

Every Play produces something specific: a stakeholder map, a persona, a positioning statement. Before you start, decide what you want to leave with, and say so in your first message. The [skills index](skills/README.md#choose-a-play) names what each Play produces.

If your question is broader than one Play, such as why an initiative stalled or which Play comes next, start with the [Blueprint navigator](prompts/blueprint-navigator/01-choose-the-next-play.md).

## Run a prompt

![A prompt page has five parts: 1, Start here, which says what you will leave with, what to have ready, and how to run it; 2, the prompt in a gray box, copied with the icon inside the box; 3, an optional working template box; 4, optional mode lines for Guided, Expert, or Discovery; 5, the matching skill, for later. The Raw, copy, and download buttons at the top take the whole page.](images/prompt-page-at-a-glance.svg)

1. [Choose a prompt](prompts/README.md) for your Play.
2. Copy the text inside its gray box, using the copy icon in the box's top-right corner. Do not download the page; see [Copy a prompt, download a skill](#copy-a-prompt-download-a-skill).
3. Paste it into a new chat in your AI tool.
4. Replace anything in [brackets] with your own context. If you don't have something a bracket asks for, write what you know or "not yet." At the end of the same message, add a line saying what you want to leave with, then send it.
5. Answer the questions. Record what you decide to keep in your Playbook template.

![Before and after: the copied prompt has bracketed placeholders; in the message you send, each bracket is replaced with your own context, and a final line states your goal.](images/fill-in-the-brackets.svg)

Some prompts improve a draft you write first, such as a positioning statement or a stakeholder list. Each prompt page says what to have ready. A rough draft is enough.

## Use a skill

### Get the skill file

1. [Choose a Play](skills/README.md#choose-a-play) and open its link.
2. Select the download button (a down arrow) at the top right of the page, next to **Raw**. The file is named `SKILL.md`. It is a text document, not a program.

**Check:** the downloaded file is named `SKILL.md`. If its name ends in `.html`, or it opens as a web page, you saved the page rather than the file. Go back and use the download button. Keep the name `SKILL.md`; some tools look for that exact name.

To get every skill at once, download the [full bundle](downloads/bundles/README.md).

![An unpacked bundle has a prompts folder, with one document per prompt, and a skills folder, with one psk- folder per Play containing SKILL.md. In a text editor, copy only the prompt lines between the line that starts with three backticks and text and the next line of three backticks.](images/inside-a-bundle.svg)

### Upload it to a chat (short term)

1. Start a new chat in your AI tool.
2. Use the chat's add-a-file option, often a **+** or a paperclip next to the message box, and choose `SKILL.md`.
3. **Check:** `SKILL.md` appears above or inside the message box before you send.
4. Send a first message that names your goal:

   > Use this Play with me. My goal is [what I want to leave with]. Start in Guided mode and ask one question at a time.

![A chat window in any AI tool: add SKILL.md with the + or paperclip next to the message box, check that SKILL.md appears before you send, then name your goal. A file named SKILL.html is the saved web page, not the skill.](images/upload-a-skill-to-a-chat.svg)

### Install it in your assistant (long term)

Each AI tool installs skills differently, and their settings screens change often. Follow the [steps for your tool](downloads/README.md#choose-the-route-that-fits-your-tool). If your tool cannot install skills, upload the skill to a chat or use the [shared reference kit](projects/README.md) in a Project.

## Guided mode comes first

Prompts and skills start in **Guided** mode unless you choose otherwise. The assistant asks one question at a time, offers a few suggested answers you can accept or change, and ends with the finished result for your Playbook template.

```mermaid
flowchart LR
    G["Guided<br/>One question at a time"] --> E["Expert<br/>Bring your notes or draft"]
    G --> D["Discovery<br/>Quick sketch, assumptions labeled"]
```

- **Guided:** you work through the Play step by step. The usual place to start.
- **Expert:** you already have notes, a draft, or materials. The assistant uses them and asks only about important gaps.
- **Discovery:** you want an early sketch. The assistant fills gaps with labeled assumptions for you to check.

Switch at any time by saying so. Switching changes how you get to the result, not the result itself.

## Words used in this library

- **Play:** an exercise from the Productside Playbook that produces a specific result.
- **Prompt:** text you copy into a chat to run a Play in that conversation.
- **Skill:** a file of instructions that lets your assistant run a Play.
- **Upload to a chat:** add a file to one conversation.
- **Install in your assistant:** add a skill to your AI tool's settings so it is available in every conversation.
- **Playbook template:** the page in the Playbook where you record the result of a Play.

Checked December 11, 2026. AI tools change their menus often; if a step no longer matches your screen, look for the same action under a similar name.

[Back to the main guide](README.md) · [Prompts](prompts/README.md) · [Skills](skills/README.md) · [Downloads and setup](downloads/README.md)
