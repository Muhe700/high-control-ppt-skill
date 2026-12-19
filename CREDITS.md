# 第三方技能与开源致谢（Credits & Third-Party Attributions）

本统一技能 **`high-control-ppt`** 在构建与提炼过程中，融合了本项目自研的高可控 PPT 工作流及以下 **5 项第三方开源技能 / 演示框架** 的方法论、工程契约与设计规范。

> **说明**：本仓库与 Gemini 网页版导入包（`high-control-ppt.zip`）**仅收录重新归纳编写的 Markdown 工作流规范与本项目自研辅助脚本**，**不包含**任何第三方仓库的源码包、`node_modules`、商业字库、PDF 或闭源文献文件。所有上游知识产权与协议归原作者所有。

---

## 一、本项目自研部分（原创）

| 模块 | 说明 | 协议 |
|---|---|---|
| **`ppt-outline-writer`** | 四重分离、标题“形断而神不断”双轨分离、禁裸统计黑话+先白话后术语、学术谦逊度清洗、三层规模口径、一手原文分母核验、鱼骨图自检、六维跨页口径一致性与 GB/T 7714—2015 引文三方闭环 | MIT |
| **`ppt-illustrator`** | 三源素材分级调度、OA 合规检索与闭源清单红线、八大高对比度张力原型、BioRender 极简视觉与双编码、`1440px` 投影级字号反算、过时周年徽章无痕修补与四重视觉 QA | MIT |
| **高可控工程规范与 `local-tools/`** | 标准 `13.333 × 7.500 in` 归一化与外框瘦身、分层仅进入 `Fade` 动画与 PowerPoint COM 复验规范、模拟讲者演练协议、独立任务目录规范，以及 5 个自研 Python 工具脚本 | MIT |

---

## 二、所引用与致谢的第三方开源技能 / 项目

| 技能 / 项目 | 作者 / 版权方 | 开源协议 | 官方仓库 | 本技能借鉴与融合的内容 |
|---|---|---|---|---|
| **[academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill)** | Gabberflast (`Copyright (c) 2026 Gabberflast`) | **MIT**（依上游仓库 `LICENSE` 文件；注：上游原 `SKILL.md` frontmatter 残留了模板字样 `Proprietary`） | `https://github.com/Gabberflast/academic-pptx-skill` | Structured Argument / Visual-Narrative 区分、SCR / Funnel / Answer-First 叙事脊柱、Action Title 与 Ghost Deck Test、一页一图与图上直接标注 “So What”、左图右文顺序、`~40 words` 精炼原则、引用规范与结论页常驻 Q&A（禁空白“谢谢观看”） |
| **[ppt-master](https://github.com/hugohe3/ppt-master)** (`v7.3.0`) | Hugo He (`Copyright (c) 2025-2026 Hugo He`) | **MIT** | `https://github.com/hugohe3/ppt-master` | 原生可编辑 PPTX 工程理念与能力边界（DrawingML / SVG 映射、187 Office 预设形状、6 种布尔运算、原生图表/表格/OMML 公式、轻量转场与动画能力分层路由纪律） |
| **[ppt-skill (`pptc`)](https://github.com/brusdeylins/ppt-skill)** (`v1.3.0`) | Matthias Brusdeylins (`Copyright (c) 2026 Matthias Brusdeylins`) | **MIT** | `https://github.com/brusdeylins/ppt-skill` | 固定模板确定性原子编辑工程思想：先定纲审批再动文件、`1-based` 页码汇报与 ID/标题精确寻址、失败即回滚、以及 `TEXT_OVERFLOW` / `ELEMENT_OVERLAP` / `OFF_SLIDE` / `ANIM_STATIC`（静态打印防遮挡）/ `ANIM_DROPPED` 等自动 Lint 质检准则 |
| **[slides-ai-plugin](https://github.com/proyecto26/slides-ai-plugin)** (`v0.5.0`) | Proyecto 26 (`Copyright (c) 2026 Proyecto 26`) | **MIT** | `https://github.com/proyecto26/slides-ai-plugin` | HTML 与 PPTX 双格式编排与能力对照、按汇报时长映射页数与页面类型词表、12 套 curated 视觉风格预设（配色/字体配对/氛围纹理配方）及 WCAG AA 对比度核查原则 |
| **[Slidev](https://github.com/slidevjs/slidev)** (`@slidev/cli v53.5.1`) | Anthony Fu & Slidev contributors (`slidevjs`) | **MIT** | `https://github.com/slidevjs/slidev` | Markdown + Vue 面向开发者与技术分享的演示体系（`---` 分页、Shiki 代码步进高亮、Mermaid/KaTeX、`<v-click>` 渐进揭示与演讲者模式） |

---

## 三、合规与再分发提醒

- 上述 5 项开源项目均以 MIT 协议发布；若对本技能进行二次修改、开源或商业再分发，请同时保留本文件与 [LICENSE](LICENSE) 中的版权与协议声明。
- 本项目在构建演示文稿时遵循开放获取（OA）合规检索原则，不绕过任何付费墙或反爬验证，也不在本仓库夹带第三方受版权保护的文献 PDF、演示模板或商业内嵌字库。
