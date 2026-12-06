# TSIS #01 personal website

Software Engineering, KBTU — Teacher-Supervised Individual Study #01: a personal website in Kazakh, Russian and English, built through a documented vibe-coding workflow.

## Student

- Name: Murat Ahmullaev
- Student ID: 24B030989
- University: Kazakh-British Technical University (KBTU), 3rd year
- Programme: 6B06102 Computer Systems and Software

## Links

- Website: https://murat-ahmullaev.ifree.page
- Repository: https://github.com/elmurio/tsis01-24B030989
- Vibe-coding platform: Claude (claude.ai)
- Release tag: `v1.0`

## Scope

A static, multilingual (kk / ru / en) personal website with these content blocks: introduction, education (KBTU, programme, previous school), completed subjects, hobbies / achievements / activities, projects, future plans, contact and a privacy statement. The visitor can switch the language on every main page; the choice is remembered in the browser. The site is responsive (desktop and 375 px mobile) and accessible.

Out of scope: login/authentication, contact forms, server-side code, analytics, photos, and any private data (phone, address, grades, documents).

Full requirements: [`docs/01_requirements.md`](docs/01_requirements.md) and [`docs/requirements.csv`](docs/requirements.csv). Content and privacy rules: [`docs/02_content_privacy.md`](docs/02_content_privacy.md).

## How to run

The site is static (HTML, CSS, JavaScript); no build step and no dependencies.

```bash
# run locally
python3 -m http.server 8000 --directory src
# then open http://localhost:8000
```

Deploy: upload the contents of `src/` into `htdocs/` on InfinityFree (File Manager or FTP), then open https://murat-ahmullaev.ifree.page and test all three languages on desktop and mobile.

Release:

```bash
git tag v1.0
git push origin v1.0
git rev-parse v1.0   # full 40-character SHA for the MS Form
```

## Repository map

```
README.md            this file
AGENTS.md            instructions for AI coding agents
LICENSES.md          sources and licenses of reused items
submission.json      submission metadata
src/                 website files, as uploaded to htdocs
docs/
  01_requirements.md   T1: audience, goals, scope, risks, backlog, FR/NFR/US/AC
  02_content_privacy.md T2: content inventory, classification, risks, contact
  03_design.md         T3: architecture, decisions
  04_testing.md        T6: automated, manual, security
  05_ai_review.md      T7: agentic review
  06_deployment.md     T8: launch evidence
  07_reflection.md     reflection (400-600 words)
  08_checkpoints.md    supervision checkpoints
  requirements.csv     requirement IDs
  tests.csv            tests mapped to acceptance criteria
  diagrams/            Mermaid / PlantUML sources, sitemap, wireframes
  evidence/            screenshots, initial prompt, first output
ai/                  exchange-01.md … exchange-06.md (AI exchanges)
submission/          01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
