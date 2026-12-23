# 研究日志 · 观测站日志

[设计文档](../design/design_doc.md) · [书目](../references/bibliography.md)

条目按时间倒序。凡想法来自 AI agent 而非我本人，文中明说；凡只读到摘要或元数据的，
也明说。

---

## 2026-12-23 · 资料复核（Codex 补记）

十一月记录列出了 OpenAlex 检索式。此次另用网页搜索核查三个来源，检索式和结果如下。原始讲稿与 PDF 保留当时的项目状态。

| 检索词 | 可核查的内容 | 对设计的限制 |
| --- | --- | --- |
| `"Threat Simulation in Virtual Limbo" Clasen site:pure.au.dk` | [Aarhus 预印本](https://pure.au.dk/ws/files/167515165/Threat_simulation_in_virtual_limbo_preprint.pdf#page=2)，第 2 页摘要 | 不确定性与风险构成提问的起点。每天绘制星图是一项需要玩家主动完成的工作。 |
| `"Uncanny behaviour in survival horror games" Tinwell Grimshaw Williams sound DOI abstract` | [Intellect 摘要](https://intellectdiscover.com/content/journals/10.1386/jgvw.2.1.3_1)，接受稿第 1 页 | 实验涉及人物的声音和动作同步。已把设计文档 §4.2 中对低分辨率的推论改为待测试的假设。 |
| `Kirkland Gothic Videogames Survival Horror Silent Hill Series 2012 abstract gothic fragmentation invasion past 106 DOI` | [期刊记录](https://doi.org/10.7227/GS.14.2.8)，第 106 页摘要 | 对旧档案如何进入当下任务的分析属于本项目的解读。未核验全文。 |

## 2026-11-04 · 把文献真正读到手

**问题 / 想法。** 上一版三篇里有两篇是"线索"（Costikyan、Stobbart），都闭源。老师要我
把文献读完，所以我去找能真正读到的版本。

**检索或阅读。** 先查两本书的开放获取状态：OpenAlex 显示 Costikyan 的
`oa_status: closed`、无摘要字段；Stobbart 同样闭源、无摘要。查了 Stobbart 的作者页，
她在 Lancaster 机构库有开放稿，但都不是 *Videogames and Horror* 本身。

于是换策略：加 `is_oa:true` 重新检索，找**承担同样论证位置**且**能真正读到**的论文。
一次查询命中两篇：

- **Kjeldgaard-Christiansen & Clasen**,〈Threat Simulation in Virtual Limbo〉, *JGVW*
  11:2 (2019)——Aarhus 预印本。
- **Tinwell, Grimshaw & Williams**,〈Uncanny Behaviour in Survival Horror Games〉,
  *JGVW* 2:1 (2010), 3–25——Bolton 接受稿。

**来源与定位。** `web_fetch` 不支持 PDF，所以用 `Invoke-WebRequest` 下载到
`sources/raw/`，再用 Python 的 `pypdf` 提取文本。读到并记录：

- Kjeldgaard-Christiansen & Clasen，第 4 页：我们怕黑，因为黑暗「limits our access to
  information about our surroundings」；第 11 页：恐怖游戏的吸引力在于提供「safe
  experience with prototypical fear scenarios」。
- Tinwell 等，摘要（接受稿第 1 页）：动作与声音「exaggerate the uncanny phenomenon」，
  「the least synchronized were perceived to be the most frightening」。

**我的想法。** 第一篇那句"黑暗限制信息"几乎是替我写的机制一——我原来只能说"我故意不给
你看"，现在可以说"信息受限本身就是威胁信号"。

但我不接受它的结论：他们说玩家最终会获得**掌控感（mastery）**，所以恐怖游戏是愉快的。
我的游戏第七天剥夺控制、不给回报。这不是我没想到，这是我对那套解释的反问。

第二篇解决了我一直说不清的问题：为什么低画质会更可怕。答案是**不同步**——动作、表情、
声音对不上。320×180 天然对不上。

**设计变更。** 设计文档 §四 重写：三篇全部换成读过版本，并在 4.1 末尾写明我与
Kjeldgaard-Christiansen & Clasen 的分歧（掌控感 vs 剥夺控制），这成了"我的贡献"的第二层。

**下一步。** 把七款游戏的截图配上，让"来源"不只是文字。

---
## 2026-11-04 · 我说的来源是游戏，不是文献

**问题 / 想法。** 展示前一天，我推翻了第二版。问题出在最根本的一步：**我把灵感来源搞错了。**

agent 一直在帮我找"相关的学术文献"——先是 Daston 和 Gitelman（官僚客观性），再是
Lovecraft、Carroll、Fisher（恐怖理论）。但那两版都不是这款游戏的来路。真正的来路是
**我玩过的游戏**。agent 猜不出来，只能问我。

**检索或阅读。** 我把七款游戏和各自给了我什么讲清楚了（见书目第一节）。agent 据此重排：
**游戏是文化来源，文献是分析工具。**

**来源与定位。**

- Iron Lung（2022）→ 低信息 + 克苏鲁式恐惧；**直接移植**：拍照 → 星图记录。
- I Have No Mouth, and I Must Scream（1995）→ 无法逃脱的注定。
- Fears to Fathom（2021–23）→ 日常生活里的异常感。
- Firewatch（2016）→ 孤独感与隔离感。
- Chilla's Art（2018–）→ 低画质的恐怖谷 + 日常恐怖。
- Sally Face（2016–19）→ 屏中屏；**直接移植**：GameBoy → 我的桌面小游戏。
- Silent Hill（1999–）→ 心理恐怖。

**我的想法。** 说清来源之后，我才看见两个"直接移植"和一个"结构性借用的区别"：
铁肺的拍照和 Sally Face 的 GameBoy 是照着做的；看火人只是同一个结构（独守一座塔、
人声从机器里来），我把它改得更狠——那个人已经离职了。

还有一处我以前没说清：我以为自己"想表现孤独"，其实孤独是从看火人那里学来的一种
**技术手段**，不是一个主题。

**设计变更。** 设计文档整篇重写：第二节改成"六个机制 + 各自的游戏来源"，
文献从"灵感来源"降为"为什么有效的解释"。

**下一步。** 把三篇游戏研究核实清楚，至少要有一篇能读到。

---

## 2026-11-04 · 检索：一次查询拿到两篇

**问题 / 想法。** 既然走游戏研究，就要找到接得住这六个机制的三篇。

**检索或阅读。** 三次 OpenAlex 查询（记录在书目）。

**来源与定位。** `title.search:videogames and horror` 一次就返回了两篇：Stobbart 的
专著（2019）与 **Kirkland 关于寂静岭的论文**（*Gothic Studies* 14:2, 2012, 106–122）。
`title.search:uncertainty in games` 命中了 Costikyan（MIT Press, 2013）。

**我的想法。** Kirkland 那篇几乎是照着我的来源清单出现的——我列了寂静岭，就搜到了专门
讨论寂静岭与哥特传统的论文。这是本次作业里第一次"检索词和真正的问题对齐"。

我读了 Kirkland 的摘要（第 106 页），里面四个关切——异世界的侵入、碎裂叙事、过去侵入
现在、精神分析维度——正好能解释我的机制三和机制六。

Costikyan 和 Stobbart 只有记录，没有摘要，所以只能标线索。

**设计变更。** 三篇文献的分配写进设计文档 §四：Kirkland 接③⑥，Costikyan 接①，
Stobbart 接②。

**下一步。** 把"线索"在展示里说出来，而不是含糊过去。

---

## 2026-11-04 · 方向错了两次

**问题 / 想法。** 第一次我把项目论证成"官僚客观性"（表格比观察活得更久）；第二次改成
"恐怖机制"但来源仍从文献里找。两次都偏了。

**检索或阅读。** 无。这一条是自我批评。

**来源与定位。** 无。

**我的想法。** 两次错的是同一个东西：**我让 agent 从文献出发，而不是从我做的东西出发。**

agent 的第一个框架（监控／官僚）听起来很学术，但游戏里根本没有人看着你；
第二个框架（宇宙恐怖理论）听起来很贴题，但那是我读过 Lovecraft 之后的合理化，
不是我动手做的时候在想的事。

真正在想的事很具体：铁肺那张模糊的照片让我很不舒服，我想做那个感觉。

**设计变更。** 现在的框架是：**七款游戏 → 六个机制 → 三篇文献解释为什么有效**。
在这个顺序里，文献排在最后，因为它在我的实际过程里就排在最后。

**下一步。** 把这个顺序讲清楚，别人才知道我不是先读理论再设计。

---

## 2026-11-03 · 六个机制是怎么被拆出来的

**问题 / 想法。** 如果不能用"宇宙恐怖"这种大词概括，这款游戏到底做了哪几件具体的事？

**检索或阅读。** 无。方法是对着自己的构建逐条问：这里我做了什么让玩家不舒服？

**来源与定位。** 无（自我分析）。

**我的想法。** 拆出六条，并发现它们是一条链：
看不清 → 逃不掉 → 还得过日子 → 没有人会来 → 恐怖发生在日常界面里 → 被审视的是自己。

agent 提议加一条"血腥/视觉冲击"，我否掉了：这款游戏几乎没有血腥。

**设计变更。** 成为设计文档第二节，也是展示主体。

**下一步。** 每一款游戏配一条机制，看看能不能对上——结果正好对上。

---

## 2026-11-03 · 我不主张什么

**问题 / 想法。** 动手之前先写下我**不能**作的声称。

**我的想法。**

- 不说"这款游戏批判官僚制"——不是我做它的原因。（这一条后来救了我。）
- 不说"宇宙恐怖揭示了科学的限度"——撑不住。
- 不说沉默是艺术选择。它是缺口。如果我在课上讲成气氛，机制四就站不住。

**设计变更。** 无；这是展示用的约束清单。

**下一步。** 拆机制，配图，然后回头找来源——不是找文献，是找我自己的来源。
