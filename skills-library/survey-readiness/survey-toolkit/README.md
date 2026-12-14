# survey-toolkit

An AI-agent skill that acts as the single starting point for survey preparation. It asks what you need now, asks a few short questions, and hands you to the right survey skill with your answers, so your team is not asked the same thing twice.

You tell it what you need. It does not do the other skills' work and it does not invent facts about your project: if a detail is missing, it asks or leaves it blank.

**Status:** Draft

## What you give it

1. **What you need now.** A survey plan or timeline, a TOR, a form check (paper vs programmed), an enumerator manual, or a training plan. If unsure, one line on what you are trying to do.
2. **A few project details.** Only what the chosen skill needs (see the table below). Short answers are fine, and "don't know" is fine.

You do not need to share the questionnaire or any respondent data.

## What you get

- A one-line routing: which skill, and what it will produce.
- Your answers passed on to that skill as a few `key: value` lines, so it does not ask again.
- After the skill finishes, a question about what you need next. Earlier answers are reused.

The agent does not write plans, TORs, manuals, or forms itself. The skills below do.

## The skills it connects

| Skill | Does |
|---|---|
| `xlsform-paper-sync` | Reviews forms, compares paper and programmed versions, creates one from the other |
| `survey-prep-timeline` | Plans every step and builds a timeline |
| `tor-development-impact` | Creates or reviews a TOR (Development Impact) |
| `enum-manual` | Writes the enumerator manual |
| `enum-training-plan` | Plans the training and testing |

Install only the skills you need. Each works alone. If the skill you need is not installed, the agent says so in one line and stops.

## How it works

1. **Need.** It asks one tappable question: plan or timeline, TOR, form, manual, training, or not sure.
2. **Intake.** It asks only the details that skill needs and skips anything you already gave. One round.
3. **Route.** It names the skill and what it will produce.
4. **Hand over.** It passes your answers on and steps back.
5. **Next.** When the skill finishes, it asks what you need next.

If no skill fits your request, it says so in one line and stops.

## The intake questions

Blank is fine. Nothing is guessed. Dates are YYYY-MM-DD.

| Need | Details asked |
|---|---|
| Any | Survey name, country, survey type, mode |
| Plan or timeline | Instrument (new, adapted, follow-up), firm hired, data collection start, panel |
| TOR | Executed by, units, respondents, sample size, languages, start and end dates, panel |
| Form | Platform, languages, file names, style guide |
| Enumerator manual | Languages, platform, file names |
| Training plan | Languages, sample size, data collection start |

## Install

There are two ways to install the skill. Use the first in Claude on the web or desktop. Use the second in an agent that works in your project folder, such as Claude Code or GitHub Copilot in VS Code.

### Option 1: Add the `.skill` file to Claude

Use the packaged `survey-toolkit.skill` file. In Claude (claude.ai or the desktop app), open Settings, go to the Skills section, and upload `survey-toolkit.skill`. Then start a new chat and ask where to begin with your survey. Menu names change, so check the current Claude documentation if you cannot find the option.

### Option 2: Copy the folder into your project

Copy the `survey-toolkit/` folder into your project's skills directory.

For example:

```text
your-project/
└── .agents/
    └── skills/
        └── survey-toolkit/
            ├── SKILL.md
            └── README.md
```

Then prompt the agent:

```text
Read .agents/skills/survey-toolkit/SKILL.md. We are preparing a survey in
[COUNTRY]. What should we do next?
```

The skills directory depends on the tool:

| Tool | Where the `survey-toolkit/` folder goes |
|---|---|
| Claude Code | Project: `.claude/skills/survey-toolkit/`. Personal: `~/.claude/skills/survey-toolkit/` |
| GitHub Copilot in VS Code | Project: `.github/skills/survey-toolkit/`, `.claude/skills/survey-toolkit/`, or `.agents/skills/survey-toolkit/`. Personal: `~/.copilot/skills/survey-toolkit/` |

Skill locations are set by each tool and may change. If a tool does not find the skill, check its current documentation. Install the skills it routes to in the same way.

## Privacy

The agent does not need respondent data or the questionnaire. It does not collect personal data, phone numbers, or emails. If you paste one, it does not carry it forward and says so. If you share a form or manual with another skill, remove respondent data and personal identifiers first.

## Example prompt

Edit the brackets and send it with any files attached.

```text
Use the survey-toolkit skill.

We are preparing a [TYPE, e.g. household] survey in [COUNTRY].
Right now we need: [plan or timeline / TOR / form check / enumerator
manual / training plan / not sure].
What we know so far: [e.g. "tablets on SurveyCTO, two languages, start
date 2027-03-01, no firm hired yet." Leave blank what is not decided.]
```

Or just ask: "where do we start?" and answer its questions.

## About missing details

The agent does not block when information is missing. It asks once, and if you do not know, it passes the gap on as blank.

- A blank is a gap to confirm, not an error.
- The agent never fills a blank from a default or a guess.
- Before a skill relies on a date or sample size that may have changed, it confirms the value with you.

## How it decides what to ask

1. **Your need.** It asks only for the details the chosen skill uses.
2. **Your earlier answers.** It does not ask twice in the same chat.
3. **The skill's own rules.** Each skill still asks its own deeper questions. The agent does not restate them.

## Limitations

- Your answers live in the chat. They are not saved between sessions.
- No skill covers ethics, sampling, pilot, questionnaire design, or the data quality plan. The agent says so and stops.
- The intake lists are based on the connected skills' known inputs, and may drift if those skills change. Check them against each skill.

## Folder contents

- `SKILL.md`: the rules and workflow the agent follows.
- `README.md`: this file.

## Feedback or questions

Please send comments to dimeanalytics@worldbank.org or as an issue on the repository.
