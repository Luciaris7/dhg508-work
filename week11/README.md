# Week 11 · Observation Log

[Play the November version](https://observation-log-9t9.pages.dev) · [Design paper](paper/design-paper.pdf) · [November hand-in](NOVEMBER.md) · [Frozen source at 70e570b](https://github.com/Luciaris7/dhg508-workspace/tree/70e570b9527ac9f3002baf954987a9e75ff4ecd5/projects/observatory_log)

What happens to testimony when an observer has to reduce an entire night to a yes or a no? The game lets the player keep an independent record and compare it with the institution’s version. The station and its supernatural events are fictional.

| Item | Location |
| --- | --- |
| Scope and architecture | [Plan](docs/plan.md) · [Schematic](docs/schematic.png) |
| Playtesting | [External feedback](docs/user-feedback.md) · [Full log](code/docs/user-feedback.md) |
| Research | [Journal](../week9/research/journal/research_journal.md) · [Evidence CSV](paper/evidence.csv) · [Generated table](paper/evidence-table.tex) |
| Paper | [XeLaTeX source](paper/main.tex) · [Bibliography](paper/references.bib) · [Build notes](paper/README.md) |
| Playable revision | [Godot source](code) · [Tests](code/tests) · [Changes and verification](code/CHANGELOG-1.8.md) |

The paper and feedback describe the November build. The source in this directory includes a subsequent December revision for save recovery, the pause menu and investigation notes. It keeps the original narrative and release URL separate. The [revised paper](paper/design-paper.pdf) has six pages including references. The [November PDF](https://github.com/Luciaris7/dhg508-work/blob/22b041fa6ed2349161af5eb00e61db5860cf91fe/week11/paper/design-paper.pdf) preserves the original seven pages.

## Run and verify

With Godot 4.7.2 installed, launch `code/play.bat` on Windows or open `code/project.godot` in Godot. For the web tests on Windows install the matching web export template, Node and Edge, then run the following from this directory.

```sh
python paper/make_evidence_table.py
cd code
npm ci
npm run check:static
npm run test:game
npm run build:web
npm run test:unit
npm run test:e2e
```

The four browser checks passed on a local v1.8 export using Chrome for Testing 140. Set `PW_BROWSER_PATH` to the browser executable to repeat that run, or leave it unset for the default Edge channel. The 390 × 844 check emulates a phone viewport on a desktop browser.

For a local browser session use `npm run serve` after building and open http://127.0.0.1:8788. Controls are A/D to move, E to interact, Esc for the menu. The game uses sound and flashing imagery. Reduced effects are available in settings.
