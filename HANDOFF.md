# Handoff: making the Playbook library usable by a wider audience

Last updated December 11, 2026.

This records the reader-experience work done in December 2026: what we learned about how people actually use this library, why each lesson matters, what we changed, how we tested it, and what is still open. The writing rules that came out of it live in [AGENTS.md](AGENTS.md#write-for-readers-new-to-github-prompts-and-skills). This file explains the reasoning behind them, so that later contributors do not undo them by accident.

## Contents

- [Why this work happened](#why-this-work-happened)
- [What we learned, and why it matters](#what-we-learned-and-why-it-matters)
- [What we changed](#what-we-changed)
- [Guardrails we kept](#guardrails-we-kept)
- [How we tested, and the limits](#how-we-tested-and-the-limits)
- [Open items](#open-items)
- [Working agreements](#working-agreements)

## Why this work happened

During a test-and-learn session, an experienced product manager followed our README exactly as written and still did not get the experience the library was built to give. In summary:

- They never used the prompt that runs the Play. They went straight to a skill, because "skill" sounded durable and "prompt" sounded temporary.
- "Attach the file" meant nothing specific to them. They saved the GitHub web page rather than the skill file and uploaded that to a chat.
- They started the chat without a goal ("let's go"). The skill announced its destination, but the reader's real goal only surfaced several turns later, and it was a different one.
- With no clear exercise to anchor them, the conversation drifted into critiquing the whole method and proposing fixes to the product, many of them solutions to a problem we had created.

The skill itself behaved well once in the chat: it stated its goal, defaulted to Guided mode, and adapted when the reader changed direction. **The failure happened before the chat, in our pages.** The reader did nothing wrong. We had not put them in a position to succeed.

Two more observations shaped the work. First, readers often arrive on a **single prompt page from a link in the Playbook PDF**, never seeing the README. Second, a screenshot review of a prompt page showed that GitHub's own **Raw, copy, and download buttons** at the top of every page take the whole page, and the toolbar copy icon looks identical to the copy icon inside the prompt box.

No tester's name, employer, product, transcript, or chat export is stored in or referenced by this repository. Only the general lessons are carried here.

## What we learned, and why it matters

Each lesson names the usability principle behind it, so the reasoning can be applied to new pages.

### 1. Readers land sideways, not through the front door
Most PDF readers arrive on one prompt page. Anything that only the README explains is invisible to them.
**Why it matters:** in wayfinding terms, every reachable page is an entry point. A page that depends on context the reader never saw fails silently.
**What we did:** every prompt page opens with a **Start here** note that stands on its own: what you will leave with, what to have ready, how to run it, and when you are done.

### 2. The words we use are not the reader's words
"Attach," "raw file," "code block," "repo," and "clone" are ordinary to contributors and opaque to most product managers. "Attach" was also ambiguous: it could mean adding a file to one chat or installing a skill.
**Why it matters:** people act on their own mental model of a word. When the model is wrong, they take a confident wrong step and do not know it.
**What we did:** retired "attach" from reader steps. We now say **"upload to a chat"** (one conversation) and **"install in your AI tool"** (every conversation), and describe what the reader sees, such as "the gray box" or "the download button next to **Raw**."

### 3. Prompts and skills need an explicit order and a plain difference
Readers chose the skill because it sounded more permanent, skipped the prompt that runs the Play, and used the skill as an oversized prompt.
**Why it matters:** the intended path (run the Play once with its prompt, then keep it as a skill) teaches the method. Skipping it gives the weakest version of both.
**What we did:** every entry point now leads with the prompt. [prompts-and-skills.md](prompts-and-skills.md) is the one explanation of the difference, framed by how long each lasts: a prompt lasts one conversation, an uploaded skill lasts one conversation, an installed skill is there in every conversation.

### 4. Without a goal, people wander into the system
A reader with no stated destination drifts. Here that drift turned into evaluating the whole framework and proposing solutions.
**Why it matters:** a named destination focuses effort, makes progress visible, and gives the assistant something to steer by. Feedback gathered from a goal-less session is mostly noise about onboarding, not signal about the method.
**What we did:** every Play now states **"You'll leave with"** in one line, identical on its prompt pages and in the skills index. Readers are asked to add a goal line to their first message. Skills now ask for the goal if it is missing.

### 5. Copy a prompt; download a skill
The two routes need opposite actions, and GitHub makes both look alike. On a prompt page, the page's copy and download buttons take the whole document: metadata, instructions, templates, and tips. Readers then paste or run the entire page.
**Why it matters:** identical icons with different effects invite slips. The reader did the right kind of action on the wrong target.
**What we did:** a **How to copy** note above every prompt box, an annotated sketch ([copy-a-prompt-download-a-skill.svg](images/copy-a-prompt-download-a-skill.svg)), and a short table in the explainer: what you take, how, and what not to do.

### 6. Check after every step that often goes wrong
Saving the web page produced `SKILL.html`, and nothing told the reader it was wrong.
**Why it matters:** immediate, specific feedback turns a silent failure into a quick correction.
**What we did:** a file-name check (`SKILL.md`, not `.html`), a "you should see `SKILL.md` above the message box" check, and a note that the copy icon copies lines cut off at the edge of the box.

### 7. Say what to have ready
Fourteen prompts improve a draft the reader writes first, and several expect results from earlier Plays or name templates by number ("Template 06").
**Why it matters:** arriving without the input a prompt expects leads to stalls, or to the assistant writing the work for the reader, which skips the learning the Playbook designs for.
**What we did:** a **Have ready** line on every prompt page; on draft-critique pages, "No draft yet? Write a rough one first"; a note decoding numbered template references; and "if you don't have something a bracket asks for, write what you know or 'not yet.'"

### 8. Tools differ and their menus change
Readers use ChatGPT, Claude, Microsoft 365 Copilot, Gemini, Cursor, and others, and each moves its settings regularly.
**Why it matters:** instructions tied to one tool or one button label exclude readers and go stale quickly.
**What we did:** tool-neutral wording everywhere, one install table covering each tool with links to the vendor's own guide, actions described rather than button names, and a "checked on" date on tool-specific steps.

### 9. Plain is not childish, and experts need a shortcut
A reader experienced some guidance as mildly condescending, such as "start with Guided if you are unsure." Experienced readers, meanwhile, do not want to read beginner steps.
**Why it matters:** perceived condescension costs trust; forced hand-holding costs experts' time. Both drive people away.
**What we did:** describe Guided mode by what it does, remove "if you are unsure" framing, and add an **"Already use AI skills?"** shortcut at the top of the README.

### 10. Coaching inside skills needs the same respect
When a reader turned a skill toward reviewing a past job, the assistant's voice drifted into judging the person ("critical assessment of your approach"), and it looked up the reader's employer from two words.
**Why it matters:** looking back at difficult work is sensitive. Judging the person, or researching their organization unasked, undermines trust and privacy.
**What we did:** added rule 8 to the shared interaction contract in all 25 skills and both Project instruction files: start from the user's goal; if it differs, adapt the method openly or suggest a better Play; in reviews of past work, examine the situation, system, and decisions rather than the person; do not research the user's organization or colleagues unless asked. Stakeholder Alignment now names looking back as a supported use.

### 11. Show it, then say it
The annotated sketches got the strongest response of anything in this work.
**Why it matters:** when a step depends on where to look or click, a picture is recognized faster than a paragraph is read.
**What we did:** five generic sketches in `images/` (not screenshots): green for what to use, red for what to avoid, short labels, and alt text. Short Mermaid flows show sequences.

### 12. Keep internal status out of reader text
Lines such as "access is private for now" and "if GitHub asks you to sign in" served the maintainers, not the reader. A reader who must sign in cannot see the page telling them to.
**Why it matters:** information the reader cannot act on is noise, and it goes stale.
**What we did:** removed it. The README now says only what helps: everything works from a browser, with no GitHub account needed.

### 13. Read tester ideas as symptoms first
A tester's proposed fixes (a one-click installer, a different framework, a new course) were reasonable responses to a confusing start.
**Why it matters:** treating symptom-driven ideas as requirements builds the wrong things. Owning the onboarding failure leads to the right fix.
**What we did:** traced each idea back to where the experience failed and fixed that first. Ideas that survive that test, such as a skill that fits the Playbook to an organization's own process, are listed under open items.

## What we changed

| Area | Change |
|---|---|
| [prompts-and-skills.md](prompts-and-skills.md) | New single explanation: recommended path, the difference in one table, one conversation versus every conversation, copy a prompt and download a skill, run a prompt, get, upload, or install a skill, Guided mode first, and a list of terms |
| [README.md](README.md) | Opens with "Came from the Playbook? Start with the prompt", an expert shortcut, a five-step flow, a prompt page sketch, and a short comparison; a tool-neutral route diagram |
| [prompts/README.md](prompts/README.md) | Start with the prompt; name your goal; how to copy, with sketches; "What's on a prompt page"; simpler mode descriptions |
| [skills/README.md](skills/README.md) | Try the prompt first; "What you'll leave with" and "Try its prompt first" columns, with library-authored prompts marked; get, check, upload, or install steps with sketches |
| All 38 prompt pages | **Start here** note, **Have ready** line, no-draft note where relevant, numbered-template note where relevant, **How to copy** note above the prompt box, plainer mode introduction, clearer optional template label, and a footer that explains the skill; sign-in line removed |
| [downloads/README.md](downloads/README.md) | Install table for each tool (upload to one chat, install for every chat), how to get the files, sketches, dated steps |
| Bundles and the guide inside each ZIP | Start with a prompt; which lines of a raw prompt file to copy; upload or install the skill; no Claude-only heading |
| All 25 skills and Project instructions | Rule 8 of the shared interaction contract (goal first, adapt openly, respectful review, no unrequested lookups) |
| [images/](images/) | Five annotated sketches |
| [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md), [downloads/MAINTAINING.md](downloads/MAINTAINING.md) | "Write for readers new to GitHub, prompts, and skills"; "Show it, then say it"; repository described as public during test-and-learn sessions |

The commits are on `main`, beginning with "Lead every entry point with the prompt and explain prompts and skills."

## Guardrails we kept

- **Verbatim Playbook text is untouched.** Every addition sits outside the verbatim instruction block and the prompt copy box, and is labeled as a library addition. `projects/prompt-sources.json` was not edited, and its source check passes.
- **The copy box holds only the prompt.** The **How to copy** note sits between the heading and the box, outside the copied text.
- **No images on prompt pages, in skills, or in the Project kit.** The reference-kit build cannot map image links, so pictures live in the explainer and the guides, and prompt pages link to them.
- **Links that leave the reference kit are full GitHub addresses**, because the kit build rejects relative links to files it does not include.
- **The shared interaction contract stays identical** in `projects/project-instructions.md`, all 25 skills, and the compact instructions, which stay under 7,700 characters.
- **The "Library-added template:" label is unchanged**, because a check depends on it.

## How we tested, and the limits

- **Mock threads.** We walked the Persona, Positioning, and Solution Hypothesis prompts as three readers: someone arriving from the PDF who has never used GitHub, someone who uses AI chat daily but has never installed a skill, and an expert. We also replayed the original failure path generically: upload a skill, say "let's go," then turn to a review of past work. Five fixes came from this, notably the **Have ready** line.
- **Structural audit of all 38 prompt pages.** Each has a result line matching the skills index, a Have ready line, a no-draft note exactly where needed, step labels on multi-page Plays, a library-authored note exactly where needed, working explainer links, no "attach" or "Download raw file", and the new mode introduction. All passed.
- **Bracket comparison for the remaining pages.** Each prompt's [bracket] requests were compared with its Have ready line, which led to two more fixes.
- **Builds and checks.** Both builds and their checks, all tests, whitespace, every local link, section link, and image path (now `python3 downloads/check_links.py`), and a local render of every Mermaid diagram and sketch.

**Limits.** The mock threads were simulated by reading the live pages, not run in each vendor's tool. Live behavior in ChatGPT, Claude, Copilot, and Gemini still needs a person to try a few Plays. Install steps were checked against vendor guides on December 11, 2026, and will drift.

## Open items

1. **Make the next test-and-learn session a usability test.** Every change so far was checked by walking the pages, not by watching a newcomer use them. Recruit someone who has never installed a skill, give them three tasks (start from a Playbook PDF link and run one Play; name what they want to leave with; keep the Play as a skill), ask them to think aloud, and do not help. Agree success criteria first, for example: reaches the prompt box within two minutes, copies the right box the first time, and states a goal in the first message.
2. **Check the Playbook PDF's links once.** Readers arrive through links printed in the PDF. Compare each one with the Project: it should land on the Play's prompt page, not a skill or the front door, and the path must exist. Then keep those paths stable, per [AGENTS.md](AGENTS.md#preserve-the-reader-experience).
3. **Feedback from colleagues' trial runs.** The update was shared with the team, with an ask to run a Play in an incognito window and report friction. Ask three questions so the answers can be acted on: Where did you first hesitate? What did you think a word or button meant? Did you end up with what the page promised? Log each answer here as a general lesson, with no names, and fix the page it points to before adding anything new.
4. **Live trials in each tool.** Run a prompt and an uploaded skill in ChatGPT, Claude, Microsoft 365 Copilot, and Gemini with someone new to them, and note where they stall.
5. **Recheck the dated install steps every quarter** in `downloads/README.md` and `prompts-and-skills.md`, and update the "checked" dates. Vendor menus change often.
6. **One-Play downloads as ZIPs.** Most tools install a skill from either `SKILL.md` or a ZIP of its folder, and the install table now says so. Today a single Play is available only as `SKILL.md`; ZIPs exist only for a phase or the full library. A small ZIP per Play would help readers whose tool's upload screen asks for a ZIP. That means extending the download build and its checks.
7. **More sketches** where a step depends on where to look, for example a generic "install a skill" sketch per tool, kept generic so it does not go stale.
8. **Mode descriptions** in other guides can be trimmed further to match the plainer style.
9. **Fix the shared Content Guard template.** Its credential pattern reports every `psk-` skill name as a key. This Project's copy anchors the pattern; the template in productside-launchkit and the copies in other Projects still have the unanchored version, which would fail on any file containing `psk-` or a similar word.
10. **Later ideas that survived the symptom test:** a skill that fits the Playbook to an organization's own process (for example, mapping a Play onto a stage-gate process), and practice for difficult stakeholder conversations. These belong in a later version or the advanced workspace, not this release.

## Working agreements

- Real test materials (call transcripts, chat exports, screenshots) stay outside this repository. Extract general lessons only; never record a tester's name, employer, product, or session details in files or commit messages.
- Before committing a reader-facing change, walk it as the three readers above. Structural checks and builds do not measure usability.
- Keep this file current when the reader experience changes in a meaningful way.
