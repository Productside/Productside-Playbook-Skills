# Claude guidance for the primary Playbook library

Guidance checked December 11, 2026.

Read [README.md](README.md), [LICENSE](LICENSE), [AGENTS.md](AGENTS.md), and [HANDOFF.md](HANDOFF.md) before working. HANDOFF.md records what we learned about how readers use this library and why the reader-facing rules exist. Follow AGENTS.md for the shared contributor rules, source layout, interaction contract, builds, validation, and Git authorization. Keep those rules in one place rather than maintaining a second copy here.

## Confirm the repository

This is the primary reader library, `Productside/Productside-Playbook-Skills`, public during Productside's test-and-learn sessions and normally checked out at `~/Code/Productside/Productside-Playbook-Skills/`. It uses `psk-` identifiers and one `SKILL.md` per skill folder.

The separate [internal advanced workspace](https://github.com/Productside/productside-playbook-skills-advanced) uses `ps-` identifiers, separate templates/examples, source excerpts, and eval tooling. Adapt selected improvements deliberately; do not import its folder structure, configuration, or authoring machinery into this library. The personal private legacy copy is not the maintained source.

## PowerPoint source text

- PowerPoint instructions and prompts must stay **verbatim**, including wording, punctuation, capitalization, and source typos. Do not rewrite, simplify, correct, or optimize them.
- Adapt only layout whitespace and Markdown heading formatting. Source punctuation takes precedence over house-style rules when reproducing source text.
- Show the original instructions visibly on the prompt page, not only in metadata. Put only the original prompt in its copy box, with no coaching preamble or other injected text.
- Keep our additions clearly separate and labeled: optional mode tips, usage advice, examples, and Markdown working-template adaptations belong outside the source instructions and prompt copy box.
- Label library-authored prompts and instructions as additions. Never imply they came from the PowerPoint or that they change the Playbook's AI-Enabled designation.
- Compare against the actual recorded PowerPoint version before claiming verbatim fidelity. Course prompts, transcripts, and previously copied text are not substitutes for that comparison. Do not refresh expected source hashes just to make a wording change pass.

## Preserve the current experience

- Many readers are new to GitHub, prompts, and AI skills, and arrive on a single prompt page from the Playbook PDF. Follow [Write for readers new to GitHub, prompts, and skills](AGENTS.md#write-for-readers-new-to-github-prompts-and-skills) on every reader-facing change, and walk changed pages as a newcomer before finishing.
- Playbook-supplied pages display the PowerPoint instructions and prompt verbatim. Only the original prompt goes in the copy box. Optional Guided / Expert / Discovery tips and `{{placeholders}}` working templates are labeled library additions. Library-authored pages are labeled as such.
- Skills contain one matching **Output Template** section, a copyable Markdown canvas, brief usage notes, examples, and quality checks in one file. Prompt pages use **Your working template** for the matching block. Keep each skill self-contained and remove overlapping template or output-format sections.
- Keep all source instructions and prompt wording verbatim, including punctuation and typos. Do not prepend a coaching wrapper. Check the source manifest in `projects/prompt-sources.json`; never update its hashes without reviewing the actual source. Optional reader guidance and visible canvases stay outside the source instructions and copyable prompt. The shared interaction contract lives in [projects/project-instructions.md](projects/project-instructions.md); keep its copies and the compact instructions consistent.
- `projects/` is an exposed, user-facing reference kit. Its three generated upload documents and the Project kit ZIP are supported reader routes. Keep them tracked; never confuse this folder with private customer projects.
- Structural checks, reproducible archives, and template rendering do not establish live installation, customer evidence, or behavioral approval.

## Before finishing

Use the [build and verification commands](AGENTS.md#build-and-verify) appropriate to the changes and the [maintenance guide](downloads/MAINTAINING.md). Rebuild generated files from source when content changes. For guidance-only edits, check links, whitespace, and package freshness.

Commit and push only within the user's authorization for the current task. Confirm the branch, remote, and repository visibility (public during test-and-learn sessions; ask before pushing if that has changed), and report the result. Never launch separate Claude CLI model processes or use shell-profile API keys for evals; follow the linked advanced safeguards in AGENTS.md.
