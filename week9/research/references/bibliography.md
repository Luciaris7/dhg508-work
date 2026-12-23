# 书目与检索记录 · 观测站日志

本项目的来源分两类，必须分开记：

- **文化来源 = 七款游戏。** 灵感来自玩过的游戏，不是文献。
- **分析工具 = 三篇游戏研究。** 它们不解释灵感从哪来，只解释这些手法**为什么有效**。

未读过的搜索结果只是线索；只有读过的段落才是发现。

检索途径：**OpenAlex works API**（`https://api.openalex.org/works`）。前两篇的阅读记录分别对应预印本与接受稿。Kirkland 仅查到第 106 页摘要。下文的 `sources/raw/` 是当时工作区的下载路径，公开仓库用 DOI 和机构库链接指向来源。

---

## 一、七款游戏（文化来源，一手参照）

| 游戏 | 年份 | 开发者 / 平台 | 它给了《观测站日志》什么 | 落在哪个机制 |
| --- | --- | --- | --- | --- |
| **Iron Lung 铁肺** | 2022 | David Szymanski · PC | 低信息获取 + 克苏鲁式恐惧。**直接移植**：拍照 → 星图记录 | ① 低信息 |
| **I Have No Mouth, and I Must Scream 无声狂啸** | 1995 | Cyberdreams · PC（原著 Harlan Ellison） | 无法逃脱的注定：结局已写好，努力从一开始无效 | ② 不可逃脱 |
| **Fears to Fathom 溯源之惧** | 2021–2023 | Rayll · PC | 日常生活里的异常感：普通的一晚，然后有件事开始不对 | ③ 日常的异常 |
| **Firewatch 看火人** | 2016 | Campo Santo · PC | 孤独感与隔离感：独守瞭望塔，人声只从无线电里来 | ④ 孤独 |
| **Chilla's Art 系列** | 2018– | Chilla's Art · PC | 低画质带来的恐怖谷效应 + 日常恐怖 | ⑤ 低画质 |
| **Sally Face** | 2016–2019 | Portable Moose · PC | 屏中屏：角色掏出一台 GameBoy，真的能玩。**直接移植**：我的桌面小游戏 | ⑤ 界面内的小游戏 |
| **Silent Hill 寂静岭系列** | 1999– | Konami · 多平台 | 心理恐怖：怪物长在角色的罪与恐惧上，被审视的是角色 | ⑥ 内在的恐怖 |

**两处直接移植**（不是"受到影响"，是照着做的）：

1. **铁肺的拍照 → 我的星图。** 铁肺用一台老相机拍下外部、只能看模糊照片；我的玩家每天
   把异常画进星图，也只能从这张图上知道它变大了。
2. **Sally Face 的 GameBoy → 我的桌面小游戏。** 站内电脑里有一个能真的玩的街机游戏
   *The Gift of X*，第二天凭空出现。

**参考截图**：七款游戏的截图取自各自 Steam 商店页面，存放在
`reslides/examples/starter/public/obs/ref/`，仅用于课堂评论。

---

## 二、三篇游戏研究（两篇全文，一篇摘要）

### Kjeldgaard-Christiansen, Jens, and Mathias Clasen. "Threat Simulation in Virtual Limbo: An Evolutionary Approach to Horror Video Games." *Journal of Gaming and Virtual Worlds* 11, no. 2 (2019). DOI [10.1386/jgvw.11.2.119_1](https://doi.org/10.1386/jgvw.11.2.119_1).

