---
title: "🧠 uWise 知识百科"
description: "结构化知识词条系统 | 从 01-BRAIN 思维层提炼的机器可读知识库"
---

# 🧠 uWise 知识百科

> 结构化知识词条系统 | 从 01-BRAIN 思维层提炼的机器可读知识库
> **最后更新**: 2026-12-02 | **总量**: 1,872 篇 | **状态**: Phase 4 内容质量修复中

> ✅ **2026-12-01 全面优化**：修复 API 路径（原加载 0 词条）、图谱实时化、frontmatter 全量规范化、正文污染清洗、索引按实测重建。
> 权威数字来源：`python3 scripts/uWise_stats.py`（`--json` 输出机器可读）。所有文档数字均以它为准。

## 项目状态

| Phase | 状态 | 产出 |
|-------|------|------|
| Phase 0: 框架搭建 | ✅ | 分类体系、规范、索引 |
| Phase 1: 骨架生成 | ✅ | 词条骨架（从 01-BRAIN 提取）|
| Phase 2: 质量精修 | ✅ | 要点/概念填充、交叉链接 |
| Phase 3: 产品化 | ✅ | 知识图谱 + REST API |
| Phase 4: 内容质量修复 | 🔄 | 模板填充重写、断链词条补建 |

## 目录结构

```
23-uWise/
├── README.md                       ← 本文件
├── 项目总览.md / 知识分类体系.md      ← 项目文档
├── 词条标准化规范.md / uWise-保真度审计指南.md
├── 词条质量分析报告.md
├── ∑ uWise全量词条索引.md            ← 索引总入口（按 source_type 分组）
├── ∑ uWise-{类型}.md                 ← 自动生成的子索引
├── ∑ uWise-断链待建词条.md           ← 33 个断链目标及引用次数
│
├── 词条/                            ← 1,872 篇知识词条
│
├── Scaffolding/
│   └── uWise-Scaffolding-Spec.md     ← 脚手架规范
│
└── scripts/
    ├── api_server.py                ← REST API（8 端点，零依赖）
    ├── API文档.md                   ← API 文档
    ├── knowledge_graph.html/.svg/.json  ← 知识图谱（实时重生成）
    ├── uWise_stats.py               ← ★ 统计单一来源
    ├── uWise_normalize.py           ← ★ FM 规范化（status/category/source_type）
    ├── uWise_content_fix.py         ← ★ 正文污染清洗（带 dry-run）
    ├── uWise_rebuild_index.py       ← ★ 索引重建 + 断链清单
    ├── regenerate_graph.py          ← ★ 图谱重生成（幂等）
    └── legacy/                      ← Phase 1-2 历史脚本（batch_generate / enrich_*）
```

## 分类分布（实测）

| 分类代码 | 中文名 | 词条数 | 占比 |
|----------|--------|-------:|-----:|
| 06-Cognitive-Psychology | 认知心理 | 1,163 | 62.2% |
| 01-Finance-Investment | 金融投研 | 163 | 8.7% |
| 07-Biology-Health | 生物健康 | 148 | 7.9% |
| 02-AI-Architecture | AI架构 | 143 | 7.7% |
| 00-General | 通用 | 74 | 4.0% |
| 04-Business-Management | 商业管理 | 62 | 3.3% |
| 05-Philosophy-Ethics | 哲学伦理 | 44 | 2.4% |
| 03-History-Society | 历史社科 | 44 | 2.4% |
| 08-Arts-Culture | 艺术文化 | 28 | 1.5% |

## 快速使用

```bash
# 统计（权威数字）
python3 scripts/uWise_stats.py --json

# 启动 API（注意脚本在 scripts/ 下）
python3 scripts/api_server.py --port 8900
curl "http://localhost:8900/api/health"
curl "http://localhost:8900/api/search?q=投资"
curl "http://localhost:8900/api/entries/安全边际"

# 重生成图谱（词条变更后运行）
python3 scripts/regenerate_graph.py

# 质量修复（先 dry-run）
python3 scripts/uWise_content_fix.py --dry-run
python3 scripts/uWise_rebuild_index.py --dry-run
```

浏览器打开 `scripts/knowledge_graph.html` 查看交互式图谱。

## 质量指标（2026-12-01 实测）

| 指标 | 值 | 说明 |
|------|-----|------|
| Frontmatter 完整率 | 100%（1,872/1,872）| title/created/tags/category/status/source_type/source |
| status 规范率 | 100% | published 1,452 · draft 417 · archived 3 |
| category 规范率 | 100% | 9 个标准代码，无脏值 |
| 交叉链接 ≥2 | 1,316 篇（70.3%）| 平均 2.9 链接/篇 |
| 调用示例 / 边界约束 | 1,872 / 1,872 | 调用示例类**机器元模板已清零**；1,742 篇为**自动从本词条内容结构化整理**（`·自动整理·`），非人工独立案例，仍需精修 |
| Agent 元数据残留 | 0 ✅ | 原 113 篇已清理 |
| 重复 title | 0 ✅ | 3 组已归档存根处理 |
| 全库断链 | 0 引用 / 0 目标 | 清单 → [∑ uWise-断链待建词条](../uwise-md-b442b46b/) |
| 待补全词条 | 无定义 44 + 自动整理待精修 1,742 | 队列 → [∑ uWise-待补全词条](../uwise-md-f241ac09/) |

---
**相关笔记**：[∑ uWise全量词条索引](../uwise-md-08d1bcd4/) [项目总览](../md-64adb8a1/) [uWise-保真度审计指南](../uwise-d3f00d53/) [词条质量分析报告](../uwise-084b9e32/)

---

<details>
<summary>来源与口径</summary>

- 来源：个人知识库（每周同步，未逐条事实核验）
- 来源标识：`e-8ec9a00bfd09`（稳定 ID，不暴露私库路径）
- 状态：unreviewed · 分类：uncategorized
- 未解析双链：0 条（已保留目标标记）
- 本页由每周同步自动生成；内容来自个人笔记，未经逐条事实核验。

</details>
