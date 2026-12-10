# TOR for Development Impact Surveys

`tor-development-impact` is a reusable AI-agent skill for creating and reviewing the terms of reference (TOR) used to hire a survey firm for a Development Impact survey.

**Status:** draft for feedback. It is a drafting and review aid. It does not check procurement rules and is not legal advice.

| Task | You get |
|---|---|
| Create a TOR | The standard template updated in conversation: project, instruments, timeline, activities, qualifications, payment, selection weights. **One Markdown file** plus a short chat summary of open decisions. |
| Review a TOR | Upload Word, PDF or Markdown (**Markdown is recommended** for the most reliable checks). **Chat output only**: verdict, findings table (Critical / Major / Minor), what is good, judgment flags, open questions. Changes are made only if you ask, on a copy. |

Output is Markdown only. Convert to Word with your usual tool (Word's import, or `pandoc tor.md -o tor.docx`).

## Quick start

Install the `.skill` file, or copy the whole `tor-development-impact/` folder into your skills directory. Do not copy only `SKILL.md`: it needs `assets/`, `references/` and `scripts/`.

Then prompt: "Create a TOR for our [SURVEY] in [COUNTRY]" or "Review this TOR" with the file attached.

## How it works

1. **Intake in two rounds.** Round 1: who hires the firm, the study, instruments, place, mode, dates. Round 2 only if needed: activities, qualifications, payment, quality figures. Unknowns become open decisions, not guesses.
2. **Draft** from the template. Standard text stays unless you say otherwise; any change is flagged.
3. **Check** with `scripts/check_tor.py` (needs Python 3), or by hand if code is not available.
4. **Deliver** one `.md` file and a chat summary.

## Reading a review

| Verdict | Meaning |
|---|---|
| Not ready | At least one Critical finding |
| Ready with fixes | No Critical, at least one Major |
| Ready | Minor findings only, or none |

After a review, reply with which fixes to apply (for example "apply 1, 2 and 4, skip 3"). The agent edits a copy and logs each change.

## What the checks cover

- Placeholders or drafting notes left in the text.
- All required sections present.
- Every activity has a deliverable and a payment milestone, with matching numbers across duties, deliverables and payment.
- Payment shares and selection weights add to 100.
- Deliverable dates sit inside the work period.
- Percentages for spot checks and re-visits, listed so you can reconcile them.
- Required clauses: ownership, data security, consent, review board, reserve enumerators, daily upload, weekly reports, integrity remedies.
- Judgment checks by the agent: scope, field procedure plan, training, data deliverables, devices, and consistency with your sampling, pilot and quality plans.

## If a government or statistics office hires the firm

The template is written for a firm hired by the World Bank. The agent asks what the recipient's contract says on ownership, confidentiality, ethics and security, and does not reuse the Bank wording without asking.

## Limitations

- The template comes from one project TOR. Some wording suits school or household surveys. Edit or remove what does not fit.
- The USD 50,000 single-source threshold and the privacy office rule are unverified. Confirm with procurement.
- Dollar figures in the Development Impact paragraph are copied from the source TOR. Confirm they are current.
- The checker reads the template's layout. A TOR laid out very differently needs a manual check of the numbers.
- Word and PDF uploads are converted by the agent and can lose table layout. If tables don't come through, the agent says which numeric checks were not run. Scanned PDFs without text cannot be reviewed. Tracked changes are reviewed as accepted.

## Folder contents

- `SKILL.md`: instructions the agent follows.
- `assets/tor-template.md`: the template.
- `references/`: standards and review checks, sources.
- `scripts/check_tor.py`: the consistency checker.

## Feedback

Send comments to Impact Analytics: sections that do not fit your survey type, checks that should change severity, wording that needs updating.
