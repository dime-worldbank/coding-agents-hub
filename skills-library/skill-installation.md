# Skill Installation

A skill is installed by putting its folder where your agent looks for skills. There are three ways to do this:

1. **[Download from this hub](#download-from-this-hub)**: the simplest option for skills kept in this hub. No command-line tools needed.
2. **[`npx skills` CLI](#npx-skills-installation)**: recommended if you are comfortable with the command line. It installs from any GitHub repo and keeps skills up to date.
3. **[Manual installation](#manual-installation)**: copy the folder yourself. A good fallback, and useful for troubleshooting.

## Where Skills Go

Different agents look for skills in different folders. If the skill is in a folder your agent reads, the agent finds it right away. If not, the agent has to spend time and tokens searching for it.

| Agent | Project skill folder | Documentation |
|---|---|---|
| Claude Code | `<project-root>/.claude/skills` | [Claude Code skills](https://code.claude.com/docs/en/skills) |
| GitHub Copilot | `<project-root>/.github/skills`, `.claude/skills`, or `.agents/skills` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Cursor | `<project-root>/.agents/skills` or `.cursor/skills` | [Cursor skills](https://cursor.com/docs/context/skills) |
| Codex | `<project-root>/.agents/skills` | [Build skills](https://learn.chatgpt.com/docs/build-skills) |

`.agents/skills` is the shared folder in the open [Agent Skills](https://agentskills.io) standard, so if your team uses Copilot, Cursor, and Codex, one copy there works for all three. Claude Code uses `.claude/skills`.

### Skill Folder Structure

Within the skills folder, each skill sits in its own folder named after the skill. The skill folder must contain a `SKILL.md` file with the main instructions. Many skills also include optional files that the agent uses as needed. For example:

```
my-skill/
├── SKILL.md           # Main instructions (required)
├── template.md        # Template for the agent to fill in
├── examples/
│   └── sample.md      # Example output showing expected format
└── scripts/
    └── validate.sh    # Script the agent can execute
```

## Download From This Hub

Every skill kept in this hub is published as a zip file. The link always points to the latest version:

```
https://github.com/dime-worldbank/coding-agents-hub/releases/download/<skill-name>-latest/<skill-name>.zip
```

For example, [research-code-review.zip](https://github.com/dime-worldbank/coding-agents-hub/releases/download/research-code-review-latest/research-code-review.zip) or [agent-workflow-builder.zip](https://github.com/dime-worldbank/coding-agents-hub/releases/download/agent-workflow-builder-latest/agent-workflow-builder.zip). All published skills are on the [releases page](https://github.com/dime-worldbank/coding-agents-hub/releases).

1. Download the zip.
2. Unzip it into your agent's skills folder (see [Where Skills Go](#where-skills-go)), so you have, for example, `.claude/skills/research-code-review/SKILL.md`.
3. To update, download the zip again and replace the folder.

## Manual Installation

Copy the skill folder from its repository into your project's skills folder (see [Where Skills Go](#where-skills-go)). Check that `SKILL.md` sits directly inside the skill folder, not one level deeper.

## VS Code Skill Manager Extension

If you are comfortable using command line tools, we recommend skipping to the next section and using the `npx skills` CLI tool for installation and maintenance. This has already been established as the standard approach to install skills, and the VS Code extensions are a layer on top of the same CLI tool.

There is no established standard for how to install skills directly in VS Code, as the early adopters of agents tend to be computer scientists who are comfortable with command line tools. Therefore, it is especially likely that the VS Code tools we currently recommend below will be replaced by another extension or built into the functionality of the agent extensions themselves.

A currently common tool for skill installation in VS Code is `Copilot MCP + Agent Skills Manager`. This extension allows you to search for skills in the marketplace and install them directly from VS Code. It also allows you to manage your installed skills and keep them up to date.

If you are choosing another tool, we recommend checking the download statistics and reviews to ensure it is widely used and trusted by the community.

### Copilot MCP + Agent Skills Manager

TODO: How to use

## npx skills Installation

This is the approach we recommend if you are comfortable with the command line, because it is the established standard. Below are the most common commands. For full instructions, see the [skills CLI documentation](https://www.skills.sh/docs/cli) and its [GitHub README](https://github.com/vercel-labs/skills).

### Prerequisites

- Node.js 22.20 or later (includes `npx`)
- Access to the GitHub repository that holds the skill

### Install a Skill From GitHub

Run from your project folder. No global setup is needed:

```bash
npx skills add <github-org>/<repo>
```

Skills install into the current project by default. Add `-g` to install them for all your projects.

A repository can hold several skills. To install just one, and for a specific agent:

```bash
npx skills add <github-org>/<repo> --skill <skill-name> -a claude-code
```

For example, to install the code review skill from this hub:

```bash
npx skills add dime-worldbank/coding-agents-hub --skill research-code-review -a claude-code
```

Other agent names include `github-copilot`, `cursor`, and `codex`. See the [full list of agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

### List, Check, and Update Skills

```bash
npx skills list      # show installed skills
npx skills check     # check for updates
npx skills update    # update installed skills
npx skills remove <skill-name>
```

Note: `npx skills install` does not install from GitHub. It restores the skills recorded in your project's `skills-lock.json`.
