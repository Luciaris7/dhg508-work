# Week 10 · From player reports to regression tests

[Cloudflare Pages release](https://observation-log-9t9.pages.dev) · [Presentation notes](提交说明.md) · [Original brief and results](ORIGINAL.md)

[Plan](docs/plan.md) · [Engineering plan](docs/plan-engineering.md) · [Interactive schematic](docs/architecture-explainer.html) · [Architecture](docs/architecture.md) · [Feedback](docs/user-feedback.md) · [Tests](tests) · [Questions](questions.md)

This recovered hand-in contains documentation and the test snapshot. It assumes a game checkout. Run commands in [the complete game](../week11/code) or in the [pinned November checkout](https://github.com/Luciaris7/dhg508-workspace/tree/70e570b9527ac9f3002baf954987a9e75ff4ecd5/projects/observatory_log/code). The development notes and source extracts referenced under docs/sources are [archived here](https://github.com/Luciaris7/dhg508-workspace/tree/70e570b9527ac9f3002baf954987a9e75ff4ecd5/projects/observatory_log/code/docs/sources).

For the narrow-screen issue, compare the canvas size against the viewport at 390 × 844. The camera must keep showing the full 640 × 360 image. The [browser check](tests/e2e/smoke.spec.js) exercises that case. [Feedback with direct links to the assertions](docs/user-feedback.md) distinguishes a friend from a commissioning player. Their two reports cannot establish two independent friend tests on separate devices.

## Repeat the classroom demonstration

Start in [week11/code](../week11/code) with Node, Godot and its web export template installed. Run `npm ci` once, then `npm run build:web` for the build checks. The [original command sheet](docs/agent-guide-week10.md) records the earlier test counts. The [current commands](../week11/code/AGENTS.md) and [Playwright configuration for OpenCode](opencode.json) are separate.

| Step | PowerShell command | What to inspect |
| --- | --- | --- |
| Serve the export | `npm run serve` | Open http://127.0.0.1:8788 |
| Check the build and rules | `npm test` | The About panel must include all three evidence labels. A missing copy ID fails the bilingual checks. |
| Exercise the game | `npm run test:game` | Watch the reporting and movement assertions in the [feedback record](docs/user-feedback.md). |
| Check production | `$env:GAME_URL="https://observation-log-9t9.pages.dev"; npm run test:e2e` | [Browser suite](../week11/code/tests/e2e/smoke.spec.js) checks errors, WebAssembly, input and canvas size. |

For the planning discussion, open sections 6–9 of [the plan](docs/plan.md). For a deployment failure, see [the audio diagnosis](docs/audio-diagnosis.md). An analyser showed a signal in the page while the system output was silent. The [audio tests](../week11/code/tests/unit/audio.test.mjs) check the bus layout. A listening test remains valuable.
