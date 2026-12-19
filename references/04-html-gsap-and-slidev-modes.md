# 04 · HTML + GSAP 单文件演示与 Slidev 技术演示模式

> 整合来源：`slides-ai-plugin`（v0.5.0）双格式编排与 12 套预设 + `slidev`（@slidev/cli v53.5.1）Markdown+Vue 演示模式。

## 1. 按时长映射页数 & 幻灯片类型词表

| 时长 | 建议页数 | 推荐骨架 |
|---|---|---|
| **5 分钟（闪电演讲）** | 5–7 页 | Hook → 2–3 核心点 → CTA |
| **15 分钟（短汇报/开题）** | 12–18 页（高精炼骨架可扩展至 20–24 页） | 引入 → 3–4 板块 → 总结 → 问答 |
| **30 分钟（学术/会议报告）** | 25–35 页 | 封面 → 目录 → 5–6 板块 → 结论与 Q&A |
| **45 分钟（主题演讲）** | 35–50 页 | 封面 → 目录 → 7–8 板块 → 总结 → CTA |
| **60 分钟（工作坊）** | 40–60 页 | 封面 → 目录 → 练习驱动板块 → 复盘 |

**常用页面类型标签**：`title`, `section-divider`, `content`, `image-focus`, `comparison`, `quote`, `code`, `feature-grid`, `timeline`, `metrics`, `diagram`, `demo-divider`, `audience-question`, `closing`。

## 2. HTML vs PPTX 格式选型矩阵

| 能力维度 | HTML（单文件 / Slidev） | PPTX（原生 PowerPoint） |
|---|---|---|
| 时间轴/滚动/弹簧动效（GSAP/CSS） | 原生擅长 | 不适用（改用轻量进入/Morph） |
| Mermaid 动态流程图 / 内嵌视频 | 原生擅长 | 需转 SVG/PNG 或外链 |
| 离线共享与接收方二次编辑 | 受限 | **最佳**（文本/表/图原生可改） |
| 演讲者视图与备注导出 | 有限（Slidev 内置演讲者模式） | **最佳**（原生 Presenter View） |
| 响应式多端预览 | 最佳 | 固定画布比例 |

## 3. 12 套 curated 视觉风格预设（每次选 3 套供用户决策）

| 类别 | 预设名 | 核心背景 / 文字 / 主辅色 | 推荐字体配对（标题 / 正文） | 签名元素 |
|---|---|---|---|---|
| **技术开发** | `Dark Monospace` | `#0d1117` / `#e6edf3` / `#58a6ff` + `#3fb950` | JetBrains Mono / IBM Plex Mono | 细网格、光标动画、左边框代码块 |
| **技术开发** | `Terminal Green` | `#0a0a0a` / `#33ff33` / `#33ff33` + `#00ccff` | Share Tech Mono / Fira Code | 扫描线、打字机效果、CRT 微圆角 |
| **技术/AI 演示** | `Neon Cyber` | `#0a0a1a` / `#e0e0ff` / `#00f0ff` + `#ff00aa` | Orbitron / Exo 2 | 霓虹微发光、暗噪点渐变 |
| **企业/路演** | `Swiss Modern` | `#ffffff` / `#1a1a1a` / `#ff3300` + `#0066ff` | Clash Display / IBM Plex Sans | 显式网格、非对称构图、红强调条 |
| **企业/B2B** | `Clean Corporate` | `#ffffff` / `#212529` / `#4361ee` + `#3a0ca3` | Plus Jakarta Sans / Source Sans 3 | 顶部细彩条、轻阴影卡片 |
| **数据/金融** | `Midnight Blue` | `#1a1f36` / `#e0e4f0` / `#6366f1` + `#22d3ee` | Manrope / DM Sans | 数据高亮卡、清爽指标网格 |
| **SaaS/产品** | `Gradient Wave` | `#0f0c29` / `#ffffff` / `#24c6dc` + `#514a9d` | Sora / Nunito Sans | 动态渐变波纹、毛玻璃卡片 |
| **发布/强张力** | `Bold Signal` | `#0a0a0a` / `#ffffff` / `#ff6b35` + `#ffd700` | Cabinet Grotesk / General Sans | 大号数字导航、渐变强调卡 |
| **教育/温和** | `Warm Minimal` | `#faf8f5` / `#2d2d2d` / `#c05c3c` + `#4a7c6f` | Fraunces / Outfit | 暖米色、陶土绿鼠尾草点缀 |
| **创意/品牌** | `Dark Botanical` | `#1a1a1a` / `#f0ebe3` / `#c9b896` + `#e8b4b8` | Cormorant Garamond / IBM Plex Sans | 柔径向光晕、衬线配无衬线 |
| **媒体/叙事** | `Vintage Editorial` | `#f5f0e8` / `#1a1a1a` / `#c41e3a` + `#1a3a5c` | Playfair Display / Lora | 首字下沉、经典引文、深红点缀 |
| **学术/研究** | `Paper & Ink` | `#fefdfb` / `#2c2c2c` / `#1a5276` + `#7d3c98` | EB Garamond / Crimson Pro | 细横线、脚注引文、学术纸质感 |

- **可选氛围纹理配方**：① `Noise Texture`（暗底 0.04 噪点 SVG）；② `Gradient Mesh`（多层径向渐变）；③ `Geometric Grid`（60px 浅线网格）；④ `Grain Overlay`（0.03 胶片颗粒）。
- **对比度铁律**：所有文字配对须满足 **WCAG AA**（正文 `≥ 4.5:1`，大字 `≥ 3:1`）。

## 4. HTML + GSAP 单文件演示要点

- 视口自适应锁比例（如 `100vw × 100vh` 内居中缩放 `16:9` 画布），支持键盘 `←`/`→`/`Space` 翻页、页码进度条与可选讲者备注抽屉。
- CSS 变量集中管理预设；每页独立 `<section>`，用 GSAP Timeline 做克制的淡入与位移动效，尊重 `prefers-reduced-motion`。
- 双格式需求（同时交付 HTML + PPTX）时，**共用同一份定稿 `slide-outline.md`，逐一串行生成并分别校验**。

## 5. Slidev（Markdown + Vue）技术演示要点

- 使用 `---` 分隔幻灯片，首页 YAML frontmatter 配置 `theme`、`title`、`transition`、`class`。
- 原生支持 Shiki 代码高亮（含行号步进高亮 `{1-3|5}`）、Mermaid 图表、KaTeX 数学公式、`<v-click>` 渐进揭示与 `<!-- 备注 -->` 演讲者模式。
- 本地启动命令：`npx slidev slides.md`（或导出 PDF/PNG/SPA）。
