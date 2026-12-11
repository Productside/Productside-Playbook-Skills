# Use the Productside Playbook with your AI assistant

Get help with customer discovery, strategy, planning, and learning. A **Play** is a guided exercise for a piece of product work. A **skill** gives your AI assistant the Play's method, template, examples, and quality checks in one file.

**New here? Start with a [copy-and-paste prompt](../prompts/README.md).** Nothing to install and no coding required.

**Start with a ZIP:** [full skills-and-prompts bundle](https://github.com/Productside/Productside-Playbook-Skills/raw/main/downloads/bundles/psk-bundle-full-library.zip), [shared Project kit](https://github.com/Productside/Productside-Playbook-Skills/raw/main/downloads/bundles/psk-project-kit.zip), or [Claude plugin choices](plugins/README.md). Choose a bundle if you want files to open and use yourself. Choose a plugin if you want to add skills through Claude's Plugins page.

## Download and open a ZIP

Click a download link and look in your computer's Downloads folder. On a Mac, double-click a bundle ZIP to open it. On Windows, right-click it and choose **Extract All**. You can then browse its folders like any other documents.

For a Claude plugin, keep the ZIP closed: Claude's upload option takes the ZIP itself. You do not need GitHub's green **Code** button or a copy of the whole library to get started.

## Try a Play in about five minutes

1. Decide what you want to leave with, then [choose a prompt](../prompts/README.md) for that Play, such as preparing interviews or checking your positioning.
2. Open its first prompt and copy everything in the text box into a new AI chat.
3. Replace bracketed placeholders with your context. Choose **Guided** if you want to learn the process step by step.
4. Answer the first question. If you do not have enough context yet, ask for **Discovery** to get a provisional sketch with assumptions labeled.

Review what the assistant suggests and record what you decide to keep. You do the thinking; AI pressure-tests it.

## Choose the route that fits your tool

Every tool can run a prompt: copy it into a new chat. To use a skill, you can **upload it to one chat**, which lasts for that conversation, or **install it in your AI tool**, which makes it available in every conversation. New to this? Read [Prompts and skills, explained](../prompts-and-skills.md) first.

```mermaid
flowchart LR
    F["Get the skill:<br/>SKILL.md or a bundle"] --> U["Upload to one chat"]
    F --> I["Install in your AI tool"]
    U --> One["This conversation"]
    I --> Every["Every conversation"]
```

Most tools install a skill from either its `SKILL.md` file or a ZIP of its folder; use whichever your tool's upload screen asks for.

**Getting the files.** For one Play, open it from the [skills list](../skills/README.md#choose-a-play) and use the download button to save `SKILL.md`. For several Plays, download the [full bundle ZIP](https://github.com/Productside/Productside-Playbook-Skills/raw/main/downloads/bundles/psk-bundle-full-library.zip) and unpack it: each Play is a `psk-...` folder containing its `SKILL.md`. Keep the file and folder names as they are; some tools look for the exact name `SKILL.md`.

![An unpacked bundle has a prompts folder, with one document per prompt, and a skills folder, with one psk- folder per Play containing SKILL.md. In a text editor, copy only the prompt lines between the line that starts with three backticks and text and the next line of three backticks.](../images/inside-a-bundle.svg)

| Your AI tool | Upload to one chat | Install for every chat |
|---|---|---|
| **ChatGPT** | Use the **+** next to the message box and add `SKILL.md`. | In ChatGPT's skills area, use the upload option and choose the Play's `SKILL.md`, or a ZIP of its `psk-...` folder. Work and school workspaces may limit this. [OpenAI's skills guide](https://learn.chatgpt.com/docs/build-skills) |
| **Claude** | Use the **+** next to the message box and add `SKILL.md`. | In Claude's skills settings, upload the Play's `SKILL.md`, or a ZIP of its `psk-...` folder. To add many Plays at once, use a [Claude plugin ZIP](plugins/README.md) for one phase or all Plays. Code execution and file creation must be turned on in Claude's settings. [Claude's skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| **Microsoft 365 Copilot** | Use the add-a-file option in Copilot Chat and add `SKILL.md`. | In Copilot Chat, open **Agents**, choose **Upload skill** from the **Add** menu, select `SKILL.md`, review its name and description, and save. Requires a Microsoft 365 Copilot license; your organization may restrict skills. [Microsoft's skills guide](https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot) |
| **Gemini** | Use the **+** next to the message box and add `SKILL.md`. | On Gemini's **Skills** page, create a skill by uploading `SKILL.md` or the Play's `psk-...` folder. Uploading is available in the Gemini web app and Mac app. [Google's skills guide](https://support.google.com/gemini?p=pn_skills) |
| **Cursor** | Start with a prompt in Agent chat. | Add the Play's `psk-...` folder to your project's skills folder. [Bundle steps for Cursor](bundles/README.md#cursor) and [Cursor's skills guide](https://cursor.com/docs/skills) |
| **Another AI tool** | If it accepts file uploads, add `SKILL.md`. Otherwise, copy a prompt. | Follow your tool's own instructions for skill folders, or use a prompt. |

![A chat window in any AI tool: add SKILL.md with the + or paperclip next to the message box, check that SKILL.md appears before you send, then name your goal. A file named SKILL.html is the saved web page, not the skill.](../images/upload-a-skill-to-a-chat.svg)

For a shared setup that several people use, such as a Claude or ChatGPT Project, a Microsoft 365 Copilot Notebook or Agent, or a Gemini skill with reference files, use the [shared reference kit](../projects/README.md).

Steps checked December 11, 2026. These tools change their menus often. If a step does not match your screen, look for the same action under a similar name, or follow the linked guide.

## How the downloads are organized

A **ZIP** is one downloadable file containing other files. A **bundle** collects skills and prompts for you to unpack. A **plugin** packages skills for installation in a particular assistant.

```mermaid
flowchart TD
    D["downloads/<br/>Choose your format"]
    D --> B["bundles/<br/>ZIP collections"]
    D --> P["plugins/<br/>Claude plugin packages"]
    B --> U["Unpack, choose a Play,<br/>and use its files"]
    P --> I["Follow the named app's<br/>plugin installation steps"]

    classDef format fill:#eef2ff,stroke:#4f46e5,color:#111827
    class B,P format
```

- [Bundles](bundles/README.md): skills and prompts by Blueprint phase, the full library, and a shared Project reference kit.
- [Plugins](plugins/README.md): Claude plugin packages by phase and for the full library. Other plugin formats need separate compatibility checks.

## Choose how you want help

- **Guided:** learn and complete the work one step at a time, with context-relevant recommendations.
- **Expert:** bring your context and ask for the result; get guidance on any step when needed.
- **Discovery:** synthesize missing context and sketch or simulate a walkthrough, with assumptions visible.

You can switch modes during the conversation. A simulation is not customer research or a team decision.

## Need a hand?

If the assistant cannot find a skill by name, [get its SKILL.md](../skills/README.md#get-a-skill-and-use-it) and upload it to the chat, or paste its contents, and ask:

> Use this Play with me. My goal is [what I want to leave with]. Start in Guided mode. Ask one question at a time and help me record the result in the embedded template.

New to prompts and skills? [Prompts and skills, explained](../prompts-and-skills.md) covers the difference and how to get the right file.

For a ChatGPT Project, follow the three-file setup rather than trying to install a Claude plugin there. Before sharing a Project, check what its participants can access.

These materials follow the November 2026 work-in-progress Playbook, which is not yet ratified. Review the [Productside license](../LICENSE) before redistributing materials or using them in a commercial offering.

The download files have been checked for completeness. Installation and responses in live AI accounts still need testing; try one Play before sharing a setup with your team.

[Back to the main guide](../README.md) · [For people maintaining these files](MAINTAINING.md)
