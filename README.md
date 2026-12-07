# EV Policies

CEN4010 Final Project — bounded Case and Workflow Intelligence prototype for FAU e-bike and e-scooter concerns.

Repository link: https://github.com/nreid2016/EVPolicies_FinalProject
Running prototype link: no public deployment; run the reproducible local demonstration below.

## Deliverables

- Solution Design Report: `Final_Project_Report.pdf` and editable `Final_Project_Report.md`
- Source repository: this project directory, with implementation, tests, documentation, license, and contribution guidance
- Running prototype: `python3 app.py`, with a normal storage path, a human-approved route, and an urgent charging exception path demonstrated in the terminal

## Purpose

This prototype demonstrates one reviewable vertical slice: a student submits a sample report, bounded assistance proposes a category and missing information, and an authorized human reviewer approves or corrects the destination. The system preserves the candidate and the review decision in an audit history.

## Supported sample concerns

- Theft or loss
- Physical damage
- Water exposure
- Unsafe charging concern
- Blocked access
- Improper parking
- Unavailable storage

## Setup

The prototype uses Python 3 and the standard library; no third-party package is required to run the application or tests. From a fresh clone:

```bash
git clone https://github.com/nreid2016/EVPolicies_FinalProject.git
cd EVPolicies_FinalProject
python3 --version
```

Python 3.10 or newer is recommended because the code uses modern type annotations.

## Configuration

The current prototype runs offline and requires no API key, database, or external service. `.env.example` documents the reserved local configuration values. Copy it only if local configuration is needed:

```bash
cp .env.example .env
```

Do not commit secrets, private student information, real serial numbers, or photographs.

## Run the demonstration

```bash
python3 app.py
```

The output shows the saved report, candidate status, required human review, approved route, and audit count.

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

## Architecture boundary

The prototype uses a human-in-the-loop workflow. `CandidateAssistant` is intentionally bounded: it proposes a category, missing information, urgency indicator, and draft summary. `ReviewService` is the human-authority gate. The prototype does not contact police, identify suspects, certify a battery as safe, approve policy exceptions, or guarantee storage capacity.

## Data and privacy

All examples are sample data. Do not place real student contact information, serial numbers, photographs, or incident records in this repository. Real deployment would require authentication, authorization, retention rules, protected storage, current official sources, and stakeholder validation.

## Evidence limits

The project is based on the current requirements baseline and public sources listed in the accompanying report. The public article is initial demand evidence, not a campus-wide measurement or an interview. No live FAU system, police workflow, storage inventory, or emergency channel is connected.

## Project files

- `ev_policies.py` — report model, bounded candidate assistant, review and routing services
- `app.py` — reproducible command-line demonstration
- `tests/test_ev_policies.py` — normal, urgent, correction, and boundary tests
- `diagrams/vertical-slice.mmd` — architecture/behavior diagram source
- `Final_Project_Report.md` and `Final_Project_Report.pdf` — final report source and PDF
- `Final_Project_Outtakes.md` and `Final_Project_Outtakes.pdf` — separated outtakes material
- `LICENSE`, `CONTRIBUTING.md`, `.env.example`, `.gitignore` — repository support files
