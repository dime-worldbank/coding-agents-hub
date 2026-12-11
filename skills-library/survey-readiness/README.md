# Survey skills

Reusable AI-agent skills for preparing a primary survey. Each skill stands alone. Install only what you need.

### Start here

| Skill | Does | Status |
|---|---|---|
| `surveys-agent` | Overarching starting point. Asks what you need now, asks a few short intake questions, and hands you to the right skill below with your answers. Does no skill's work itself. No files, no scripts | Draft |

### Plan and design

| Skill | Does | Status |
|---|---|---|
| `survey-prep-timeline` | Lists every prep step and checks none is missing. Builds a timeline backward from the data collection start, or forward from what is done | Draft |
| `tor-development-impact` | Creates a survey firm TOR from the standard template, edited in chat, or reviews a TOR | Draft |
| `xlsform-paper-sync` | Reviews a form's name, label, relevant and constraint columns. Compares paper and programmed versions: flow, wording, choice lists, skip logic, constraints. Creates a form from paper (with the SurveyCTO skill) or paper from a form. Works from Markdown, no custom Python | Draft |
| [SurveyCTO survey tester toolkit](https://github.com/surveycto/survey-tester-toolkit) | Tools for testing a SurveyCTO survey form before fieldwork | External |

### Train and monitor

| Skill | Does | Status |
|---|---|---|
| `enum-training-plan` | Builds a training agenda, quiz and test plan, field practice plan, and selection steps | Draft |
| `enum-manual` | Writes an enumerator manual from your form and your answers. Works from Markdown, no custom Python | Draft |
| [HFC agent skill](https://github.com/AigleBlanc/hfc-agent-skill) | Builds a data quality plan and high-frequency checks | External |

## How they fit together

Start with `surveys-agent` if you are not sure where to begin. It asks what you need now (plan or timeline, TOR, form, enumerator manual, training plan), asks only the details that skill needs, and routes you to it with your answers, so you are not asked the same thing twice. When the skill finishes, it asks what you need next. Answers live in the chat and are not saved between sessions. `survey-prep-timeline` can cover every step of the preparation.

Ethics, sampling, the pilot plan, and questionnaire design have no skill yet. `surveys-agent` says so and stops. The survey tester toolkit and the HFC agent skill are maintained elsewhere and installed separately.

## Feedback or questions

Please send comments to dimeanalytics@worldbank.org or as an issue on the repository.
