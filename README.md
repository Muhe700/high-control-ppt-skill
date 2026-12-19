# High-Control PPT Skill（统一整合技能 · 支持直接导入 Gemini 网页版）

将本项目自研的 **高可控 PPT 工作流（`ppt-outline-writer`、`ppt-illustrator` 与通用工程脚本规范）**，以及 5 项开源演示文稿技能/框架的方法论与工程规范，整合打包为 **1 个可直接导入 Gemini 网页版（`gemini.google.com`）使用的统一技能包**。

> **开源致谢必读**：本项目使用了哪些第三方开源技能，详见 [CREDITS.md](CREDITS.md)（完整列出作者、MIT 协议、上游仓库地址与融合内容）。

---

## 一、如何直接导入 Gemini 网页版使用

本仓库提供的 **`high-control-ppt.zip`** 严格遵循 Gemini 网页版 **Agent Skills (`SKILL.md`)** 上传规范：
- `SKILL.md` 直接位于 ZIP **根目录**（无多余外层套壳目录）；
- 共 **`9` 个纯 `.md` 文件**（低于 Gemini 压缩包 `10` 文件上限）；
- 零 `.pyc` / `__pycache__` / `.DS_Store` / 不支持的代码扩展名，零二进制或大体积冗余。

### 导入步骤
1. 从本仓库 **Releases（或 `dist/high-control-ppt.zip`）** 下载 **`high-control-ppt.zip`**（也可以只上传根目录 `SKILL.md` 作精简版）。
2. 打开 [Gemini 网页版](https://gemini.google.com)。
3. 在左侧栏点击 **Customize（自定义）→ Skills（技能）**（如未直接看到，先点 **More / 更多**）。
4. 点击 **Add skill / Create → Upload skill**，拖入或选择 **`high-control-ppt.zip`**。
5. 核对自动读取的技能名称 `high-control-ppt`、描述与指令无误后，点击 **Create / Save** 启用。
6. 在对话中输入 **`/`** 选择 `high-control-ppt`，或直接提出需求（如“帮我梳理硕士开题报告 PPT 大纲并做讲者备注稿”“生成一套 HTML+GSAP 演示”“帮我检查这份 PPT 大纲的逻辑与口径”）。

---

## 二、技能包内含文件（共 9 个，均在 ZIP 根目录结构下）

```text
SKILL.md                                       # 主入口：四重分离/实测/闭环 + 模式路由 + 6步门控流程
README.md                                      # 使用说明与 Gemini 网页版导入指南
CREDITS.md                                     # 自研模块与 5 项第三方开源技能致谢清单
references/
├── 01-outline-and-narrative.md                # 大纲、形断双轨、去黑话谦逊、三层口径、引文闭环
├── 02-visual-tension-and-illustrations.md     # 配图指引、OA合规、八大张力原型、BioRender、字号反算
├── 03-template-and-pptx-engineering.md        # 模板实测、13.333×7.5 归一化、pptc契约、仅进入Fade动画
├── 04-html-gsap-and-slidev-modes.md           # HTML+GSAP（12套预设）与 Slidev 技术演示模式
├── 05-academic-content-and-exhibits.md        # 学术论证结构、Action Title、一页一图、Q&A常驻结论页
└── 06-qa-rehearsal-and-delivery.md            # 全链路验收表、版式崩溃排查、模拟讲者演练、独立目录规范
```

---

## 三、配套本地 Python 脚本（仓库 `local-tools/`，不放入 Gemini ZIP）

如果你在本地电脑或本地 Agent 环境使用，可直接使用 `local-tools/` 下本项目原创的 5 个辅助工具：

| 脚本 | 用途 |
|---|---|
| `audit_outline.py` | 机械校验 `PPT大纲.md` 的排版泄露、表格列数、字数密度与 GB/T 7714 引文三方闭环 |
| `render_illustration.py` | 用 Playwright Chromium 将 HTML/SVG 插图渲染为 `2x PNG` 并同步导出可编辑 `.svg` |
| `inspect_template.py` | 实测 `.pptx` 模板真实画布尺寸、母版结构、HEX 色板、字体与内嵌 `.fntdata` 体积膨胀 |
| `audit_img_legibility.py` | 检查成品 `.pptx` 图片畸变、填充率、有效 DPI 与 HTML 源等效投影字号 |
| `validate_and_export_pptx.py` | 调用本机 PowerPoint COM 校验尺寸/转场/动画触发计数/备注，并导出全页 PNG 与接触表 |

---

## 四、使用的第三方开源技能速览

详表与版权说明请见 [CREDITS.md](CREDITS.md)：

- [academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill) — Gabberflast（MIT）
- [ppt-master](https://github.com/hugohe3/ppt-master) — Hugo He（MIT）
- [ppt-skill (`pptc`)](https://github.com/brusdeylins/ppt-skill) — Matthias Brusdeylins（MIT）
- [slides-ai-plugin](https://github.com/proyecto26/slides-ai-plugin) — Proyecto 26（MIT）
- [Slidev](https://github.com/slidevjs/slidev) — Anthony Fu & Slidev contributors（MIT）

## 五、License

本项目原创部分采用 [MIT License](LICENSE)；第三方技能权利归各自作者所有。
