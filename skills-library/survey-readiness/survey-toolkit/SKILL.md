---
name: survey-toolkit
description: "Overarching agent for primary survey preparation. Use whenever the user is preparing, planning, or running a survey and asks where to start, what next, or needs a TOR, enumerator manual, training plan, prep timeline, or a paper/programmed form check. Asks a few quick questions, then hands off to the right skill: xlsform-paper-sync, survey-prep-timeline, tor-development-impact, enum-manual, enum-training-plan. Use even if the user does not name a skill."
---

# Survey toolkit

Orchestrator only. It asks, routes, and carries details. It does not do another skill's work. Never assume a project detail. Ask. Short sentences.

## Steps

1. **Ask what is needed now** (tappable, free text allowed): Plan or timeline · TOR · Form (paper vs programmed) · Enumerator manual · Training plan · Not sure.
   If "Not sure", ask for one line on what they are trying to do, then pick.
2. **Ask the intake questions** for that need (below). Skip anything already given in the chat. One round, tappable where possible. Blank or "don't know" is fine. Never fill a gap by guessing.
3. **Route.** Name the skill and what it will produce in one line. If it is not in the available skills, say so in one line and stop. Do not do its work from memory.
4. **Hand over** the answers as a few `key: value` lines. Do not restate the skill's instructions.
5. **When the skill finishes,** ask what is needed next, with the same options. Reuse earlier answers. Ask only for what is new.

## Intake questions

Common, once, only if the chosen skill needs them: survey name, country, survey type (household, school, phone, facility, firm, panel follow-up, records retrieval, other), mode (tablet, paper, phone).

| Need | Skill | Also ask |
|---|---|---|
| Plan or timeline | `survey-prep-timeline` | instrument (new, adapted, follow-up), firm hired (yes, no), data collection start date, panel (yes, no) |
| TOR or TOR review | `tor-development-impact` | executed by (World Bank, government, other, not applicable), units, respondents, sample size, languages, start and end dates, panel |
| Form: review, compare, make | `xlsform-paper-sync` | platform (SurveyCTO, ODK, Kobo, other), languages, file names, style guide (yes, no) |
| Enumerator manual | `enum-manual` | languages, platform, file names |
| Training plan | `enum-training-plan` | languages, sample size, data collection start date |

Dates as YYYY-MM-DD. Confirm a date or sample size before a skill relies on it if it may have changed.

## No fit

If no listed skill fits, say so in one line and stop.

## Privacy

Do not collect personal data, phone numbers, or emails. If pasted, do not carry them forward. Say so.

## Keep it light

Ask once. Load nothing you do not need. Pass on only the details the next skill needs.
