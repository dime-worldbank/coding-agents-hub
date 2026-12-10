# TOR standards and review checks

Describe this as "Development Impact standard practice". Do not name the underlying documents in chat. Items marked **(unverified)** came from the skill owner and have not been checked against a document: say so when you rely on them.

## 1. Reference structure of a complete TOR

Background (who commissions, the study, the data collection, where, when, respondents, interview lengths, mode). Scope of work (what the research team provides, what the firm provides). Duties by activity. Field procedure plan contents. Training requirements. Deliverables and timeline. Data deliverables and documentation. Data quality. Qualifications. Confidentiality, ownership, re-use. Ethical provisions with an annex. Budget, contract, payment, remedies. Selection criteria with weights adding to 100. Downstream work.

## 2. Standard text to keep

The Development Impact paragraph (Section 1), the training components (theory, classroom practice, field practice, evaluation), Section 7, Section 8, the integrity clause in Section 9, and Annex C.1. Change only with a reason, and flag the change.

## 3. Who hires the firm

**World Bank:** the template applies as written.

**Government, ministry or statistics office:** do not reuse the Bank ownership and Section 9 wording without asking. Ask what the recipient's contract says on data ownership, confidentiality, ethics and security. The TOR must give the research team written access to the data, the instrument, quality-check outputs and field reports. Ask which procurement rules apply and whether the timeline allows for them.

## 4. Review checks

Check completeness and internal consistency. This is not a procurement compliance check.

**Run `scripts/check_tor.py` first.** It covers: placeholders and drafting notes left, required sections, activity numbering across duties, deliverables and payment, payment shares and selection weights adding to 100, dates against the contract period, percentages to reconcile, term consistency (Firm vs Company), and required clauses. Results are candidates. Confirm each in context.

**Judgment checks:**

| What to check | Severity |
|---|---|
| Confidentiality, ownership, re-use, data security standards and encryption expectations are stated | Critical |
| Ethical provisions: consent required, review board compliance, ethical principles annex | Critical |
| Every activity, including any later phase, has deliverables, dates and a payment milestone | Major |
| Scope states what the research team provides (sample list with contact and location details, questionnaires, programmed instrument, secure server, tracking lists for panels, its own quality checks) and what the firm provides (tablets, chargers, data plans, set-up) | Major |
| Field procedure plan contents: adherence to the sample, revisits and substitution, tracking and attrition for panels, logistics, progress tracking, backup and submission, supervision and spot checks | Major |
| Training: theory, classroom practice, field practice outside the sample, evaluation against practice scenarios, more trainees than needed, a reserve, selection based on evaluation | Major |
| Quality provisions: spot-check and back-check coverage, daily upload, regular reporting, corrections, the team's own checks. Consistent with the data quality plan if one exists | Major |
| Data deliverables and documentation: raw data regularly during fieldwork, questionnaires in all languages with pilot changes, interviewer manual, procedures, ID and linkage guidance, codes for items not pre-coded, problems and fixes, file and variable descriptions | Major |
| Payment tied to approved deliverables, with remedies for integrity failures and stated thresholds | Major |
| Devices meet SurveyCTO's current requirements, with chargers, data plans, set-up and a replacement plan. Check SurveyCTO's current support pages by web search when available: older figures may be out of date | Major |
| TOR matches the sampling protocol, timeline, pilot plan and data quality plan. Ask for them if not provided | Major |
| Selection criteria match the qualifications section | Major |
| Quality coverage figures do not conflict inside the TOR | Minor |

**World Bank hire, also check:**
- Privacy office approval is in place for the data collection. Ask for the status. Critical **(unverified)**. Confirm the process.
- Bank provisions are present: data and intellectual property owned by the Bank, confidentiality, data security standards, no third-party use without written approval, ethical provisions annex, right to repeat work or withhold payment on integrity failures, the Bank's own verification checks. Major.
- Changes to scope, mode, timeline or budget after signing follow a contract modification, which for Bank funding needs Corporate Procurement approval. Minor: note it.

**Government or statistics office hire, also check:**
- Written research-team access to data, instrument, quality-check outputs and field reports. Major.
- Equivalent confidentiality, ownership, ethics and security provisions in the recipient's contract. Major.
- The recipient's procurement rules and approvals are identified and the timeline allows for them. Major. Confirm with the recipient.

**Single-source selection (unverified):** single source below USD 50,000 is allowed. Above USD 50,000 it needs a written justification giving task- and firm-specific reasons and the alternatives considered. Major. Word it as guidance and ask the team to confirm it with procurement.

## 5. Judgment calls to label

Label as the skill's judgment, not a rule: the reference percentages and payment split in the template, the reference selection weights, and the dollar figures in the Development Impact paragraph (confirm they are current).
