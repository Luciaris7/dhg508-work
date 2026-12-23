# DHG508 · Weekly requirements and evidence

[Repository index](README.md) · [Enter the Californian watch](https://rawcdn.githack.com/Luciaris7/dhg508-work/e7a9c21787cb7c127a9a885c6a30e7b1e1221740/week8/play.html) · [Play Observation Log](https://observation-log-9t9.pages.dev) · [Read the paper](week11/paper/design-paper.pdf)

Each week number opens the instructor’s brief. The links in the last two columns point to the work and the checks a reader can repeat. Review date 23 December 2026.

## From a photograph to a database

| Week | Required work | Evidence and checks |
| --- | --- | --- |
| [01](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-01/instructions.md) | Set up Git and an editor, fork and clone, answer five questions and keep a questions file. | [Five short answers](assignments/week-01/self-introduction.md) · [Questions](questions.md) · [File history](https://github.com/Luciaris7/dhg508-work/commits/main/assignments/week-01/self-introduction.md). The [course fork](https://github.com/Luciaris7/dhg508-workspace) is separate. The reconstructed files are in this submission repository. |
| [02](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-02/instructions.md) | Answer a pre-1950 question with two evaluated sources and check OCR against an image. | [Answer](assignments/week-02/answer.md) · [Photograph](projects/titanic-press/sources/raw/poster.jpg) · [Inquiry](week3&4/sources/raw/british-inquiry-1912-loss-of-steamship-titanic.txt#L153-L165) · [API result](projects/titanic-press/sources/processed/deepseek-ocr.json). All five lines match the checked text. The later count cannot establish what the placard said. |
| [03](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-03/instructions.md) | Build a sourced SQLite archive and demonstrate a named agent returning traceable answers. | [Database](week3&4/history.db) · [Mersey Clerk](week3&4/skills/mersey-clerk/SKILL.md) · [Five-minute demo](week3&4/DEMO-MANUAL.md). Follow a returned event ID to the exact passage. The current database includes Week 4 revisions. |
| [04](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-04/instructions.md) | At least 3 tables, 2 foreign keys, 200 rows, 20 spot checks, a progressive skill, 10 scored questions and 3 improvements. | [7 tables, 11 foreign keys, 223 rows](week3&4/research/database-design.md) · [Growth procedure](week3&4/research/how-to-grow-the-database.md) · [20 checks](week3&4/research/verification.md) · [12 scored questions](week3&4/research/test-questions.md) · [Rubric](week3&4/research/rubric.md) · [4 changes](week3&4/improvement-log.md). Quotation, foreign-key and integrity checks passed. |
| [05](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-05/instructions.md) | Separate answering, maintenance and principles. Connect a web app to SQLite and a real DeepSeek request. | [Skill index](week5/skills/mersey-clerk/SKILL.md) · [Server](week5/app/server.py) · [Model](week5/app/model.py) · [Demo](week5/DEMO.md) · [6 October live verification](week5/research/verification.md). The 67 offline checks passed again. They make no paid API request. |

The exact Week 1 OpenCode and VS Code session cannot be recovered from a commit. The December Week 2 reconstruction used an initial ChatGPT reading followed by a separate DeepSeek API call. This differs from the API-first order in the brief.

## From a citation to a historical simulation

| Week | Required work | Evidence and checks |
| --- | --- | --- |
| [06](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-06/instructions.md) | Complete the agreed individual task, explain project decisions, demonstrate progress and choose two methods. | [Plan, method choices and event 97](week6) · [Five tests](week6/test_followup.py) · [Open questions](week6/questions.md). The follow-up tool addresses ambiguity recorded in [Week 5](week5/questions.md). The exact agreement with Bo remains unverified. |
| [07](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-07/instructions.md) | Compare prompt-only and source-guided images, build a 3D object, show its use and record the tools and difficulty. | [Paired images, prompt and cost note](week7) · [Camera and light settings](week7/render_watch.py) · [Blender scene](week8/scene/renders/bridge.blend) · [View from the ship](week8/shots/01-opening.jpg). The lights were enlarged for legibility. The image tool supplied no separate receipt. |
| [08](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-08/instructions.md) | Make a historical situation playable, explain why action matters, classify the evidence, document tools and costs. | [Play](https://rawcdn.githack.com/Luciaris7/dhg508-work/e7a9c21787cb7c127a9a885c6a30e7b1e1221740/week8/play.html) · [Why a simulation](week8/research/why-not-a-film.md) · [Sources](week8/research/sources.md) · [Classification](week8/research/parts-table.md) · [Tools](week8/research/tools-and-ai.md) · [Difficulty](week8/research/difficulties.md) · [Calls](week8/research/calls.jsonl) · [Cost](week8/research/cost.md). All 38 fact checks and 21 Python simulation checks passed. |

Week 7 reuses the surviving Week 8 model in a December study. The public [browser edition](week8/play.html) uses four recorded replies. To compare two watches, keep one entry with a number and another with an impression. Check the simulated fair copy against the original notes at 02:20. The [Python edition](week8) retains the option to call a live model.

## From design to release

| Week | Required work | Evidence and checks |
| --- | --- | --- |
| [09](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-09/instructions.md) | Present the design, cultural argument, three scholarly works, contribution and technical stack in ten minutes using Reslides. | [13 slides](week9/research/outputs/decks_export.pdf) · [Presenter notes](week9/research/outputs/slides.md) · [9:40 outline](week9/research/outputs/presentation_outline.md) · [Journal](week9/research/journal/research_journal.md) · [Bibliography](week9/research/references/bibliography.md). All 14 referenced images are present. Two manuscripts and one abstract support the discussion. The journal records OpenAlex queries and the later web check. |
| [10](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-10/instructions.md) | Show the planning exchange and schematic, Cloudflare release, test layers, automatic browser checks and two friends’ feedback. | [Plan §§6–9](week10/docs/plan.md) · [Schematic](week10/docs/architecture-explainer.html) · [Commands](week10/AGENTS.md) · [Playwright MCP](week10/opencode.json) · [Feedback, changes and tests](week10/docs/user-feedback.md). Two reports survive. A was a friend and B the commissioning player. Two independent friend sessions on separate devices are unconfirmed. |
| [11](https://github.com/boan-anbo/dhg508-workspace/blob/main/508-coursework/week-11/instructions.md) | Freeze the scope, run the public game, compile a six-section Chicago paper on Overleaf, generate the evidence table and reflect on errors. | [Plan](week11/docs/plan.md) · [About panel](week11/code/tools/patch_shell.js) · [Schematic](week11/docs/schematic.png) · [Evidence CSV](week11/paper/evidence.csv) · [Generator](week11/paper/make_evidence_table.py) · [Source and post-mortem](week11/paper/main.tex) · [Six-page PDF](week11/paper/design-paper.pdf). All 10 rows agree with the generated table. Eight footnotes refer to entries in the bibliography. |

The [November build](https://5a5535a1.observation-log-9t9.pages.dev) is the version discussed in the paper. The [December build](https://observation-log-9t9.pages.dev) adds recovery and notebook improvements. Its [test record](week11/code/CHANGELOG-1.8.md) reports 52 static checks, 33 unit tests under each runner and four browser checks. The two runners exercise the same unit cases. The 390 × 844 test emulates a narrow viewport. The engine log records resource warnings at shutdown.

## Repeat the checks

Use Python 3 and Node 18 or newer from the repository root. These commands read the coursework without calling a model. For the full game build and browser run, follow the [game instructions](week11/README.md).

```sh
node check_coursework.cjs
python "week3&4/code/validate_db.py"
python week5/code/check_app.py
python week6/test_followup.py
python week8/data/verify_kb.py
python week8/code/check_sim.py
node week8/code/check_replay.cjs
```

[Open questions by week](questions.md) · [Commit history](https://github.com/Luciaris7/dhg508-work/commits/main/)
