# enum-training-plan

An AI-agent skill that designs a training plan and day-by-day agenda for survey enumerators, or reviews an existing one, based on best practices for survey data collection.

You tell it about your survey. It asks a few short questions, then gives you a Markdown file with the plan and the agenda. It never asks for the questionnaire. It does not invent facts about your project: it states its assumptions or asks you instead.

**Status:** Draft

## What you give it

1. **The project and the data collection round.** What the project is, where and when it runs, and what the intervention is, if there is one. What the data is for.
2. **What the survey covers.** Who is interviewed, who answers, the main topics or modules, anything sensitive, and any physical measures. A description is enough; you do not need to share the questionnaire.
3. **Interview length, mode, and team.** Median and range of interview time, CAPI, paper, or phone, and the number and experience of enumerators.
4. **Training length and constraints.** The number of days planned, or "undecided", and whether training is in person or remote.

For a review, share the existing plan or agenda instead (pasted or attached).

Short descriptions are fine. If something is missing, the skill proceeds and lists it as an assumption.

## What you get

**Design mode**
- `training-plan-[survey-name].md`, one file with the training plan and the day-by-day agenda.
- A short summary in the chat: recommended length, top three risks, and assumptions to confirm.

**Review mode**
- A verdict, then a findings table in the chat: issue, why it matters, severity (critical, major, minor), and a suggested change. It also notes what is already good.
- No edits to your plan. It offers a revised version and makes one only if you say yes.

Word or Excel versions are available on request.

## What the plan contains

1. **Training plan:** objectives, assumptions, duration rationale or fit check, modules switched on or off and why, assessment and selection, field-testing design, staffing and materials, and top risks.
2. **Training agenda:** a table with Day, Time, Session, Format, Purpose, and Lead.

The agenda always includes these blocks, in this order:

1. Opening and what training is assessed on
2. Policies, project overview, and team structure
3. Research protocols: consent, ethics, confidentiality, back checks
4. Instrument module by module, with paired and group role play
5. Field protocols and adverse events
6. Daily quizzes with same-day feedback, and a final test
7. A dedicated field-testing day (test calls for phone surveys)
8. A debrief and fix day
9. A selection day and final briefing

Conditional modules (translation, children, health measures, phone surveys, remote training) are added only when your answers call for them.

## How it works

**Design mode**

1. **Intake, round 1.** It asks six questions: project, survey coverage, interview length, mode and tools, team, and training length. It skips anything you already answered.
2. **Intake, round 2.** It asks follow-ups only where round 1 left a gap, such as sampling rules, languages, quality checks, or blinding.
3. **Duration.** If you gave a length, it checks the plan fits. If it is too short, it gives two versions: a minimum viable agenda with the risks, and the recommended length. If you gave none, it recommends one and shows its reasoning.
4. **Agenda.** It builds the required blocks, caps instruction at about 6 hours a day, and labels each session as enumerator training or tool testing.
5. **Delivery.** It writes the Markdown file and summarizes the key points in the chat.

**Review mode**

1. It reads your plan and checks it against the required blocks and a checklist of common gaps.
2. It reports the verdict and findings, ordered by severity, and flags where a finding rests on judgment rather than best practice.
3. It stops there unless you ask for changes.

## Install

There are two ways to install the skill. Use the first in Claude on the web or desktop. Use the second in an agent that works in your project folder, such as Claude Code or GitHub Copilot in VS Code.

### Option 1: Add the `.skill` file to Claude

Use the packaged `enum-training-plan.skill` file. In Claude (claude.ai or the desktop app), open Settings, go to the Skills section, and upload `enum-training-plan.skill`. Then start a new chat and ask Claude to plan an enumerator training, or to review one. Menu names change, so check the current Claude documentation if you cannot find the option.

### Option 2: Copy the folder into your project

Copy the complete `enum-training-plan/` folder into your project's skills directory. Do not copy only `SKILL.md`, because the skill also depends on its `references/` folder.

For example:

```text
your-project/
└── .agents/
    └── skills/
        └── enum-training-plan/
            ├── SKILL.md
            ├── README.md
            └── references/
```

Then prompt the agent:

```text
Read .agents/skills/enum-training-plan/SKILL.md and use it to design an
enumerator training plan for our survey. Details: [DESCRIPTION OF YOUR
SURVEY, OR PATH TO A PROJECT DESCRIPTION].
```

To review an existing plan:

```text
Read .agents/skills/enum-training-plan/SKILL.md and review the training plan
in [PATH TO FILE]. Suggest changes only; do not edit the plan.
```

The skills directory depends on the tool:

| Tool | Where the `enum-training-plan/` folder goes |
|---|---|
| Claude Code | Project: `.claude/skills/enum-training-plan/`. Personal: `~/.claude/skills/enum-training-plan/` |
| GitHub Copilot in VS Code | Project: `.github/skills/enum-training-plan/`, `.claude/skills/enum-training-plan/`, or `.agents/skills/enum-training-plan/`. Personal: `~/.copilot/skills/enum-training-plan/` |

Skill locations are set by each tool and may change. If a tool does not find the skill, check its current documentation.

## Privacy

The skill does not need respondent data or the questionnaire. If you share a form, a manual, or an old agenda, remove any respondent data and personal identifiers first. Follow-up forms often contain preloaded names and IDs, so check the form too.

## Example prompt

Edit the brackets and send it with any files attached.

```text
Use the enum-training-plan skill to design a training plan and agenda.

1. Project and data collection round:
[What the project is, where and when it runs, the intervention if any, and
what the data is for. e.g. "Follow-up household survey for an irrigation
impact evaluation in Rwanda."]

2. What the survey covers:
[Respondent type, main topics, anything sensitive. e.g. "Main agricultural
decision maker. Modules on plots, inputs, sales, and household finances.
Finance questions are sensitive."]

3. Interview length, mode, and team:
[e.g. "About 60 minutes (45 to 90). CAPI on SurveyCTO tablets. 40
enumerators and 8 supervisors, hired through a survey firm, mixed
experience. Fieldwork in Kinyarwanda."]

4. Training length and constraints:
[e.g. "Planned 5 days, in person." or "Undecided, please recommend."]
```

To review a plan instead:

```text
Use the enum-training-plan skill to review the attached training agenda
against best practices. Suggest changes only.
```

## About assumptions

The skill does not block when information is missing. It states its assumption in the plan, for example "assumed 45-minute median interview, not confirmed".

- An assumption is a gap to confirm, not an error.
- The chat summary lists the assumptions to check.
- Before training starts, confirm each assumption or correct the plan.

## How it decides what to write

Every part of the plan comes from one of three sources.

1. **Standing best practice** (required agenda blocks, core modules, quizzes, field testing, selection). The skill writes this itself and adapts it to your survey.
2. **Your answers** (respondents, interview length, mode, team, languages, constraints). The skill uses these to choose modules and set the length.
3. **The skill's judgment** (the rough duration guide and the cap of about 6 instruction hours a day). These are starting estimates, not established standards. The skill labels them, and you can correct them against your own experience.

## Folder contents

- `SKILL.md`: the rules and workflow the agent follows, for both modes.
- `references/modules.md`: the module list, assessment and selection, field testing, conditional modules, duration guide, and review checklist.

## Feedback or questions

Please send comments to dimeanalytics@worldbank.org or as an issue on the repository.
