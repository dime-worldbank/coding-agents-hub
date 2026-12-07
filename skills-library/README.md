# Skills Library

A skill is a folder of instructions, and sometimes templates or scripts, that teaches a coding agent how to do one research task well, such as reviewing code, building a reproducibility package, or drafting slides. Copy a skill into your project and the agent uses it when the task comes up.

This library collects skills that are useful for World Bank research teams working in Stata, R, and Python:

- **[External skills](#external-skills)**: recommended skills from other teams and outside authors.
- **[DECDI AI research training skills](#decdi-ai-research-training-skills)**: skills taught in the DECDI AI training sessions.

For the DECDI training skills, the "Training slides" column links to slides that show how to set up and use each skill. Links go to the [AI for Research roadmap](https://dime-worldbank.github.io/ai-research-training/roadmap/) when the skill has a session there, and to the bootcamp slides otherwise.

**To use a skill:** pick one by topic, open its slides, then follow the [installation guide](skill-installation.md) to add it to your project.


## External Skills

Skills written by other teams and outside authors that the hub team recommends. They are maintained in their authors' repositories.

| Topic | Language | Skill Repo | Description |
| --- | --- | --- | --- |
| Coding | Stata | [dylantmoore/stata-skill](https://github.com/dylantmoore/stata-skill) | General Stata best practices to make code agents better at Stata. |
| Economics | Multi | [dphdame/claude-code-econ-starter](https://github.com/dphdame/claude-code-econ-starter) | Starter kit for economists using Claude Code: CLAUDE.md template, verification checklist, and starter skills. |
| Econometrics | Multi | [JonasWeinert/EconAgentSkills](https://github.com/JonasWeinert/EconAgentSkills) | Opinionated agent skills for econometrics research: data, analysis, writing, and communication (DIME conventions). |
| Paper review | Multi | [hanlulong/econ-paper-review-skill](https://github.com/hanlulong/econ-paper-review-skill) | Referee-style report on an economics paper, with verified comments and a revision plan. |
| Paper writing | Multi | [hanlulong/econ-writing-skill](https://github.com/hanlulong/econ-writing-skill) | Economics paper writing assistant synthesizing 50+ writing guides. |

## DECDI AI Research Training Skills

Skills taught in the DECDI AI research training sessions. Most are hosted in the [training repo](https://github.com/dime-worldbank/ai-research-training). The four `wb-paper` / `econ-write` skills work together as one writing workflow: start with `wb-paper-setup`.

| Topic | Language | Skill | Description | Training slides |
|---|---|---|---|---|
| Code review | Multi | [research-code-review](ai-review-code/research-code-review) | Reviews research code packages (Stata, R, Python) for correctness, stability, reproducibility, privacy risks, and maintainability; read-only review first, then approved fixes. | [AI Skills for Code Review](https://dime-worldbank.github.io/ai-research-training/sessions/ai-skills-review-code/slides/) |
| Reproducibility | Multi | [worldbank/wb-reproducible-research-repository](https://github.com/worldbank/wb-reproducible-research-repository/releases/tag/skill-v2026.12.02) | World Bank reproducibility skill, latest release (`skill-v2026.12.02`), for Claude, Claude Code, and Copilot. Builds a reproducibility package from a project. | [AI Skills to Facilitate Reproducible Research](https://dime-worldbank.github.io/ai-research-training/sessions/ai-skills-reproducibility/slides/) |
| Reproducibility | Multi | [reproduce-manual-exhibit](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-2/reproducible-exhibits/skills/reproduce-manual-exhibit) | Rebuilds manually prepared Excel, Word, PDF, or image tables and figures as reproducible Stata, R, or Python workflows from source data. | [Bootcamp slides](https://dime-worldbank.github.io/ai-research-training/bootcamp/sessions/day-2/reproducible-exhibits/) |
| Slides | Multi | [prepare-slides](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-3/ai-skills-slides/skills/prepare-slides) | Builds, improves, rebrands, or reviews DECDI research decks in Quarto/Reveal.js, Beamer/LaTeX, or PowerPoint. | [Using AI to Automate Research Outputs](https://dime-worldbank.github.io/ai-research-training/sessions/ai-skills-slides/slides/) |
| Literature | Multi | [literature-search](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-3/literature-session/skills/literature-search) | Searches OpenAlex and Semantic Scholar from the terminal to find papers, map a literature, list citing papers, and verify references are real. | [Bootcamp slides](https://dime-worldbank.github.io/ai-research-training/bootcamp/sessions/day-3/literature-session/) |
| Workflow design | Multi | [agent-workflow-builder](ai-skill-building/agent-workflow-builder) | Helps design an agent workflow for a research task. | [Making Your Workflows AI-Enabled](https://dime-worldbank.github.io/ai-research-training/sessions/ai-enabled-workflows/slides/) |
| Writing | Multi | [econ-write](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/skills/econ-write) | Economics paper writing assistant drawing on 50+ writing guides by leading economists; covers all paper types and sections. | [Bootcamp slides](https://dime-worldbank.github.io/ai-research-training/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/) |
| Writing | Multi | [wb-paper-setup](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/skills/wb-paper-setup) | Setup interview that writes a paper profile and writing guides used by wb-paper-write and wb-paper-review. Run once per paper. | [Bootcamp slides](https://dime-worldbank.github.io/ai-research-training/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/) |
| Writing | Multi | [wb-paper-write](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/skills/wb-paper-write) | Personalized drafting and revision of a working paper, following econ-write and the paper profile; takes numbers only from project outputs. | [Bootcamp slides](https://dime-worldbank.github.io/ai-research-training/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/) |
| Writing | Multi | [wb-paper-review](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/skills/wb-paper-review) | Comments on a working paper draft using the author's guides and writes structured comments to a triage file; never edits the manuscript. | [Bootcamp slides](https://dime-worldbank.github.io/ai-research-training/bootcamp/sessions/day-3/writing_and_reviewing_workingpapers/) |

## Give Feedback

Tried a skill? Tell us how it went, whether it worked well, got something wrong, or was hard to set up.

- **Open an issue** in this repository: [new issue](https://github.com/dime-worldbank/coding-agents-hub/issues/new). Name the skill, the agent you used (Claude Code, Copilot, Cursor, Codex), and what happened. Do not paste confidential data or code.
- **Email** [Impact Analytics](mailto:dimeanalytics@worldbank.org) if you prefer not to post publicly.
- For a skill hosted elsewhere, such as the training repo or an outside author's repo, you can also open an issue in that repo.

## Contribute

We welcome skills, fixes, and suggestions for skills to add.

**Suggest a skill to list.** Open an issue or send a pull request that adds a row to the right table: topic, language, link, a one-line description, and the slides link if there is one.

**Add a skill to this hub.**
1. Fork the repository and create a branch.
2. Put the skill in `skills-library/<category>/<skill-name>/`, with a `SKILL.md` at the top of the skill folder. Use an existing category folder or create one. See [Skill Folder Structure](skill-installation.md#skill-folder-structure).
3. Remove build files and personal or confidential content (for example `.DS_Store`, LaTeX `.aux`/`.log` files, real data).
4. Add the skill to the table above.
5. Open a pull request to `main`, describing what the skill does and how you tested it.

When the pull request is merged, a GitHub Action publishes the skill as a zip that people can download from `https://github.com/dime-worldbank/coding-agents-hub/releases/download/<skill-name>-latest/<skill-name>.zip`.

Questions about contributing: [Impact Analytics](mailto:dimeanalytics@worldbank.org).
