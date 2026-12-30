# Saudi HR Compliance War Room

**AI should not decide a person's future. It should make sure HR never misses the date, ratio, or rule that puts that future at risk.**

A complicated, real-world HR use case for multi-branch companies in Saudi Arabia — built as a synthetic-data showcase. No real employee data, no live government integration, no automated hiring or firing decisions.

## The complicated problem

Imagine a company with 850 employees across Riyadh, Jeddah, Dammam and Makkah:

- Iqama, passport, medical insurance and Baladiya health cards expire on different dates
- Saudization (Nitaqat) ratio is healthy in Riyadh but slipping in one Jeddah branch
- Night-shift overtime quietly crosses policy limits during Ramadan schedules
- Payroll (WPS) totals do not match attendance for 37 employees
- HR letters are needed in Arabic and English, with the same facts in both
- A manager asks: *"Can we transfer 12 expatriate staff to Jeddah next week?"*
  The honest answer needs documents, ratio, shift cover and payroll — together.

A spreadsheet answers one question at a time. HR needs all of them at once, with an audit trail.

## What this project does

| Module | What it checks |
|---|---|
| Document Expiry Radar | Iqama / passport / insurance / health-card expiry in 90 / 60 / 30 / 7-day windows |
| Saudization Ratio Guard | Saudi vs expatriate ratio per branch, with what-if transfer simulation |
| Shift & Overtime Watch | Weekly hours, rest-day and overtime-limit flags per employee |
| Payroll Reconciliation | Attendance hours vs payroll hours, mismatch list for human review |
| Bilingual HR Letter Drafts | Arabic + English draft from one fact set — human approves before sending |
| Audit Trail | Every flag, simulation and approval is logged: who, when, why |

## Design principles (SDAIA-aligned)

Saudi Data & AI Authority (SDAIA) AI Ethics Principles — fairness, privacy & security, reliability & safety, transparency & explainability, accountability — are treated as design constraints, not decoration:

1. **Human final decision** — the system flags and simulates; people decide transfers, warnings and terminations.
2. **Explainable flags** — every alert shows the rule, the data and the date behind it. No black-box scores.
3. **Minimum data** — synthetic demo data only; in production, PDPL consent, purpose limitation and role-based access apply.
4. **No social scoring, no surveillance** — attendance is used for payroll accuracy, never for ranking human worth.

## Architecture

```
app/
  models.py      Employee, Branch, Document, Shift, PayrollRecord (dataclasses)
  rules.py       Expiry windows, ratio guard, overtime & payroll checks
  simulate.py    What-if branch transfer impact on Saudization ratio
  letters.py     Bilingual (EN/AR) HR letter draft builder
  audit.py       Append-only audit log
tests/
  test_rules.py  Rule-engine tests on synthetic data
docs/
  use-case.md    Full complicated scenario walkthrough
```

Pure Python, zero dependencies — the rules are the product. Swap the dataclasses for FastAPI + PostgreSQL in production.

## Run it

```bash
python -m app.demo
python -m pytest tests/ -q
```

## Roadmap

- [ ] FastAPI service + PostgreSQL persistence
- [ ] Qiwa / Muqeem / GOSI / WPS integration design (official APIs only, with client authorisation)
- [ ] Arabic-first HR assistant over approved policy documents (custom LLM, grounded answers with citations)
- [ ] Branch manager dashboard with role-based views

## Author

Built by [Geetha K S](https://github.com/Geetz-Tech) — Founder & CEO, Kripra's Digital AI.
Custom LLM Development • AI Products • ERP & CRM • Automation — India & GCC.