**已读**：作者存放于 Aarhus University 的预印本全文（33 页），已下载到
`sources/raw/threat_limbo.pdf`。[Aarhus 机构库预印本](https://pure.au.dk/ws/files/167515165/Threat_simulation_in_virtual_limbo_preprint.pdf)

**可引用段落：**

- **摘要（预印本第 2 页）**：「Horror games invite players to simulate prototypical fear
  scenarios of uncertainty and danger.」
- **第 4 页**：我们怕黑，「because it **limits our access to information** about our
  surroundings, thereby allowing predators and hostile conspecifics to creep up on us
  unnoticed」。
- **第 11 页**：「Horror video games, then, are organized around the quintessentially
  adaptive pursuits of **threat assessment and threat negotiation**.」
- **第 11 页**：恐怖游戏的吸引力在于提供「**safe experience with prototypical fear
  scenarios**」。

**接在我的哪条机制上**：① 低信息（黑暗＝信息受限）与 ② 不可逃脱（安全的威胁模拟）。

**注意**：我读的是预印本，页码为预印本页码；正式版页码不同。

### Tinwell, Angela, Mark Grimshaw, and Andrew Williams. "Uncanny Behaviour in Survival Horror Games." *Journal of Gaming and Virtual Worlds* 2, no. 1 (2010): 3–25. DOI [10.1386/jgvw.2.1.3_1](https://doi.org/10.1386/jgvw.2.1.3_1).

**已读**：University of Bolton 机构库的接受稿全文（40 页），已下载到
`sources/raw/uncanny_survival.pdf`。[出版社摘要](https://intellectdiscover.com/content/journals/10.1386/jgvw.2.1.3_1)

**可引用段落：**

- **摘要（接受稿第 1 页）**：研究虚拟角色的「感知怪异程度」与人形相似度的关系；
  「attributes of motion and sound do exaggerate the uncanny phenomenon and how
  frightening that character is perceived to be」，并且「characters rated as the least
  synchronized were perceived to be **the most frightening**」。
- **摘要（同页）**：作者据此提出可用于设计、以提升恐怖游戏恐惧感的初步假设。

**与机制⑤的关系。** 研究对象是虚拟角色的动作与声音。把这个结果用于像素场景是设计假设。论文没有直接测试低分辨率画面。

### Kirkland, Ewan. "Gothic Videogames, Survival Horror, and the *Silent Hill* Series." *Gothic Studies* 14, no. 2 (2012): 106–122. DOI [10.7227/gs.14.2.8](https://doi.org/10.7227/gs.14.2.8).

**已读**：完整摘要（第 106 页）。**未读**：正文——Edinburgh University Press 付费墙，
机构库无存放稿。

**摘要中的定位**：论文考察哥特传统在生存恐怖游戏中的运作，讨论寂静岭的叙事、美学与玩法
与哥特的关系；列出四个关切——**阴森异世界的侵入**、**碎裂的叙事形式**、**过去侵入现在
的感觉**、**精神分析维度**（第 106 页）。

**接在我的哪条机制上**：③ 日常的异常 与 ⑥ 内在的恐怖。

**状态：部分阅读。** 可引摘要；不可对正文做任何论点归属。

---

## 三、已确认存在但无法获取（因此未使用）

这几篇原本是候选，但都闭源且无开放版本。记下来是为了说明**为什么没用它们**。

| 文献 | 情况 |
| --- | --- |
| **Costikyan, Greg.** *Uncertainty in Games*. MIT Press, 2013. | 闭源；OpenAlex 无 OA 版本（`oa_status: closed`），无摘要字段。 |
| **Stobbart, Dawn.** *Videogames and Horror*. University of Wales Press, 2019. | 闭源；OpenAlex 无摘要字段。作者在 Lancaster 机构库有**其他**章节的开放稿，但不是这本。 |

**处理方式**：不把它们写成"已读"，也不引用；改用手头能真正读到的两篇开放获取论文，
承担同样的论证位置。

---

## 四、检索记录

| 日期 | 查询词（原样） | 途径 | 结果 |
| --- | --- | --- | --- |
| 2026-11-04 | `filter=title.search:videogames and horror` | OpenAlex | 命中 Stobbart（2019）与 Kirkland（2012）。 |
| 2026-11-04 | `filter=title.search:uncertainty in games` | OpenAlex | 命中 Costikyan（2013）——闭源。 |
| 2026-11-04 | `search=horror video games uncertainty information` + `is_oa:true` | OpenAlex | 命中两篇开放获取论文：Kjeldgaard-Christiansen & Clasen（2019）、Tinwell 等（2010）。**这是本次真正的突破。** |
| 2026-11-04 | `filter=author.id:A5000614010`（Stobbart） | OpenAlex | 查到她在 Lancaster 的开放稿，但都不是 *Videogames and Horror* 本身。 |
| 2026-11-04 | Steam `storesearch` + `appdetails` | Steam 公开 API | 取七款游戏的商店截图，各一张。 |

**下载与提取**：两篇 PDF 用 `Invoke-WebRequest` 下载到 `sources/raw/`，用 Python 的
`pypdf` 提取文本后阅读（`web_fetch` 不支持 PDF）。

---

## 五、引用规范

1. 游戏作为**文化来源**引用时给出：名称、年份、开发者、以及"它给了我什么"。游戏不是
   学术文献，不与三篇论文混排。
2. 学术文献只对**已读**的段落做引用，并给出页码；**必须注明读的是预印本／接受稿还是
   正式版**，因为页码不同。
3. 不可获取的工作一律不引用，并在此记下原因。
4. 不编造引文、页码或出版年。
