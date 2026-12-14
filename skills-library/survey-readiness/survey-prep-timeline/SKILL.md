---
name: survey-prep-timeline
description: Designs or reviews the preparation plan for a primary survey, and builds the timeline backward from the date data collection must start or forward from what is already done. Use whenever the user mentions survey preparation, a pre-fieldwork plan, a survey timeline or Gantt, lead times, "when do we need to start", ethics or procurement timing before fieldwork, hiring a survey firm, field logistics readiness, or asks to check a survey plan for missing steps, even if they don't say "timeline". Covers recruitment strategy, ethics and privacy, questionnaire, pilots, programming, procurement, protocols, quality plan, manual, training, and field logistics. Asks the team for survey type, dates, and durations. Never assumes them. Does not need the questionnaire.
---

# Survey prep plan and timeline

Three modes: **Design** (build a prep plan), **Review** (assess an existing plan), **Timeline** (dates, backward or forward). Read `references/steps.md` before any mode. Read `references/logistics.md` for Review and whenever fieldwork logistics matter. Describe the standard as "best practices". Do not name the underlying sources in chat. Items marked [judgment] are the author's view: say so when a finding rests on one. Write short sentences.

Pick the mode from the request. If the user shares an existing plan or Gantt, use Review. If they give a date and want dates back, use Timeline. If unclear, ask one short question. Read `project-brief.md` first if it exists, and update it at the end with the start date and survey type.

---

## Intake (Design and Timeline)

Never ask for the questionnaire. If the user shares a plan, form, or brief, take answers from it and ask only about gaps. Skip what is known. Use tappable questions if available, always with free text. Plain language.

**Round 1 (these drive the plan):**
1. Survey type and mode: in-person household, school-based, phone, facility or firm, panel follow-up, records retrieval, other.
2. The date data collection must start, or whether it is open. Fixed deadlines. Known blackout dates (see `logistics.md` section 1).
3. What is already done.
4. Whether a firm will be hired, and the procurement track (Bank-executed or client-executed). Do not default to either.
5. Instrument: new, adapted, or a follow-up. Whether this place has been surveyed before.
6. The team's own durations for ethics, procurement, questionnaire, pilot, programming, and training, and who owns each step.

**Round 2 (only if Round 1 left a gap):** who writes the field plan; whether the TOR is finalised before or after the pilot; whether procurement runs alongside questionnaire work; permits needed; remote or in-person training.

If the team lacks a duration, show the suggested range with its basis, then ask them to choose or give their own. Do not block on other unknowns: proceed and list them under Assumptions.

If the team shares an existing plan or Gantt, ask: "Please confirm it holds no personal identifiers and you may share it here." Accept only a clear yes.

---

## Design mode

1. Load `references/steps.md` once. Mark each step as applies, does not apply (say why), or done. Add steps from `logistics.md` only where the survey needs them.
2. Assign an owner to every step. Where the team has not said, suggest one and mark it as a suggestion.
3. Run **Timeline mode** for dates once durations are confirmed.
4. Check the plan against the sequencing rules in `steps.md` section 2.
5. Write the plan to one Markdown file, `survey-prep-plan-[survey-name].md`, and share it. In chat, give a short summary: the earliest or latest dates, the critical path, the top three risks, and the assumptions to confirm. Do not repeat the file.

File structure:
1. **Plan:** survey type and assumptions; steps that apply with owner and dependencies; steps that do not apply, with reasons; open questions.
2. **Schedule:** the table from the script (step, owner, start, end, notes).
3. **Risks and flags:** the critical path, steps with no owner, steps before today, blackout overlaps, unconfirmed durations.

Separate best practice from the skill's judgment. If the user asks for Excel, convert the Markdown schedule with the xlsx skill.

---

## Review mode

Assess the plan against `steps.md` (steps and sequencing rules) and the checklist in `logistics.md` section 5. The user may paste it, upload it, or describe it. If key details are missing (survey type, start date, firm or not), note the gap and ask at most one question, and only if it blocks the review. If the plan has dates and durations, run Timeline mode on it to test whether it fits.

**Output:**
1. **Verdict** in two sentences: is the plan ready, and what are the biggest issues.
2. **Findings table:** Issue, Why it matters, Severity (critical, major, minor), Suggested change, Basis (best practice or judgment). Order by severity. Lead with the three most important.
3. **What is already good**, briefly, so the user knows what to keep.
4. **Open questions**, including every duration the team has not confirmed.

**Do not rewrite or edit the plan.** Suggest changes only. End with one line offering to produce a revised plan, and make it only if the user says yes.

---

## Timeline mode

1. Write `plan.json` with the confirmed durations, dependencies, owners, and blackout dates. Set `weeks` to `null` for any duration the team has not confirmed. Set `from_date` to today (the script uses `from_date` before `--today`).
2. Run `python scripts/build_timeline.py plan.json --mode backward` (from the start date) or `--mode forward` (from what is done). Add `--md schedule.md` to save the table. Add `--today YYYY-MM-DD` to set the date.
3. The script stops and lists any unconfirmed duration. Ask the team for them, then rerun. Use `--allow-unconfirmed` only to show a draft, and label it a draft in the reply.
4. Do the date arithmetic with the script, never by hand.
5. Read the output. A "does not fit" result is the main finding: say by how many weeks, and name the critical path. Then give two or three options with trade-offs and a recommendation. Options include overlapping steps (for example, procurement alongside questionnaire work, or drafting the TOR early), removing optional steps, moving the start date, and adding resources. Do not shorten a step yourself. Ask the team.
6. Do not use the "six months" rule to prove a plan works. It is a heuristic. The script decides.

Report: (1) the schedule as a table (step, owner, start, end); (2) the critical path; (3) flags (no owner, before today, blackout overlap, unconfirmed); (4) open questions.

---

## Keep it light

Do not read documents you do not need. Use the script for dates. Do not restate the step list in chat. Show only steps that apply. Do not invent durations, permits, or institutional rules the team has not given. Say what is best practice and what is your interpretation.
