---
name: enumerator-training-plan
description: Designs or reviews an enumerator (surveyor, interviewer, field team) training plan and day-by-day agenda based on best practices for survey data collection. Use whenever the user mentions enumerator training, surveyor training, field team training, training agenda or schedule for data collection, how long to train a survey team, or asks to review, check, or improve an existing training plan, even if they don't say "plan" or "agenda". Asks about the survey first (respondents, topics, interview length, mode, team, languages), never asks for the questionnaire itself.
---

# Enumerator training plan

Two modes: **Design** (create a plan and agenda) and **Review** (assess an existing plan). Read `references/modules.md` before either. Describe the standard as "best practices". Do not name the underlying sources.

Pick the mode from the request. If the user shares an existing plan or agenda, use Review. If unclear, ask one short question.

---

## Design mode

### Step 1: Intake (two rounds)

Never ask for the questionnaire. If the user shares a form, manual, or old agenda, take answers from it and ask only about gaps. Skip anything already answered. Plain language.

**Round 1 (these drive the design):**
1. Project and data collection round: what, where, when, intervention if any, what the data is for.
2. What the survey covers: respondent type, who answers vs. who is interviewed, main topics, sensitive content, physical measures.
3. Interview length: median and range, number of visits, interviews per enumerator per day, whether piloted.
4. Mode and tools: CAPI, PAPI or phone; software; audio audits or GPS.
5. Team: roles and numbers, in-house or survey firm, prior experience, number trained vs. hired.
6. Training length: planned or suggested days, or "undecided"; in-person or remote; trainers; budget; safety context.

**Round 2 (only if relevant):** sampling and respondent selection rules, languages and translation approach, quality checks and blinding, permissions needed. Ask only what Round 1 left open.

If something stays unknown, proceed and list it under Assumptions. Do not block.

### Step 2: Set the duration

- **User gave a length:** check it against the required blocks. If it fits, build it. If it is too short, give **two versions**: (a) a minimum viable agenda for their length, with the risks of what is squeezed, and (b) the recommended length. Never silently cut required content.
- **No length given:** recommend one and show the reasoning. Drivers: questionnaire length and complexity, enumerator experience, study design complexity. The guide in `references/modules.md` is the skill author's judgment, not a sourced rule: say so.

Always include rest time, practice time, a dedicated field-testing day, and a selection day. Cap instruction at about 6 hours per day (judgment) and flag any day above it.

### Step 3: Build the agenda

Required blocks, in order (compress or extend to fit, never drop):

1. Opening, icebreaker, what training is assessed on
2. Policies, project overview, team structure
3. Research protocols: respondent interaction, consent, ethics, confidentiality, back checks (say checks exist, never when or which)
4. Instrument module by module (paper first if applicable, then device), with paired then group role play
5. Field protocols and adverse events
6. Daily quiz with same-day feedback; final test near the end
7. **Field testing day on its own.** For phone surveys this is a day of test calls.
8. **Debrief and fix day:** individual feedback, refresher, tool fixes and retest
9. Selection day and final briefing

Label each session's purpose: enumerator training or tool testing. If field testing is not feasible, flag it as a risk and use extended mock interviews.

Add conditional modules only when intake triggers them (see reference).

### Step 4: Output

Write the plan and agenda to one Markdown file, `training-plan-[project-or-survey-name].md`, and share it with the user. Then give a short summary in the reply: recommended length, the top three risks, and any assumptions the user should confirm. Do not repeat the whole file in the reply.

File structure:

1. **Training plan:** objectives; assumptions; duration rationale or fit check; modules on/off with reasons; assessment and selection; field-testing design; staffing and materials; top risks.
2. **Training agenda:** Markdown table with Day, Time, Session, Format, Purpose, Lead. Add a short note under each day if needed.

Separate what is best practice from what is the skill's judgment. If the user asks for Word or Excel instead, make that format.

---

## Review mode

Assess the plan against the required blocks and the checklist in `references/modules.md` (section 6). The user may paste it, upload it, or describe it. If key details are missing (survey length, mode, team experience), note the gap rather than guessing, and ask at most one question if it blocks the review.

**Output:**
1. **Verdict** in two sentences: is the plan ready, and what are the biggest issues.
2. **Findings table:** Issue, Why it matters, Severity (critical / major / minor), Suggested change. Order by severity. Lead with the three most important.
3. **What is already good**, briefly, so the user knows what to keep.
4. **Judgment flags:** mark any finding that rests on the skill's judgment (such as hours per day or duration) rather than best practice.

**Do not rewrite or edit the plan.** Suggest changes only. End with one line offering to produce a revised plan or agenda, and make the revision only if the user says yes.
