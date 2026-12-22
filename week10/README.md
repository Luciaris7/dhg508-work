# Week 10 · From player reports to regression tests

[Cloudflare Pages release](https://observation-log-9t9.pages.dev) · [Presentation notes](提交说明.md) · [Original brief and results](ORIGINAL.md)

[Plan](docs/plan.md) · [Engineering plan](docs/plan-engineering.md) · [Interactive schematic](docs/architecture-explainer.html) · [Architecture](docs/architecture.md) · [Feedback](docs/user-feedback.md) · [Tests](tests) · [Questions](questions.md)

This recovered hand-in contains documentation and the test snapshot. It assumes a game checkout. Run commands in [the complete game](../week11/code) or in the [pinned November checkout](https://github.com/Luciaris7/dhg508-workspace/tree/70e570b9527ac9f3002baf954987a9e75ff4ecd5/projects/observatory_log/code). The development notes and source extracts referenced under docs/sources are [archived here](https://github.com/Luciaris7/dhg508-workspace/tree/70e570b9527ac9f3002baf954987a9e75ff4ecd5/projects/observatory_log/code/docs/sources).

For the narrow-screen issue, compare the canvas size against the viewport at 390 × 844. The camera must keep showing the full 640 × 360 image. The [browser check](tests/e2e/smoke.spec.js) exercises that case. The [final feedback register](../week11/docs/user-feedback.md) supersedes the earlier pending status.
