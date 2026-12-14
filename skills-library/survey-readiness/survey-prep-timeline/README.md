# survey-prep-timeline

An AI-agent skill that plans the preparation of a primary survey, or reviews an existing prep plan, based on best practices for survey data collection. It lists every step that should happen before fieldwork, checks that none is missing, and builds a timeline from the date data collection must start, or from what is already done.

You tell it about your survey. It asks a few short questions, then gives you a plan, a schedule, and the risks. It never asks for the questionnaire. It does not invent facts about your project or your approval times: it states its assumptions or asks you instead.

**Status:** Draft for feedback

## What you give it

1. **The survey.** Type and mode (in-person household, school-based, phone, panel follow-up, records retrieval), and whether the instrument is new, adapted, or a follow-up.
2. **The dates.** When data collection must start, or "open". Fixed deadlines and blackout dates such as harvest, rainy season, holidays, elections, and school terms.
3. **What is done and who does what.** Steps already finished, whether a firm will be hired, and which procurement track applies.
4. **Your own durations.** Ethics, procurement, questionnaire, pilot, programming, and training. If you do not have one, the skill shows a suggested range and asks you to choose.

For a review, share the existing plan or Gantt instead (pasted or attached).

## What you get

**Design mode**
- `survey-prep-plan-[survey-name].md`: the plan, the schedule, and the risks.
- A short summary in the chat: dates, the critical path, the top three risks, and the assumptions to confirm.

**Review mode**
- A verdict, then a findings table in the chat: issue, why it matters, severity (critical, major, minor), suggested change, and whether it rests on best practice or judgment. It also notes what is already good.
- No edits to your plan. It offers a revised version and makes one only if you say yes.

**Timeline mode**
- A table with the latest start and end of each step so data collection starts on your date, and by how much you are short. Or, going forward, the earliest possible start of data collection.
- The critical path: the chain of steps that sets the date.

Excel versions are available on request, made from the Markdown.

## What the plan covers

29 steps in these groups. Only the ones that apply to your survey are shown.

1. **Design and approvals:** objectives, recruitment strategy, sampling, ethics, privacy and data security, local permissions.
2. **Instrument:** development, pre-pilot, content pilot, translation, programming, data pilot, revision.
3. **Field design:** survey protocols, budget and fieldwork plan, data quality assurance plan.
4. **Procurement:** TOR, firm procurement and contract.
5. **Logistics:** vehicles, insurance, base, devices, tracking sheets, gifts, materials, communication.
6. **People:** enumerator manual, training plan, recruitment, training and selection.
7. **Go-live:** field plan review, buffer, start of data collection, and the work after fieldwork.

## How it works

**Design mode**

1. **Intake.** It asks about the survey, the dates, what is done, the firm, and your durations. It skips what you already answered.
2. **Steps.** It marks each step as applies, does not apply (with a reason), or done, and names an owner for each.
3. **Dates.** It writes the steps, durations, and dependencies to a plan file and runs a script, so dates are calculated, not estimated.
4. **Delivery.** It writes the Markdown file and summarises the key points in the chat.

**Review mode**

1. It compares your plan with the step list, the sequencing rules, and a checklist of common gaps.
2. If your plan has dates, it tests whether it fits.
3. It reports the verdict and findings, ordered by severity, and stops unless you ask for changes.

## What the flags mean

- **Does not fit:** the latest start of a step is before today. The report says by how many weeks, and which chain of steps sets the date.
- **Critical path:** a step on the longest chain of durations leading to the start of data collection. A delay here moves the start date.
- **No owner:** a step has nobody named.
- **Overlaps a blackout:** a fieldwork step falls in a window you named.
- **Duration unconfirmed:** the team has not confirmed it. The script stops until you do, or marks a labelled draft.

## About durations

The suggested durations come from internal Impact Analytics session guidance and the DIME Wiki. Some steps have no source and are marked as judgment. Treat all of them as prompts for your team's own numbers. The "at least six months" rule is a heuristic: if every step runs strictly one after another, the chain is often longer, and the plan only holds if procurement overlaps questionnaire work and piloting. The script, not the rule, decides.

## Install

There are two ways to install the skill. Use the first in Claude on the web or desktop. Use the second in an agent that works in your project folder, such as Claude Code or GitHub Copilot in VS Code.

### Option 1: Add the `.skill` file to Claude

