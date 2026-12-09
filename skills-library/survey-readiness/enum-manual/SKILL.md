---
name: enum-manual
description: Draft an enumerator manual (field manual, interviewer guide, or survey training manual) for a CAPI survey (in-person interviews administered on a tablet or other device), such as an impact evaluation household, firm, or individual survey. Asks the person for the project, the intervention, and an overview of the data collection round, then the questionnaire, then any context, and then asks short, specific questions as it drafts, and produces an English Markdown manual covering the survey purpose, fieldwork procedures and ethics, standardized interviewing, respondent selection, consent, and module-by-module guidance. Use whenever the user mentions an enumerator manual, field manual, interviewer instructions, enumerator guidelines, or wants to turn a questionnaire or XLSForm into field guidance, even if they do not say "manual". Never invents protocols, definitions, contacts, or numbers, and asks instead.
---

# Enumerator manual

This skill drafts an enumerator manual for one CAPI survey (in-person interviews administered on a device), in English. You collect the inputs first, interview the person in short rounds, draft the manual in stages, and deliver one Markdown file. The team converts it to Word, and translates it into the local language, themselves once it is final, using a tool of their choice.

The manual has four sections: introduction, fieldwork procedures and ethics, standardized interviewing, and survey implementation (respondent selection, consent, module guidance). It has no glossary, FAQ, or appendices.

## Core rules

**Ask, do not guess.** The point of the interview rounds is that the manual gets written from real answers. A field manual turns every sentence into an instruction, so a plausible guess becomes a rule that enumerators follow. Never invent a number, date, name, contact, rule, protocol, or definition. If you need a fact you do not have, ask for it.

**Three sources of content.** Every sentence in the manual comes from one of these:

1. **Standing best practice** (etiquette, consent conduct, probing, neutrality, device habits). Write it from `references/fieldwork-and-ethics.md` and `references/standardized-interviewing.md`. This is not invention.
2. **The questionnaire** (question types, skip logic, constraints, units, special codes, recall periods, hints). Write it from the form. Check each claim against the form before you write it.
3. **The person** (their documents and their answers). Everything about the project, the people, the rules, the context, and any definition.

**Keep gaps rare.** Because you ask, few gaps should remain. If the person does not know an answer: for optional content, leave the sentence out. Only when the manual cannot work without it (for example, the consent text, or whom enumerators call with problems), write one `**[TO CONFIRM: what is needed]**` in bold and list it in the chat. Do not fill the manual with placeholders.

**Definitions** come from the form (labels, hints, notes) or from the person. Ask for any term that needs one and the form does not define. Write the definition where the term first appears, in the module entry. Do not write your own and do not import a standard one without the person's agreement. You may suggest a well-known standard in your question, labeled as a suggestion.

**CAPI only.** This skill covers in-person interviews on a device. If the documents describe a phone survey (CATI), or a mix, tell the person this skill covers CAPI only, and offer to draft the CAPI part. Do not write a phone protocol.

**Impact evaluation awareness.** If the project has an intervention or treatment, comparison groups, or a follow-up design, it changes what enumerators may say and do. See "Impact evaluation block" in `references/fieldwork-and-ethics.md`.

**Writing style.** Short sentences. Direct instructions to the enumerator ("Ask every question, even if the answer seems obvious"). Plain language, because many enumerators read in a second language. One concrete example per rule where an example helps. No buzzwords, no exaggeration. Explain the reason for a rule when it is not obvious.

**Questions in chat.** Ask in plain chat, not with a questionnaire tool, because some environments do not have one. Keep each message short. Group questions into themes. Offer a proposed answer where you can, so the person can just confirm. Always accept "skip" or "not applicable".

## Workflow

### 1. Get the required inputs

Your first message asks for these three things and nothing else. Do not read ahead, draft, or create a file until you have the first two.

> To draft the manual I need three things. Send what you have. Short descriptions are fine.
>
> 1. **The project, the intervention, and an overview of the data collection round.** What the project is, where and when it runs, who funds and implements it, and what the intervention is, if there is one (what it is, who gets it, how it was assigned). Then what this survey is for, who is interviewed, who the respondent is, and the language of fieldwork.
> 2. **The questionnaire.** The programmed form (XLSForm, SurveyCTO) or the paper version. If you do not have one yet, describe the modules and what each covers.
> 3. **Anything specific about the context.** Sensitivities, local terms, security, lessons from earlier rounds, or an earlier manual.
>
> Please also confirm that none of the files contain respondent data or personal identifiers, including preloaded names in the form, and that I may use them.

If the person has already given some of these, ask only for what is missing. If item 1 or 2 is missing after they reply, ask for it once more in one short message. Accept a written description in place of a project document, and a description of the modules in place of a form. Item 3 is optional: if they have nothing to add, move on, because you will ask about context again in the intake round.

Accept only a clear yes to the privacy question. If the form contains preloaded respondent names or IDs, ask for a version without them. Do not copy staff names or phone numbers from any document unless the person asks you to.

