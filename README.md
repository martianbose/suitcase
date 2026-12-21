# SuitCase

## Overview

**SuitCase** is an open-source research and simulation workbench built for **litigation preparation**, oral advocacy, and structured judicial research—and for **helping the judge pass a final verdict** by facilitating disciplined, evidence-backed decision-making. Instead of relying on unconstrained LLM recall, it separates **case data**, **deterministic verification**, **draft element scoring**, and **human review**.

### Why It Exists
Litigation workflows and judicial deliberations fail in predictable ways: a brief or bench memo can cite an overruled precedent, quote a pinpoint outside the record, or lean on an exhibit that lacks admissibility foundations. SuitCase surfaces those defects early—before a draft enters a hearing binder, conference memo, or chambers review queue—so the presiding judge can weigh contested elements with clear visibility and reach a final verdict on a sound record.

### Who It Is For
- **Litigation teams and trial counsel:** Stress-test pleadings, theory-of-the-case chains, exhibit admissibility, and oral-argument Q&A ahead of hearings or motions.
- **Law students and advocates:** Rehearse prosecution and defense exchanges, anticipate bench interruptions, and verify authorities before submission.
- **Judges, judicial clerks, and legal researchers:** Inspect element-level proof coverage, pinpoint unresolved evidentiary gaps, and facilitate final verdict decision-making without ceding judicial authority.
- **AI & legal-tech builders:** Benchmark citation and evidence guardrails against fixed fixtures (`fixtures/corpus.json`, `fixtures/case_mercer.json`) and adversarial regression cases (`evals/broken_cases.json`).

### How It Works
1. **Validated Case Bundles (`models.py`):** Uses Pydantic schemas (`CaseBundle`, `AuthorityRecord`, `ExhibitRecord`, `ArgumentItem`, `TurnItem`) so jurisdiction, `as_of_date`, burden of proof, exhibits, arguments, and courtroom turns are checked on load.
2. **Deterministic Verification (`verifier.py`):** Evaluates every argument against the reference corpus and case exhibit map, returning explicit finding codes: `UNKNOWN_AUTHORITY`, `OVERRULED_PRECEDENT`, `SUPERSEDED_RULE`, `INVALID_PIN_CITE`, `UNKNOWN_EXHIBIT`, and `INADMISSIBLE_EXHIBIT`.
3. **Draft Element Matrix & Verdict Support (`verdict.py`):** Checks each required element for prosecution support that clears verification, labeling elements as `PROVISIONALLY_SUPPORTED` or `UNPROVEN_OR_CONTESTED` and outputting a `DRAFT_FOR_JUDGE_REVIEW` summary to structure chambers deliberation before the judge passes a final verdict.
4. **Interactive Review Dashboard (`app.py`):** Renders arguments with verification badges side by side with courtroom dialogue, tactical notes, and the draft element matrix in Streamlit.

> **Disclaimer:** SuitCase is a simulation and research prototype—not legal advice, a comprehensive citator, or an enforceable court order. All generated memos, scripts, commentaries, and matrices are drafts requiring independent verification and human judicial judgment; the final verdict rests solely with the judge.

![SuitCase Demo](docs/demo.gif)

## Quickstart

```bash
pip install -e ".[dev]"
pytest -q
streamlit run src/suitcase/app.py
```

## License

MIT License — see [LICENSE](LICENSE).