In Claude (claude.ai or the desktop app), open Settings, go to the Skills section, and upload `survey-prep-timeline.skill`. Then start a new chat and ask Claude to plan a survey preparation, or to review one. Menu names change, so check the current Claude documentation if you cannot find the option.

### Option 2: Copy the folder into your project

Copy the complete `survey-prep-timeline/` folder into your project's skills directory. Do not copy only `SKILL.md`, because the skill also depends on its `references/` and `scripts/` folders.

```text
your-project/
└── .agents/
    └── skills/
        └── survey-prep-timeline/
            ├── SKILL.md
            ├── README.md
            ├── references/
            ├── scripts/
            └── tests/
```

Then prompt the agent:

```text
Read .agents/skills/survey-prep-timeline/SKILL.md and use it to plan the
preparation for our survey. Data collection must start on [DATE].
```

To review an existing plan:

```text
Read .agents/skills/survey-prep-timeline/SKILL.md and review the prep plan
in [PATH TO FILE]. Suggest changes only; do not edit the plan.
```

| Tool | Where the `survey-prep-timeline/` folder goes |
|---|---|
| Claude Code | Project: `.claude/skills/survey-prep-timeline/`. Personal: `~/.claude/skills/survey-prep-timeline/` |
| GitHub Copilot in VS Code | Project: `.github/skills/survey-prep-timeline/`, `.claude/skills/survey-prep-timeline/`, or `.agents/skills/survey-prep-timeline/`. Personal: `~/.copilot/skills/survey-prep-timeline/` |

Skill locations are set by each tool and may change. If a tool does not find the skill, check its current documentation.

## Requirements

Python 3 for the date script. It reads a small plan file and prints a Markdown table. It reads and writes no Word or Excel file. Without code execution the agent can build the plan and the coverage list in the chat, but it will not calculate dates by hand.

## Privacy

The skill does not need respondent data or the questionnaire. If you share a plan, Gantt, or brief, remove personal identifiers first, and confirm you may share it.

## Example prompt

Edit the brackets and send it with any files attached.

```text
Use the survey-prep-timeline skill to design a preparation plan.

1. Survey: [e.g. "Follow-up household survey for an irrigation impact
evaluation in Rwanda. Adapted instrument, in person, CAPI."]

2. Dates: [e.g. "Data collection must start 1 June 2027. Rainy season
mid-January to mid-March. Local elections in February."]

3. Done so far and team: [e.g. "Sampling plan agreed. Firm to be hired,
Bank-executed. I own the plan; a consultant owns the questionnaire."]

4. Durations I know: [e.g. "Ethics: 8 weeks. Procurement: 14 weeks."
or "Please suggest ranges."]
```

To review a plan instead:

```text
Use the survey-prep-timeline skill to review the attached prep plan
against best practices. Suggest changes only.
```

## About assumptions

The skill does not block when information is missing. It states its assumption in the plan, for example "assumed procurement runs alongside questionnaire work, not confirmed". An assumption is a gap to confirm, not an error. The chat summary lists the assumptions to check. The one exception is durations: it will not schedule an unconfirmed duration as if it were known.

## How it decides what to write

Every part of the plan comes from one of three sources.

1. **Standing best practice** (the step list, sequencing rules, and logistics checks). The skill writes this itself and adapts it to your survey.
2. **Your answers** (survey type, dates, blackout dates, durations, owners). The skill uses these to choose steps and set dates.
3. **The skill's judgment** (some duration ranges and the severity ratings in a review). These are labelled, and you can correct them against your own experience.

## Folder contents

- `SKILL.md`: the rules and workflow the agent follows, for all three modes.
- `references/steps.md`: the step list with durations and sources, the sequencing rules, notes by survey type, and the plan file format.
- `references/logistics.md`: timing and blackout prompts, the field logistics layer, tracking and protocols, remote surveys, and the review checklist.
- `scripts/build_timeline.py`: the scheduling script.
- `tests/`: a sample plan and `run_tests.py`.

## Limitations

- It plans preparation, not budgets or staffing.
- It does not know your approval or procurement times. You supply them.
- The step list assumes a primary survey with a research team. Remove steps that do not apply and say why.

## Feedback or questions

Please send comments to dimeanalytics@worldbank.org or as an issue on the repository. Useful feedback: steps that are missing, durations that are out of date, and survey types the list does not fit.