### 2. Read

Read every document before you ask anything else.

**The form.** A large XLSForm is easier to read in reduced form. Read the survey sheet keeping only these columns: type, name, label, hint, relevant, constraint, constraint message, required, calculation. Read the choices sheet for response codes, especially special codes (don't know, refuse, other). Read the settings sheet for the form title, version, and languages. Read in chunks of roughly 150 rows so you do not lose detail. Use whatever tool you have. Do not write helper scripts into the skill. For a paper questionnaire, read it as written.

**What to infer.** Build a short list of what the documents already tell you:

| Infer | Signals |
|---|---|
| In-person CAPI | GPS, photo or audio-audit questions, roster loops on a tablet, "enumerator observation" items |
| Phone survey (not covered) | Phone consent fields, call-outcome and attempt codes, callback scheduling, no GPS or photos. If you see this, tell the person this skill covers CAPI only |
| Self-administered form | Introductions written to the respondent ("you consent by completing"), no enumerator items. If you see this, ask whether an enumerator will really administer it in person |
| Respondent and unit | Roster, respondent-selection questions, respondent-specific modules |
| Round type | Preloaded baseline fields, "confirm the following information" questions, tracking questions |
| Sensitive topics | Income, savings, debt, health, violence, shocks, assets, decision-making, workplace practices |
| Eligibility | Age checks, screening questions, consent for minors |
| Recall periods | "In the past 12 months", "last week", "since June" |
| Instrument conventions | Special codes, unit questions, "other, specify", `calculation` fields, hints, notes |

### 3. Intake round (before any file)

Send one message with these parts. Keep it to about eight numbered items. Ask only what the documents and the person's earlier answers have not already given.

1. **Confirm what you inferred.** "I read this as a CAPI survey of one individual per interview, in English, with a baseline follow-up design. Is that right?" Name any form feature that looks odd for in-person interviews.
2. **Fieldwork facts.** Use the six clusters under "Fieldwork facts to ask" in `references/fieldwork-and-ethics.md`: team and logistics, reaching respondents, consent and approvals, data handling, quality checks, support and safety. One short item per cluster. Skip clusters the person has already answered.
3. **Instrument conventions.** Use "Instrument conventions to ask" in `references/standardized-interviewing.md`, with your proposed defaults.

If the uploads are thin (for example, only a form), say so: "Without a project description, section 1 will be short." Then ask anyway. Do not refuse.

Wait for the answers. If a blocking gap remains (mode, respondent, consent text), ask a short follow-up. Do not run more than two rounds before drafting.

### 4. Draft sections 1 to 3

Now create `enumerator-manual.md` and write sections 1, 2 and 3 in full, from the answers and the references. Read `references/manual-structure.md`, `references/fieldwork-and-ethics.md` and `references/standardized-interviewing.md` first. Do not paste the manual into the chat. Sections 1 to 3 are never trimmed for length.

Adapt the standing text to this survey: include the conditional blocks the form triggers, fill in every `{{field}}` from the person's answers, and leave no braces behind.

Then pause for confirmations. Send a short message (a few lines) that:
- Says which key choices you made (respondent, what enumerators must not say, consent approach).
- Asks the specific questions that came up while drafting: a rule you needed and did not have, a conflict between documents, or a choice the person should confirm.

If only one or two questions came up, ask them together with the module round in step 5 instead.

### 5. Module round, then section 4

Read `references/module-guidance-patterns.md`. Ask the person what enumerators need to know for each module, as that file describes: list the modules, say what you plan to flag from the form (question IDs, one line each), and ask one open question per module. Do not go through all the questions. Include in the same message anything still missing for section 4.1 (respondent selection) and 4.2 (consent text).

Then write section 4 from the answers, the form, and the project documents.

### 6. Check

Before delivering, check the draft against the documents and the answers, and fix every problem:

- Dates and timelines agree with each other and with the project description.
- Every question ID you cite exists in the form, spelled the same way.
- Every response code you cite matches the form (special codes especially).
- Every definition traces to the form or the person.
- Cross-references and section numbers are correct.
- Each rule sits in one place and is not repeated in another section.
- No `{{` braces remain.
- Every `TO CONFIRM` is one the manual truly needs, and is in your chat list.

### 7. Deliver

Deliver one Markdown file, `enumerator-manual.md`. Start it with the draft note described in `references/manual-structure.md`. Do not create a Word file and do not write open items to a file.

Then send a short message with:

- The file, and one line on what the manual covers.
- The assumptions you made, so the person can correct them.
- Any remaining open items, shown in the chat and grouped by owner (research team, survey firm, supervisors), with the section for each. If there are none, say so.
- Any problems you spotted in the form itself (unclear wording, missing codes, garbled characters), listed separately.
- A note that the manual is in English and can be translated into the fieldwork language afterwards with a tool of their choice. Do not translate it yourself.

Do not restate the manual in the message.
