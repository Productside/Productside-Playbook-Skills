# Working on the primary Playbook library

Read README.md and LICENSE first. This is Productside's primary Playbook library, public during Productside's test-and-learn sessions. Keep this project focused on approachable skills and prompts. Preserve its separate history and `psk-` identifiers. Advanced source work and experiments belong in the internal advanced workspace; promote changes selectively and validate this library independently. Do not change repository visibility without explicit authorization.

## Repository identity and scope

Guidance checked November 25, 2026.

- GitHub: `Productside/Productside-Playbook-Skills`, public during test-and-learn sessions, primary reader library.
- Preferred local folder: `~/Code/Productside/Productside-Playbook-Skills/`.
- Internal counterpart: [productside-playbook-skills-advanced](https://github.com/Productside/productside-playbook-skills-advanced), with expanded `ps-` skills, source excerpts, and eval tooling.
- The personal `deanpeters/ps-playbook-skills-legacy` repository is a private legacy copy, not the maintained source or a publishing target.
- Both Productside repositories have separate histories. Never copy one repository over the other or promote experiments automatically. Inspect `git status`, the branch, and remotes before editing or publishing. Old local paths may be aliases; confirm which checkout you are changing.

As checked on this date, this library has 25 single-file skills and 38 prompt pages, including the alternate source-slide prompt. All have compact, copyable working-template blocks. See [the skill catalog](skills/README.md) and [prompt index](prompts/README.md) for the maintained lists. Content follows the November 2026 work-in-progress Playbook, not a ratified edition.

## Read and edit the owning source

Read [README.md](README.md), [LICENSE](LICENSE), and this file first. [CLAUDE.md](CLAUDE.md) is the Claude entry point; this file owns the shared contributor rules. Read the affected prompt, skill, template, and examples before editing. Use the advanced repository's source excerpts and version map for source-fidelity work, without adding private decks or a runtime dependency here.

| Path | Purpose |
|---|---|
| `prompts/` | Reader-facing prompt pages, usage instructions, and visible working templates |
| `skills/psk-.../SKILL.md` | One self-contained Play with method, one output template, examples, and checks |
| `projects/` | User-facing shared reference kit, setup instructions, source instructions, and its builder |
| `projects/uploads/` | Three generated reference documents; rebuild rather than editing by hand |
| `downloads/` | Setup guides, generated bundles and plugins, and their builder |
| `downloads/MAINTAINING.md` | Packaging and verification instructions for maintainers |

Keep `projects/` and its upload documents tracked and available on GitHub. Readers use them directly and through the Project kit download. They are reusable reference content, not private working projects. Keep private product or customer context outside this repository; do not hide the reference kit with `.gitignore`.

## PowerPoint source text

- PowerPoint instructions and prompts must stay **verbatim**, including wording, punctuation, capitalization, and source typos. Do not rewrite, simplify, correct, or optimize them.
- Adapt only layout whitespace and Markdown heading formatting. Source punctuation takes precedence over house-style rules when reproducing source text.
- Show the original instructions visibly on the prompt page, not only in metadata. Put only the original prompt in its copy box, with no coaching preamble or other injected text.
- Keep our additions clearly separate and labeled: optional mode tips, usage advice, examples, and Markdown working-template adaptations belong outside the source instructions and prompt copy box.
- Label library-authored prompts and instructions as additions. Never imply they came from the PowerPoint or that they change the Playbook's AI-Enabled designation.
- Compare against the actual recorded PowerPoint version before claiming verbatim fidelity. Course prompts, transcripts, and previously copied text are not substitutes for that comparison. Do not refresh expected source hashes just to make a wording change pass.

## Preserve the reader experience

- Preserve Productside frameworks, distinctions, templates, examples, guided mode, and human decision ownership.
- Keep the `psk-` skill names. One folder serves one coherent job.
- Each `skills/psk-.../` folder contains only `SKILL.md`. Keep the working template, essential usage notes, compact examples, and quality checks inside that file. Standalone prompts belong in the top-level `prompts/` collection; supporting source material stays in the internal advanced workspace.
- Keep both PowerPoint instructions and prompts verbatim on Playbook-supplied pages, including punctuation and source typos. Put only the original prompt inside its copy box, without a library coaching preamble. Clearly label library-authored instructions/prompts, optional tips, and Markdown template adaptations. Verify against the recorded deck before updating the source hashes in `projects/prompt-sources.json`. Layout whitespace and Markdown heading formatting may change; wording may not.
- Each prompt page must work on its own: explain the task, context to bring, copy-and-paste steps, Guided / Expert / Discovery choices, what to save, and the matching skill. Keep mode tips specific to the task and place this reader guidance outside the copyable prompt. Preserve source wording; keep the shared interaction contract in the skills and Project instructions rather than injecting it into standalone prompts. Put a simple, fenced Markdown working template with `{{placeholders}}` directly on every prompt page and in each skill. Follow the Playbook fields and layout; label adaptations where no blank source canvas exists. Keep canvases out of the copyable prompt, and keep matching prompt and skill canvases aligned. Use one copyable Markdown block under **Your working template** on prompt pages and **Output Template** in skills. Clearly label them library-added, and consolidate overlapping scaffolds and output-format instructions into that single section with brief usage notes.
- Use Guided, Expert (context dump), and Discovery (spitball) as the three interaction modes. Keep the shared capture contract in `projects/project-instructions.md` aligned with all skill Guided Mode blocks and the compact Project instructions. On prompt pages, mode tips are optional library additions outside the source instruction section and prompt copy box. Discovery never supplies invented evidence or team decisions.
- Guided teaches while completing the work with context-relevant best-guess recommendations. Expert acts on supplied context and offers guidance on any step without restarting intake. Discovery synthesizes missing context and quickly sketches or simulates a walkthrough with just enough guidance; keep synthesized assumptions and simulated outcomes distinct from real evidence.
- Do not invent customer evidence, quotes, or numbers.
- Write every README for non-technical Product Managers who may find GitHub unfamiliar or intimidating. Lead with a useful task and a clear next click. Explain file downloads and unfamiliar terms. Keep developer commands and packaging details in downloads/MAINTAINING.md, not the reader's setup flow. Apply this to READMEs generated inside ZIPs too.
- Do not include secrets, local configuration, private client material, or full source decks.
- Do not use em dashes or double hyphens as dashes.
- Preserve the Productside license and attribution.
- Before committing, check local Markdown links, frontmatter, visible prompt sequence links, matching prompt/skill canvases, and preservation of the original copyable prompt text. Changes to skill behavior also need relevant behavioral validation using the advanced workspace, with the tested `psk-` content and namespace mapping identified. Structural and archive checks alone do not validate behavior.
- The shared reference kit uses uploaded Play references, not installed skills. Preserve its catalog destinations, prompt text, templates, and phase/Play ordering. See [setup and packaging checks](projects/README.md).
- The Project upload set has three files: `playbook-plays.md` is the guide for both prompt and skill users; `playbook-prompts.md` contains the coaching prompts; `playbook-skills.md` contains full Play references. Keep their phase and Play ordering aligned.
- `projects/` is the shared reference kit for Claude/ChatGPT Projects, Microsoft 365 Copilot Notebooks or Agents, and Gemini Skills. Follow its README for platform-specific formats; do not imply that adding reference documents installs all individual skills.
- After library or reference-kit changes, rebuild the generated references and packages in the order below. Keep bundle and plugin contents source-derived, preserve `psk-` identifiers and the license, and distinguish archive/manifest validation from live installation or behavioral testing.
- Keep the full `projects/project-instructions.md` reference. Use `project-instructions-compact.txt` for the Project Instructions box, with a maximum of 7,700 characters including whitespace and newlines. Keep the two versions behaviorally consistent; the build enforces the compact version's size.
- Do not commit, push, change visibility, or send messages unless the user has authorized the action. Honor authorization already given for the current task; do not treat a completed task's publication instruction as permanent authorization. Do not spawn subagents unless requested by the user or specifically required by applicable task instructions.

Maintenance standards and source tracking live in the [internal advanced workspace](https://github.com/Productside/productside-playbook-skills-advanced). This primary library intentionally omits the original project's authoring system, eval suite, and planning documents. Local scripts build the shared references and downloadable packages.

## Build and verify

Run from this repository's root after changes to library content or the reference kit:

```bash
python3 projects/build.py
python3 projects/build.py --check
python3 downloads/build.py
python3 downloads/build.py --check
python3 -m unittest discover -s projects -p 'test_*.py'
python3 -m unittest discover -s downloads -p 'test_*.py'
git diff --check
```

For guidance-only edits, check links and whitespace and confirm the generated references and packages are still current; do not rebuild unchanged downloads unnecessarily. Do not add a new test framework for documentation edits. All applicable checks must pass before an authorized commit. Report any skipped or unavailable checks clearly.

Actual model evals require authorization for that run. Follow the advanced repository's [eval safeguards](https://github.com/Productside/productside-playbook-skills-advanced/blob/main/CLAUDE.md#running-evals); never start a separate Claude CLI session from an agent session or use API keys from a shell profile.

Keep changes focused. Before an authorized push, verify `origin` is the primary Productside repository, confirm its visibility is as expected (public during test-and-learn sessions), and push the requested branch without force. Summarize what changed, how it was checked, and any material limits.
