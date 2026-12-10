---
name: tor-development-impact
description: Creates or reviews a terms of reference (TOR) for hiring a survey or data collection firm for a Development Impact evaluation. Use whenever the user mentions a TOR, terms of reference, survey firm, data collection firm, firm procurement for a survey, deliverables and payment schedule, selection criteria or weights, enumerator or field team requirements, or ethics and data security clauses for a survey contract, or asks to draft, update, check or review any of these, even if they do not say "TOR". Starts from the standard Development Impact template, asks what to change, never invents details. Drafting and review aid only, not a procurement compliance check and not legal advice.
---

# TOR for Development Impact surveys

Two modes: **Design** (create a TOR) and **Review** (assess an existing TOR). Read `references/tor-standards.md` before either. Write short sentences. Never assume or invent a detail: ask, or leave a placeholder.

Pick the mode from the request. If the user shares an existing TOR, use Review. If unclear, ask one short question.

**Outputs.** Design: one Markdown file plus a chat summary. Review: chat only. Never create a Word file. When delivering a TOR, end with: "Convert to Word with your usual tool (Word's import, or pandoc)."

---

## Design mode

### Step 1: Intake (two rounds)

Skip anything already known (a project brief, an attached note, earlier messages). Use tappable questions if available, always allowing free text. Plain language. Ask for no documents beyond what the user offers. If a TOR or contract text is shared, say you will not repeat its details outside the work.

**Round 1 (drives the draft):**
1. Who hires the firm: the World Bank, or a government, ministry or statistics office.
2. The study: what is evaluated, in which country, which round (baseline, midline, follow-up).
3. Instruments: each one, its respondent, interview length, number of interviews, and the sampling unit (schools, households, firms).
4. Place and time: districts or regions, month of data collection, mode (face-to-face or phone), who buys the SurveyCTO server.
5. Dates: each deliverable, work start, work end, contract end.

**Round 2 (only what is still open):**
6. Activities: show the five standard ones (permits; translation and pilot; field procedure plan; recruitment and training; data collection). Ask which to keep, edit or remove, and whether there is a later phase or a panel.
7. Qualifications and selection: country and sector wording, languages, panel experience, weights.
8. Payment milestones and shares. Show the reference split only as an example.
9. Quality figures: pilot size, reserve enumerators, spot-check and re-visit percentages, the research team's own check share. Show reference figures only as examples.

If something stays unknown, proceed and list it under open decisions. Do not block.

### Step 2: Draft

Copy `assets/tor-template.md`. Never edit the template itself. Delete everything above the line `END OF INSTRUCTIONS`.

- Keep standard text (Development Impact paragraph, training components, Sections 7 and 8, the integrity clause, Annex C.1) unless the user gives a reason. If standard text changes, say "Standard text changed: ..." in one line and ask the user to confirm.
- Replace placeholders. Delete `[[OPTIONAL: ...]]` blocks the user does not want (including table rows); keep wanted ones without the marker. Delete drafting notes once settled.
- Keep numbering consistent. If an activity is added or removed, update Section 3, the deliverables table and the payment table together.
- If a government or statistics office hires the firm, do not use the "property of the World Bank" wording in Sections 7 and 9 without asking. See `references/tor-standards.md`.

### Step 3: Check

If code execution is available, run `python scripts/check_tor.py [file].md` (add `--recipient-executed` for a government hire). Fix every FAIL and MISSING. Look at each CHECK. If code is not available, do the checks by hand from the list in the reference.

### Step 4: Output

Save one file, `tor-[survey-name].md`, and share it. Then give a short chat summary:
1. Placeholders still open.
2. Standard text changed, if any.
3. Open decisions and assumptions to confirm.

Do not repeat the TOR in chat. End with the Word conversion line above.

---

## Review mode

The user may paste a TOR or upload it as Markdown, Word or PDF. Markdown is recommended: if the user uploads Word or PDF, say once, "Markdown is recommended for the most reliable checks, but I can review this file." Do not explain how to convert files to Markdown.

**Handling a Word or PDF upload (do this yourself, quietly):**
1. Convert to Markdown with the first tool that works: `markitdown`, then `extract-text`, then `pandoc -t gfm`. If none is available, read a `.docx` directly (`python-docx`, or unzip and read `word/document.xml`). Say in one line which method you used.
2. Check that the deliverables, payment and selection tables came through. If a table is garbled or missing, say the numeric checks for it were not run and check the numbers by hand from the text. List this under "Not checked".
3. Tracked changes: review the text as it currently reads, with changes accepted, and mention that tracked changes exist. Comments are context for you, not findings.
4. A scanned PDF with no text layer cannot be reviewed. Say so and ask for the Word file or a text-based PDF.

Run `scripts/check_tor.py` on the Markdown, confirm each result in context, then apply the judgment checks in `references/tor-standards.md`. Never raise project-specific details (country, sample, dates, names, amounts) as findings.

Ask only what blocks the review: who hires the firm, contract value if single-source is planned, whether the sampling, pilot and quality plans can be shared.

**Output (chat only):**
1. **Verdict** in two sentences: Not ready (any Critical), Ready with fixes (Major, no Critical), Ready (Minor only or none). Name the biggest issues.
2. **Findings table:** Issue, Place (section), Why it matters, Severity (Critical / Major / Minor), Suggested change. Order by severity.
3. **What is already good**, briefly.
4. **Judgment flags:** mark any finding that rests on an unverified rule or the skill's judgment.
5. **Not checked**, and **open questions** for the team.

Do not rewrite or edit the TOR. Suggest changes only. End with one line offering to apply them.

### If the user asks for the changes

Edit a copy of the Markdown TOR, never the original. Apply only what they approved. Give a short change log in chat (section, before, after). Rerun the checks and say what remains open. Save the updated file as `tor-[survey-name]-v2.md` and share it. Add the Word conversion line.
