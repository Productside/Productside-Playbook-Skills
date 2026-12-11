# Maintaining the download files

These notes are for people changing the library. To use the Playbook, start with the [download guide](README.md).

## Rebuild downloads


From the source repository root, rebuild the shared references, then the ZIPs. Python 3 is sufficient; no API keys or model sessions are used.

```bash
python3 projects/build.py
```

```bash
python3 downloads/build.py
```

Check the ZIPs against current sources without writing:

```bash
python3 downloads/build.py --check
```

Run the archive tests:

```bash
python3 -m unittest discover -s downloads -p 'test_*.py'
```

The builder creates six skill-and-prompt bundles, six Claude plugin packages, and one Project kit. It preserves source skill and prompt bytes, includes the license, uses reproducible ZIP metadata, and refuses unexpected ZIPs. Readmes and manifests are generated packaging material. The Project kit's setup guide changes its repository-only skill link to a web link for portability. The build does not install, publish, or upload the packages.


## Rebuild the shared reference kit


For maintainers working in the source repository: Python 3 only; no additional packages or API keys. The downloadable Project kit does not include the build scripts. These commands write or check local files, not live assistant setups.

```bash
python3 projects/build.py
```

```bash
python3 projects/build.py --check
```

```bash
python3 -m unittest discover -s projects -p 'test_*.py'
```

Edit the source skills/prompts, then rebuild. Do not edit uploads/ by hand. New Plays require updating skills/README.md and the title mapping in build.py. The shared capture contract lives in project-instructions.md under **Shared interaction contract**, ending before **Play boundaries**; keep its copies aligned with skills. Standalone prompts do not contain that contract or a coaching wrapper. Keep compact instructions behaviorally consistent and within 7,700 characters, including whitespace and newlines. The build enforces the limit and checks consistency, references, ordering, and prompt inclusion.

Packaging checks do not establish platform installation, live behavior, sharing access, or Productside approval.

## Plugin format validation

All six plugin manifests and expected skill discovery passed strict local validation with Claude Code 2.1.328 before the documentation update. This does not establish live installation or behavior.

## Preserve PowerPoint instructions and prompts

Playbook-supplied prompt pages show the slide's instructions verbatim and keep only the original prompt in the copy box. Templates and optional tips are separate library additions. Library-authored pages must not claim PowerPoint provenance.

`projects/prompt-sources.json` records the reviewed deck filename and SHA-256, each source slide and text-box ID, and hashes of its instructions and prompt. `projects/build.py` checks source wording and punctuation while ignoring layout whitespace and Markdown heading markers. The deck stays outside Git and is not needed to build or use the library.

When the source deck changes, compare its actual text boxes before deliberately updating the pages and verification manifest together. Preserve source typos unless the source is revised. Never refresh expected hashes merely to make a wording failure pass. Source checks establish fidelity to the recorded deck, not model behavior.

## Check links

After changing any guide, prompt page, or skill, confirm that every link, section link, and image path still resolves:

```bash
python3 downloads/check_links.py
```

It covers relative links and full links to this repository's `main` branch, which prompt pages use for files outside the reference kit. It does not fetch outside web pages, so vendor guide links still need an occasional manual check.

## Keep reader guidance consistent

Readers often arrive on a single prompt page from the Playbook PDF, in any AI tool, without knowing what a prompt or skill is. The writing principles are in [AGENTS.md](../AGENTS.md#write-for-readers-new-to-github-prompts-and-skills). Keep these consistent when you change any of them:

- `prompts-and-skills.md` is the one explanation of prompts versus skills, uploading versus installing, and Guided mode. Other pages link to it rather than repeating it.
- Use "upload to a chat" for one conversation and "install in your AI tool" for every conversation. Do not use "attach" in reader-facing steps, and describe actions rather than button names.
- Each prompt page's **Start here** note is a library addition placed above the verbatim instructions. Its "You'll leave with" line matches the "What you'll leave with" column in `skills/README.md`. Its "Have ready" line matches the prompt's [brackets]. Pages whose prompt improves a reader's draft say to write a rough one first.
- The install table in `downloads/README.md` and the steps in `prompts-and-skills.md` carry a "checked" date. Vendor menus change often; recheck each linked guide and update the date when you do.
- Readers copy a prompt off its page but download a skill. Each prompt page keeps a **How to copy** note between the copy heading and the gray box, pointing to the copy icon inside the box rather than the page's **Raw**, copy, or download buttons. `images/copy-a-prompt-download-a-skill.svg` illustrates this in the explainer and both indexes. Keep images out of prompt pages and skills; the reference-kit build cannot map them.
- Tool examples name several assistants. Do not make any one vendor the default route.
