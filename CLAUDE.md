# Claude guidance for the primary Playbook library

Guidance checked November 25, 2026.

Read [README.md](README.md), [LICENSE](LICENSE), and [AGENTS.md](AGENTS.md) before working. Follow AGENTS.md for the shared contributor rules, source layout, interaction contract, builds, validation, and Git authorization. Keep those rules in one place rather than maintaining a second copy here.

## Confirm the repository

This is the private primary reader library, `Productside/Productside-Playbook-Skills`, normally checked out at `~/Code/Productside/Productside-Playbook-Skills/`. It uses `psk-` identifiers and one `SKILL.md` per skill folder.

The separate [internal advanced workspace](https://github.com/Productside/productside-playbook-skills-advanced) uses `ps-` identifiers, separate templates/examples, source excerpts, and eval tooling. Adapt selected improvements deliberately; do not import its folder structure, configuration, or authoring machinery into this library. The personal private legacy copy is not the maintained source.

## Preserve the current experience

- Prompt pages contain simple usage instructions, Guided / Expert / Discovery tips, help-before-critique wording, and a rendered working template with `{{placeholders}}`.
- Skills contain the matching compact canvas, a detailed scaffold, examples, and quality checks in one file. Keep each skill self-contained.
- Keep the Playbook task text verbatim inside its labeled prompt section. Reader guidance and visible canvases stay outside the copyable prompt. The shared interaction contract lives in [projects/project-instructions.md](projects/project-instructions.md); keep its copies and the compact instructions consistent.
- `projects/` is an exposed, user-facing reference kit. Its three generated upload documents and the Project kit ZIP are supported reader routes. Keep them tracked; never confuse this folder with private customer projects.
- Structural checks, reproducible archives, and template rendering do not establish live installation, customer evidence, or behavioral approval.

## Before finishing

Use the [build and verification commands](AGENTS.md#build-and-verify) appropriate to the changes and the [maintenance guide](downloads/MAINTAINING.md). Rebuild generated files from source when content changes. For guidance-only edits, check links, whitespace, and package freshness.

Commit and push only within the user's authorization for the current task. Confirm the branch and remote, preserve private visibility, and report the result. Never launch separate Claude CLI model processes or use shell-profile API keys for evals; follow the linked advanced safeguards in AGENTS.md.
