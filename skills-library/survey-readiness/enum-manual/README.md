# enum-manual

An AI-agent skill that drafts an enumerator manual (field manual) for a CAPI survey, such as an impact evaluation household, firm, or individual survey.

You share three things. The skill reads them, asks you a few short questions, drafts the manual in stages, and gives you a Markdown file. It never invents protocols, definitions, contacts, or numbers: it asks you instead.

**Status:**  Draft

## What you give it

1. **The project, the intervention, and an overview of the data collection round.** What the project is, where and when it runs, who funds and implements it, and what the intervention is, if there is one (what it is, who gets it, how it was assigned). Then what the survey is for, who is interviewed, who the respondent is, and the language of fieldwork.
2. **The questionnaire.** The programmed form (XLSForm, SurveyCTO) or the paper version. If you do not have one yet, describe the modules and what each covers.
3. **Anything specific about the context.** Sensitivities, local terms, security, lessons from earlier rounds, or an earlier manual.

Short descriptions are fine. The skill will not start drafting until it has the first two.

## What you get

- `enumerator-manual.md`, the manual in English, which can then be translated into the local language.
- A short list of open items in the chat, if any remain, grouped by owner (research team, survey firm, supervisors).
- Notes on any problems it spotted in the form, such as unclear wording or missing codes.

Convert the Markdown to Word with a tool of your choice once the manual is final. Translate it into the required language with a tool of your choice.

## What the manual contains

1. **Introduction:** purpose, how the data will be used, who is interviewed, the questionnaire, and (if there is an intervention) what enumerators must not say
2. **Fieldwork procedures and ethical responsibilities:** ethics and data protection, roles and who to contact, preparation, conduct and addressing hesitation, daily workflow and quality control, enumerator safety and safeguarding, and rules for this survey
3. **Guidelines for standardized interviewing:** principles of a good interview, how to read the questionnaire (question types, special codes, skip logic, units), language and translation
4. **Survey implementation:** respondent selection, introduction and consent, and guidance for each module

Definitions appear in the module where a term first comes up, and the consent text is in section 4.2.

Sections 2 and 3 are standing best-practice text, adapted to your survey. Section 4 is where the guidance comes from your questionnaire and from you.

## How it works

1. **Inputs.** The skill asks for the three things above and for confirmation that your files contain no respondent data.
2. **Read.** It reads everything, including the form, and works out the respondent, modules, recall periods, and sensitive topics.
3. **Intake questions.** It tells you what it understood and asks short questions on fieldwork logistics, consent, data handling, quality checks, and support. Nothing is written yet.
4. **Sections 1 to 3.** It drafts the introduction, fieldwork procedures and ethics, and standardized interviewing. It then summarizes the main choices and asks any questions that came up.
5. **Module round.** It lists each module and the items it plans to flag from the form, and asks what else enumerators need to know. It does not walk through every question. You give the terms to define, the local context, and the mistakes enumerators make.
6. **Section 4, check, and delivery.** It writes section 4, checks the draft against your documents, and delivers the file with any open items.

## Install

There are two ways to install the skill. Use the first in Claude on the web or desktop. Use the second in an agent that works in your project folder, such as Claude Code or GitHub Copilot in VS Code.

### Option 1: Add the `.skill` file to Claude

Use the packaged `enum-manual.skill` file. In Claude (claude.ai or the desktop app), open Settings, go to the Skills section, and upload `enum-manual.skill`. Then start a new chat and ask Claude to write an enumerator manual, attaching your files. Menu names change, so check the current Claude documentation if you cannot find the option.

### Option 2: Copy the folder into your project

Copy the complete `enum-manual/` folder into your project's skills directory. Do not copy only `SKILL.md`, because the skill also depends on its `references/` folder.

For example:

```text
your-project/
└── .agents/
    └── skills/
        └── enum-manual/
            ├── SKILL.md
            ├── README.md
            └── references/
```

Then prompt the agent:

```text
Read .agents/skills/enum-manual/SKILL.md and use it to write an enumerator
manual for our survey. Files attached: [PATHS TO YOUR PROJECT DESCRIPTION
AND QUESTIONNAIRE].
```

The skills directory depends on the tool:

| Tool | Where the `enum-manual/` folder goes |
|---|---|
| Claude Code | Project: `.claude/skills/enum-manual/`. Personal: `~/.claude/skills/enum-manual/` |
| GitHub Copilot in VS Code | Project: `.github/skills/enum-manual/`, `.claude/skills/enum-manual/`, or `.agents/skills/enum-manual/`. Personal: `~/.copilot/skills/enum-manual/` |

Skill locations are set by each tool and may change. If a tool does not find the skill, check its current documentation.

Before starting, remove any private, confidential, or personally identifying data from the project folder. The skill asks you to confirm this before it reads your files.

## Privacy

Before you share files, make sure they hold no respondent data or personal identifiers. Follow-up forms often contain preloaded names and IDs, so check the form too. The skill asks you to confirm before it reads anything.

## Example prompt

Edit the brackets and send it with your files attached.

```text
Use the enum-manual skill to write an enumerator manual for our survey.

1. Project, intervention, and data collection round:
[What the project is, where and when it runs, who funds and implements it.
The intervention, who gets it, and how it was assigned, or "no intervention".
What this survey is for, who is interviewed, who the respondent is, and the
fieldwork language. e.g. "Follow-up household survey for an irrigation
impact evaluation in Rwanda. The respondent is the main agricultural
decision maker. Fieldwork in Kinyarwanda."]

2. Questionnaire: [attached file, or a description of the modules]

3. Context to know:
[e.g. "Some respondents have low literacy", "Finance questions are
sensitive in this area", "Enumerators had trouble with plot vs. parcel last
round"]

These files contain no respondent data or personal identifiers, and you
may use them.
```

## About `[TO CONFIRM]` notes

The skill asks questions so that the manual is written from your answers. A few gaps can still remain, for example if you do not yet have the consent text or a contact list. For those, the manual contains a bold note: `**[TO CONFIRM: what is needed]**`.

- It marks something the skill did not have and would not guess. It is a gap to fill, not an error.
- To find them, search the manual for "TO CONFIRM". The skill also lists them in the chat when it delivers.
- To resolve one, supply the information, delete the bracketed note, and write the answer in its place.
- Before fieldwork, resolve every note or decide it does not apply and remove it. Enumerators should never see one.
- The manual opens with a short draft note to your team that repeats this and lists the assumptions the skill made. Delete it when the manual is final.

## How it decides what to write

Every sentence comes from one of three sources.

1. **Standing best practice** (etiquette, consent conduct, probing, neutrality, device habits). The skill writes this itself.
2. **Your questionnaire** (question types, skip logic, units, special codes, recall periods). The skill writes this from your form.
3. **You** (project facts, rules, contacts, consent wording, definitions, context). These come only from your documents and answers.



## Folder contents

- `SKILL.md`: the rules and workflow the agent follows.
- `references/manual-structure.md`: the section list, the draft note, and the introduction template.
- `references/fieldwork-and-ethics.md`: standing text for section 2, with conditional blocks and the fieldwork questions to ask.
- `references/standardized-interviewing.md`: standing text for section 3, with the instrument conventions to ask.
- `references/module-guidance-patterns.md`: how to ask about each module and write the guidance.

## Feedback or questions

Please send comments to dimeanalytics@worldbank.org or as an issue on the repository. 