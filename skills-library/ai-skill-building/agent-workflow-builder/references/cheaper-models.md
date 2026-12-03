# Finding out how cheap a model can run the workflow

A workflow that runs many times should run on the cheapest model that still
gets it right. Which model that is cannot be guessed. It is measured on the
test set.

## What is needed first

- A skill that works with the model it was built on.
- A test set of approved cases (Part 3), ideally ten or more, including the awkward ones.

If either is missing, say so and stop. Comparing models without approved cases
only compares opinions.

## Agree on the design

Put this to the user before running anything:

1. **Which models to try.** Recommend two or three, from the cheapest the tool offers upward. The user knows what they have access to.
2. **What "good enough" means**: for example, every approved item found again, and agreement on the decided fields in at least so many of them. This is the user's call; recommend a bar and let them set it.
3. **Who runs them.** An agent usually cannot switch its own model. Either the user starts a new chat with each model and gives the test prompt, or, where the tool lets an agent start sub-agents on a named model, you do it. Say which applies.
4. **What it will cost**: one test run per model, plus the evaluation.

## Run

For each model: a new chat, the same skill, the same test prompt. Save each
run in its own folder (`output/eval/<model>/`) and run the comparison script
on each. Ask the user to note what each run used, from their tool's usage
display, and record it. Do not estimate usage yourself.

## Evaluate, with the strongest model available

Read the differences for each model against the approved cases, not just the
totals, and sort each difference into one of three kinds:

| Kind | What it looks like | What to do |
|---|---|---|
| **The skill was not explicit** | The smaller model did something reasonable that the skill does not rule out. A stronger model had filled the gap from the examples | Propose making it explicit: a rule, or one more example. This helps every model |
| **The model cannot do it** | The rule is clear and was still broken, repeatedly | Note it. More words rarely fix this. That step may need the stronger model |
| **The approved case is debatable** | Both versions are defensible | Ask the user |

## Report

One table, cheapest model first:

```text
Model        Items found   Fields agreeing   Usage (from user)   Meets the bar?
small        58 of 61      51 of 58          ...                 no
medium       61 of 61      59 of 61          ...                 yes
large        61 of 61      60 of 61          ...                 yes
```

Then: the proposed changes to the skill, with the differences each would fix,
and a recommendation: the cheapest model that meets the bar, or the cheapest
that would after the proposed changes, to be confirmed by one more run.

Change the skill only after the user approves, and rerun the test on the
model the skill was built with as well: a change made for a small model must
not break what worked before.

## A split that often works

Not every step needs the same model. Steps that follow a fixed format (running
checks, building the review sheet, counting) run well on a small model. Steps
that need judgment about content may need a stronger one. If the differences
cluster in one step, say so.
