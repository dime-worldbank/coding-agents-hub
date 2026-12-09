# Enumerator Training Plan (skill)

A skill that designs or reviews enumerator (surveyor) training plans and day-by-day agendas, based on best practices for survey data collection.

## What it does

**Design mode**
- Asks about the survey: respondent type, topics, interview length, mode (CAPI, PAPI, phone), team, languages, and training length. It never asks for the questionnaire.
- Produces one Markdown (.md) file containing a training plan (assumptions, duration rationale, modules, assessment and selection, risks) and a day-by-day agenda, plus a short summary in chat. Word or Excel on request.
- If the requested training length is too short, gives two versions: a minimum viable agenda with risks, and the recommended length.
- Always includes a dedicated field-testing day (test calls for phone surveys), a feedback and fix day, and a selection day.

**Review mode**
- Assesses an existing plan against best practices.
- Returns a verdict, a findings table (issue, why it matters, severity, suggested change), and what is already good.
- Does not rewrite the plan unless the user asks.

## Files

- `SKILL.md`: instructions for both modes (required, loaded when the skill triggers)
- `references/modules.md`: module list, assessment and selection, field testing, conditional modules, duration guide, review checklist

## Installation

Upload the zip where you manage skills (for example Claude settings, Skills, upload), or place the folder in your skills directory.

## Example prompts

- "Plan a 5-day enumerator training for a household survey in Kenya, 60-minute interview, 40 enumerators, SurveyCTO tablets."
- "How long should training be for a 15-minute phone survey with experienced interviewers?"
- "Review this training agenda and tell me what is missing." (paste or upload the agenda)

## Notes

- Duration recommendations and the cap of about 6 instruction hours per day are the skill author's judgment, not an established standard. The skill labels them as such.
- Adjust the duration guide in `references/modules.md` to match your own experience.
