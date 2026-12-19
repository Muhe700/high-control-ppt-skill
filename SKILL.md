---
name: high-control-ppt
description: >-
  End-to-end high-controllability presentation workflow integrating academic argument rigor,
  copy/notes/visual/template hard separation, BioRender-style tension illustrations,
  native PPTX engineering (16:9 widescreen, template inspection, entrance-only animations,
  deterministic template editing), HTML+GSAP single-file decks, and Slidev technical decks.
  Use whenever the user wants to plan, outline, polish, illustrate, design, build, edit,
  review, or rehearse a presentation, thesis defense, grant proposal briefing, seminar talk,
  pitch deck, HTML slides, or Slidev deck. 触发词：做PPT、PPT大纲、开题报告PPT、答辩PPT、
  汇报逻辑、配图指引、PPT插图、HTML幻灯片、Slidev、模板填充、PPT审校、讲者备注、演练。
---

# High-Control PPT — 统一高可控演示文稿技能

本技能整合本项目自研的 **高可控 PPT 工作流（`ppt-outline-writer` + `ppt-illustrator` + 通用工程脚本规范）**，并融汇 5 项开源演示文稿技能/框架的方法论与工程规范（详单与开源协议见 [CREDITS.md](CREDITS.md)），覆盖从 **立意大纲 → 备注剥离 → 模板实测 → 视觉张力与配图 → 多格式制作（原生 PPTX / 固定母版 / HTML+GSAP / Slidev）→ 讲者模拟演练与真机质检** 的全生命周期。

> **核心哲学（“四重分离 · 四重实测 · 四重闭环”）**
> 1. **四重关注点硬分离**：上屏纯文案 `PPT大纲.md`、讲者口播与拆雷 `讲者转场与备注稿.md`、视觉蓝图 `配图指引.md`、模板工程参数 `模板规范.md` 各司其职，严禁混写。
> 2. **四重物理与真值实测**：源稿及内嵌图实测、模板 XML 真实宽高与字库膨胀实测、文献合规获取实测、投影等效字号与最终渲染像素实测。
> 3. **四重全链条闭环**：时长与叙事闭环、三层规模口径一致闭环、GB/T 7714—2015 引文三方闭环、原生可编辑与仅进入动画闭环。

---

## 一、模式路由（按任务类型选择唯一主路径）

收到任务后先判断目标场景，只激活对应的主流程与参考文件：

| 场景 / 用户需求 | 主路由 | 按需读取的参考模块 |
|---|---|---|
| **学术开题、学位答辩、基金汇报、科研组会**（默认高可控模式） | 完整 6 步门控工作流（下方第二节） | `01` → `05` → `02` → `03` → `06` |
| **普通汇报 / 商业提案 / 通用原生可编辑 PPTX** | 精简大纲确认 → 模板规范 → 原生 PPTX 设计与动画 | `01` → `03` → `06` |
| **套用既有 `.pptx` 固定母版批量填充 / 精准修改** | 先核查母版与占位符 → 先审内容计划 → 原子化编辑 + 静态可见性检查 | `03` → `06` |
| **需要酷炫网页交互 / 单文件动画演示（HTML + GSAP）** | 时长规划 → 选 3 套风格预设 → 生成单文件响应式 HTML 演示 | `04` → `06` |
| **开发者 / 代码演示（Markdown + Vue / Slidev）** | 搭建 Slidev 工程结构、布局、代码块、Mermaid/KaTeX 与演讲者模式 | `04` → `06` |
| **只做局部环节**（如仅改大纲、仅做配图指引、仅做讲者模拟演练） | 直接切入对应参考模块，不强行重跑无关步骤 | 对应 `01`–`06` |

### 参考模块索引（均在 `references/`）

1. [01-outline-and-narrative.md](references/01-outline-and-narrative.md)：纯文案大纲、标题“形断而神不断”双轨分离、禁裸统计黑话、学术谦逊去黑话、三层规模口径、鱼骨图 / Ghost Deck 体检、六维跨页口径一致性与 GB/T 7714—2015 引文闭环。
2. [02-visual-tension-and-illustrations.md](references/02-visual-tension-and-illustrations.md)：`配图指引.md` 规范、三源素材调度、OA 合规检索与闭源汇报红线、八大高对比度张力原型、BioRender 极简色板与双编码、`1440px` 投影级字号反算、过时标识无痕修补与四重视觉 QA。
3. [03-template-and-pptx-engineering.md](references/03-template-and-pptx-engineering.md)：模板 XML 实测清单、缺失商用字体开源映射、60–30–10 学术降噪、非标大画布归一化至 `13.333 × 7.500 in`、原生形状/图表/OMML 能力边界、固定母版确定性编辑契约（`pptc` 规范）与 OOXML 仅进入 `Fade` 动画规范。
4. [04-html-gsap-and-slidev-modes.md](references/04-html-gsap-and-slidev-modes.md)：HTML vs PPTX 能力对比、时长→页数映射与幻灯片类型词表、12 套视觉风格预设（含大气纹理配方与 WCAG AA 对比度）、HTML/GSAP 单文件与 Slidev Markdown+Vue 规范。
5. [05-academic-content-and-exhibits.md](references/05-academic-content-and-exhibits.md)：学术汇报论证结构（SCR / Funnel / Answer-First）、一页一图与图上直接标注、左图右文布局、图表优于表格原则、`~40` 词文字克制与结论页常驻 Q&A 规则。
6. [06-qa-rehearsal-and-delivery.md](references/06-qa-rehearsal-and-delivery.md)：全链路验收总清单、常见版式崩溃排查表、**模拟讲者演练协议**（口播时长估测、点击序与备注口径同步、高频提问拆雷）以及**独立任务目录管理规范**。

