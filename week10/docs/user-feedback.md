# 用户反馈 → 永久回归测试

> 这份文件是「真实反馈 → 修复 → 测试」的记录。**没有真实发生过的试玩，不会写在这里。**
> 此页保留早期内部检查，并在第 3 节补入随后找回的两份反馈。原始[待填版本](https://github.com/Luciaris7/dhg508-work/blob/32c0cceb15540d4e67bb0e666f51263e072c86a5/week10/docs/user-feedback.md)可供对照。下文测试链接指向第十一周的完整工程。

## 1. 内部 QA 怎么做的

| 手段 | 覆盖 | 产物 |
| --- | --- | --- |
| Playwright 无头浏览器（Edge/Chromium） | 启动、控制台、网络、输入、手机视口 | `tests/e2e/smoke.spec.js`、`test-results/*.png` |
| Godot 无头跑真游戏 | 星历、结局、菜单、行走、三条完整通关 | `tests/*.tscn`、`tests/_logs/*.log` |
| 静态/单元检查 | 引用、正典常量、双语文案、产物契约 | `tools/check_static.js`、`tests/unit/*.test.js` |
| 人工看截图 | 像素缩放、字体、调色板是否在浏览器里走样 | `test-results/boot.png`、`after-input.png`、`mobile.png` |

## 2. 发现并已修复的问题

### I1 · 神庙门口的红字是空白的

- **怎么发现的**：单元测试「every copy id used in a script exists in the English table」第一次跑就红。
- **证据**：`scripts/minigame/minigame.gd:375` 调 `Txt.red("reject")`，但 `txt.gd` / `txt_zh.gd` 的 `RED` 表里都没有 `reject` 键；`red()` 对未知 id 返回空串（`txt.gd:428`），所以玩家拿到 5000 分、走进神殿、推门，期待的是「觐见之时未至」，实际什么都不显示。
- **修复**：两语言各补一条（`txt.gd` / `txt_zh.gd` 的 `RED`）：
  - en `"reject": "THE AUDIENCE IS NOT YET GRANTED."`
  - zh `"reject": "觐见之时未至。"`
  - 英文措辞沿用设计文档的「觐见之时未至」，若用户想改口吻随时可换；中文按 `docs/plan.md` 的冷感基调。
- **回归测试**：`tests/unit/copy.test.js` 的两条——「zh covers every key of RED」与「every copy id used in a script exists in the English table」。前者保证两边同步，后者保证脚本里不会再出现未定义 id。

### I2 · 线上 wasm 被解压两次，游戏黑屏

- **怎么发现的**：Playwright 对 `wrangler pages dev`（生产同款管线）跑冒烟测试，4 条全红。
- **证据**：`CompileError: WebAssembly.instantiateStreaming(): expected magic word 00 61 73 6d, found 1f 8b 08 @+0` —— 浏览器拿到的是 gzip 头（`1f 8b`），说明响应被再压了一层。
- **根因**：第一版 `_worker.js` 把 `.wasm.gz` 的字节原样回传并加 `Content-Encoding: gzip`；本地 wrangler 运行时会再压缩一次，于是浏览器解一层后仍是 gzip。
- **修复**：worker 改用 `DecompressionStream('gzip')` 显式解压，返回 `application/wasm` 的原始字节，不依赖任何 `Content-Encoding` 语义。
- **回归测试**：`tests/e2e/smoke.spec.js`「the wasm is served as a real WebAssembly module」断言 `\0asm` 魔数与 `application/wasm`；`tests/unit/build.test.js` 断言 `_worker.js` 里确实是 `DecompressionStream('gzip')`。

### I3 · 37.7 MB 的 wasm 根本传不上 Cloudflare Pages

- **怎么发现的**：构建后量尺寸 + 查 Pages 文档（单文件上限 25 MiB）。
- **证据**：`index.wasm` 37.68 MB；gzip 后 9.68 MB，brotli 6.77 MB。
- **修复**：`dist/` 只放 `index.wasm.gz`（9.7 MB），由 `_worker.js` 还原；构建脚本把 25 MiB 写成硬性检查，超了直接失败。
- **回归测试**：`tests/unit/build.test.js`「dist is smaller than the Pages per-asset limit and ships no raw wasm」；E2E 从 HTTP 层再验证一次。

### I4 · `dist/` 里混进了 Godot 的 `.import` 边车文件

- **怎么发现的**：构建完成后列目录，发现 `index.icon.png.import`、`index.png.import` 等被一起复制。
- **影响**：不影响运行，但会把没用的文件传上去，也让人误以为 dist 里有源工程残留。
- **修复**：`tools/build_web.ps1` 复制时排除 `*.import`。
- **回归测试**：`tests/unit/build.test.js` 断言 `dist/` 内不存在 `.import`。

### I5 · 手机上画面右边被裁掉

- **怎么发现的**：Playwright 的 390×844 手机视口用例截图，警告页文字「distortion and / reduced」右侧被切断。
- **证据**：canvas 的 bitmap 尺寸等于视口（390×844），但游戏是以 640×360 逻辑宽度绘制的，`window/stretch/scale_mode="integer"` 在 390 宽度下 `floor(390/640)=0`、被夹到 1，于是 640 宽的画面塞进 390 宽的画布，左右各裁掉一截。
- **修复**：Web 预设的 `html/canvas_resize_policy` 从 `2`（Adaptive）改为 `1`（Project），画布固定按工程尺寸渲染完整 16:9 画面；`tools/patch_shell.js` 在导出的 `index.html` 里注入一段 CSS，把画布等比缩放到视口（`object-fit: contain` + `image-rendering: pixelated`）。
- **回归测试**：`tests/e2e/smoke.spec.js`「renders on a phone-sized screen without clipping or crashing」断言页不横向溢出、canvas 不超宽、bitmap 宽度 ≥ 640 且保持 16:9；`tests/unit/build.test.js` 断言 `dist/index.html` 里有 `viewport-fit` 那套 CSS。
- **仍未解决**：手机上能看不能玩——游戏是键盘操作（A/D/E/Esc），没有做触屏虚拟按键。课堂演示请用笔记本。

### I6 · 网页版没有声音（已修复）

- **怎么发现的**：用户和一位朋友实测都报「网页版没声音」。
- **根因**：`Sfx._ready()` 在运行时才 `AudioServer.add_bus()` 建出 `Music / SFX / Amb`；Web 导出的音频驱动在初始化时只按布局建了 `Master`，之后新建的总线在浏览器里没有接到输出。游戏所有声音都走这三条总线，于是全程静音；桌面版因为原生音频服务器会自动接好，所以一切正常。
- **怎么定位的**：页面内 AnalyserNode 测到 RMS 0.128（图里有声音），**同时**从 Windows 音频会话读到 `msedge` 峰值 0.0000；在同一 AudioContext 里塞一个 660 Hz 测试音，系统峰值立刻 0.30 —— 把范围压到「总线没接输出」。
- **修复**：新增 `default_bus_layout.tres`（Master / Music / SFX / Amb，子总线 send 到 Master）并在 `project.godot` 注册；`Sfx` 的兜底创建保留。
- **验证**：修复后 Windows 混音器峰值 **0.306（本地）/ 0.334（线上）**；线上 E2E 4/4；Godot 门禁 42 文件 0 失败。
- **回归测试**：`tests/unit/audio.test.js`（5 条）守住布局文件、总线名、send 关系与脚本引用。
- **详细记录**：[`audio-diagnosis.md`](audio-diagnosis.md)。

## 3. 两份外部反馈与回归测试

[最终反馈记录](../../week11/docs/user-feedback.md)区分一位朋友和一位委托试玩者。报告均早于本次整理。现有记录不足以确认两位都是组外朋友，也不能确认两人各自在哪台设备上打开了公网链接。未把自动测试当作第三份反馈。

| 原始材料 | 遇到的问题 | 修改 | 可以复测的内容 |
| --- | --- | --- | --- |
| A，11 月 17 日，[建议第 1 行](sources/修改建议和方案·文本摘录.txt#L1) | 进入瞭望台画面后不知道如何退出 | 补退出提示，允许点击关闭 | [退出并重新进入](../../week11/code/tests/playthrough.gd#L341-L356)。测试覆盖交互，提示是否够显眼仍需观察玩家。 |
| A，[睡眠建议](sources/修改建议和方案·文本摘录.txt#L10) | 跳过当日工作后应该有后果 | 睡前确认，多次跳过会触发额外结局 | [睡眠与额外结局](../../week11/code/tests/ufo_test.gd) |
| B，11 月 16 日，[报告第 22 行](sources/游玩报告与改进·24条.txt#L22) | 第七日引导不清 | 排查时发现低帧率下自动行走会越过目标，改为逐步靠近目标点 | [六种时间步长、四段路线](../../week11/code/tests/motion_test.gd)。能确认到达，不能说明提示一定清楚。 |
| B，[报告第 23 行](sources/游玩报告与改进·24条.txt#L23) | 是与否的强制方向反了 | 第六日起拒绝 Yes，接受 No | [实际提交两种回答的断言](../../week11/code/tests/playthrough.gd#L416-L428) |

### 后续独立试玩可用的问题

1. 你能不看说明进到标题画面吗？第一次加载等了多久？
2. 第一天你知道该干什么吗？哪一步是靠猜的？
3. 电脑桌面上的三个程序，你先点了哪个？为什么？
4. 有没有哪句话看不懂，或中英文混着出现？
5. 手机上字看得清吗？按键有没有反应？
6. 哪一刻你觉得最恐怖？哪一刻你觉得无聊？

## 4. 把一条反馈变成永久测试

1. **先复现**：用朋友的原话在本地重放（同分辨率、同浏览器、同语言）。
2. **归类**：是逻辑（状态机/判定）、文案（缺键/语气）、还是部署（缓存/加载）？
3. **落层**：
   - 逻辑 → `tests/*.tscn`（Godot 无头，能直接断言游戏状态）或 `tests/unit/*.test.js`（常量/交叉引用）；
   - 文案 → `tests/unit/copy.test.js`（键覆盖、双语同步）；
   - 部署/加载 → `tests/e2e/smoke.spec.js`（真浏览器）；
   - 只对构建产物成立 → `tests/unit/build.test.js`。
4. **先让测试红**：确认它能抓住这个 bug（把修复临时撤掉跑一次）。
5. **再修**，跑绿，提交时把「反馈原话 + 测试名」写进 commit message。

## 5. 还没解决 / 需要用户确认

- 还缺两位组外朋友分别使用个人设备打开公网链接的完整记录。
- I1 的英文文案是我按设计文档补的，需要用户确认语气。
- 第 5 天机房人影、第 7 天行进这两段在低帧率设备上的手感，只有真人玩才能判断，自动化只能保证「不卡死」。
