# zjj-academic-writing

朱杰专属学术写作与成稿范式（基于 `python-docx` + `matplotlib`），适用于文献综述、中文期刊论文、课程综述论文、学位论文综述章，以及将分析结果整理为规范 Word 文字稿。

## 目录结构

```text
zjj-academic-writing/
├── README.md
├── SKILL.md                 # 技能主指令（触发条件、写作纪律、排版规范与验收流程）
└── scripts/
    └── audit_docx.py        # 生成 .docx 后的自动格式与引用审计脚本
```

## 核心规范速览

- **行文与结构**：灵活的“一句话例证”叙事律（2—3 篇分号串联与独立句、转折对比句、短句小结穿插，防机械同构）；总—分—总与方法用途前置；拒绝实验报告式比例措辞与空话。
- **科学性纪律**：宏观态势（全库计量）与精读实证分离，防选样偏差；所有数字、研究区与结论均以可核验材料为准。
- **初稿去 AI 味**：内置 5 条经两轮实测验证的正向约束（禁翻案腔、克制结论提示冒号、术语段内一致、去翻译腔壳子与口语起手式、非层级长句少用分号），并保留学术体裁豁免（文献串联分号、省名/指标顿号并列、序数小标题等）。重要投稿稿件完稿后可联动 `lieflat-less-ai-tone` 做脚本复测。
- **双模纯黑白排版**：
  - 共通铁律：A4（`21.0 × 29.7 cm`）、宋体小四正文、黑体标题、西文与数字 `Times New Roman`、无中文—西文手动半角空格；全篇文字与边框纯黑（`#000000`），禁用彩色标题、装饰线与底纹框；图内无主标题，表格采用纯黑三线表。
  - **文字稿模式**：直入主题，不强加摘要、关键词、英文摘要与期刊参考文献等投稿要素。
  - **通用中文学术论文模式**：参照《地理学报》等中文核心期刊通用体例（不绑定单一刊物），含无框纯白底摘要/关键词、纯黑层级编号与 `GB/T 7714-2015` 参考文献。

## 使用方式

### 1. 作为 Agent Skill 安装

将本仓库克隆到你的 skills 目录（例如 `~/.agents/skills/zjj-academic-writing`）：

```bash
git clone https://github.com/z1lyA/zjj-academic-writing.git
```

在对话中触发 `/zjj-academic-writing`，或直接提出“按我的写作范式写”“用 `zjj-academic-writing` 出 Word”等需求即可自动加载 [SKILL.md](./SKILL.md)。

### 2. 运行 Word 自动审计脚本

生成 `.docx` 后执行：

```bash
python scripts/audit_docx.py <目标文件.docx>
```

脚本自动检查以下 4 项：
1. 页面尺寸是否为标准 A4（`21.0 × 29.7 cm`）；
2. 正文是否残留 `$`、`**` 等 Markdown / LaTeX 符号；
3. 是否存在中文与英文/数字之间的多余手动空格；
4. 正文与表格内的 `[n]` 引用是否均为上标，以及与文末参考文献数量是否一致。

## 环境依赖

- Python 3
- 写作与绘图按需使用：`python-docx`、`matplotlib`
- `scripts/audit_docx.py` 仅依赖 Python 标准库（`sys`、`re`、`zipfile`、`xml.etree.ElementTree`）