---

## 二、高可控 6 步门控主流程（默认）

### Step 1 · 纯文案大纲与讲者备注剥离（必读 `01`、`05`）
- **先核源稿真值与时长预算**（如 12–15 分钟按 25–45 秒/页极限精简骨架；30 分钟按 1.0–1.3 分钟/页），连同源文档内嵌图表核对全部数字、年份与引文分母。
- **产出两个独立文档**：
  - `PPT大纲.md`：**只写会上屏的文字**（禁配色/字号/布局/动画/口播词）；目录页 `# 目录` 用凝练正式书面语域；正片标题采用“**形断**”短判断或设问切片，**禁连词长链**、**禁裸统计黑话上标题**（先白话、后术语）；回溯前人页绝不剧透本课题做法；严守学术谦逊度。
  - `讲者转场与备注稿.md`：承接“**神不断**”的口播转场钩子、防追问垫话、首尾数字大闭环与停顿提示，供后期写入 PPT 演讲者备注栏。
- **自检**：执行 Ghost Deck 顺读 / 鱼骨图逻辑审查、六维跨页口径总检与 GB/T 7714—2015 引文三方闭环校验。

### Step 2 · ⛔ 用户确认门控（硬停顿）
- 将完成自检的 `PPT大纲.md` 与 `讲者转场与备注稿.md` 交用户审阅；**未收到用户明确“大纲确认”指令前，绝不进入制作或改写阶段。**

### Step 3–4 · 模板实测与 `模板规范.md` 固化（必读 `03`）
- 若用户提供 `.pptx` 模板，**绝不盲信自动化工具上报的默认母版占位符**，实测真实物理宽高、空白母版、sRGB 色彩、字体缺失与 `.fntdata` 内嵌字库膨胀、旧周年徽章与目录阅读序。
- 遇非标超大画布（如 `20×11.25 in`），终稿**统一归一化至标准 16:9 `13.333 × 7.500 in`（`960 × 540 pt`）**，收窄装饰外框使纯白主卡占比 `≥ 75%`（实战可达 `~79%`）；缺失商用字映射至本机开源等价字（如 `Noto Serif SC` / `Noto Sans SC` + `Arial`）。
- 固化输出独立 `模板规范.md`。

### Step 5 · 素材筹备、配图指引与高张力插图（必读 `02`）
- 优先复用源文档 `.docx` 内嵌原图；外部文献仅走公开合规接口（严禁绕过付费墙/403/CAPTCHA，拒用预印本警示封面充当正式刊发截图），闭源清单列明移交用户补充。
- 按页输出 `配图指引.md`，匹配 **八大高对比度张力原型**，坚持 **投影级大图大字反算**（`1440px` 宽画布、核心标签 `≥16–18px`、复杂文字流程/DAG/森林图优先原生 PowerPoint 形状）。
- 纯矢量图同步留存可编辑 `.svg` 与 `2x .png`；每张图必须开图逐像素验收零裁剪残边、零文字压线。

### Step 6 · 多格式生成、分层动画、模拟演练与真机 QA（必读 `03`/`04`/`06`）
- **文案锁死**：上屏文字与 Step 2 定稿 `PPT大纲.md` 100% 一致；页底引文 `[n]` 统一置 **右下角、小字、不加黑、低饱和灰蓝**。
- **分层仅进入动画**：封面与参考文献静态全显；正片按 **“问题/前提先出 → 支撑材料/图表次出 → 结论/追问压轴”** 编排点击顺序，统一轻量 `Fade` 切页与 **仅进入淡入（无退出隐藏）**，保证 PDF/静态打印 100% 完整。
- **环境适配提醒（Gemini 网页版 vs 本地工具）**：
  - 在 **Gemini 网页版**中，你可直接依据本技能输出全套纯文案大纲、备注稿、配图指引、SVG/HTML 示意图代码、单文件 HTML+GSAP 演示、Slidev Markdown、以及可本地运行的 `python-pptx` 生成脚本；
  - 若具备本地执行环境，可搭配本仓库 `local-tools/` 下的 5 个 Python 辅助脚本与 PowerPoint COM 完成全自动化质检、导图与验证。
- **模拟讲者演练**：以第一人称按 `[点击 N]` 顺序完整试讲一遍，核验总时长、备注口径是否与上屏最新版同步、以及点击顺序是否提前剧透。

---

## 三、交付硬性准则

1. **学术汇报末页**：停留在 **“结论 + 致谢落款”** 常驻页供专家提问，禁止以空白“谢谢观看”收尾。
2. **隐私与合规**：汇报个人编号（如学号）按需隐去；不在开源仓库或公开分享包中夹带涉密源稿、闭源论文 PDF 或超大型授权字库。
3. **独立任务归档**：建议每次新 PPT 任务单独建文件夹 `<任务名>/`，内含源稿、`PPT大纲.md`、`讲者转场与备注稿.md`、`配图指引.md`、`模板规范.md`、`文献素材/`、`构建脚本与素材/`、终稿与 `历史版本/`。
4. **开源致谢透明**：本技能融汇多项第三方开源成果，再分发或衍生时请保留 [CREDITS.md](CREDITS.md)。
