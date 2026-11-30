# uWise 修改点总结报告

> 记录周期：2026-11-28 → 2026-11-30 · 全部结论来自实际代码与线上验收，未做事实核验或浏览器性能实测。

## 一、发布治理与安全

| 修改 | 结果 |
|---|---|
| 新增 `scripts/publish_governance.py` | PyYAML 标准解析、15 字段 Schema、白名单门禁（reviewed + public + publish）、可扩展脱敏、稳定 source_id、shadow 输出 |
| 新增影子报告工作流 | 每周一 04:30 UTC + 手动；产物 artifact；实测运行成功 |
| 影子审核结论 | 1891 篇中 **0 篇**满足白名单，全部阻断；未伪造审核状态 |
| 公开页面隐私清理 | 移除 `02-BUILD/23-uWise`、`obsidian-vault` 等私库路径；线上扫描 **0 命中** |
| 索引字段 | `skills` → `entries`；移除 `source_path`，改为 `source_id` |

## 二、内容质量与知识关系

| 修改 | 结果 |
|---|---|
| 未解析双链语义保留 | 从纯文本改为带目标标记的 `<span class="uw-unresolved">` |
| 高置信度双链修复 | 按「别名唯一匹配」与「`《书名》-作者` 归一后标题唯一匹配」自动修复 **32 个目标 / 129 处引用**；剩余 **3586 处 / 980 目标** |
| 不做模糊映射 | 「心流」「长期主义」「元认知」等存在多个候选，保留为未解析，不硬连 |
| 状态与分类归一 | 未标注 → `unreviewed`；分类缺失按 source/标签推导或 `uncategorized` |
| 质量仪表盘 | active 1485 / draft 172 / unreviewed 226 / stub 3；精选池 355 篇（active/published + synced + 0 断链） |
| 新增报告页 | 未解析双链报告、双链修复报告、审核结论、质量仪表盘 |

## 三、应用与发现

| 修改 | 结果 |
|---|---|
| Knowledge Explorer | 静态检索中心：标题/别名/摘要/标签搜索，分类/状态/质量筛选，20 条分页、高亮、Ctrl+K、URL 参数分享 |
| 静态搜索索引 | `uwise-search-index.json`，1.3 MB，无后端依赖 |
| 真实浏览器实测 | 初始 1891 条 / 95 页；`PDCA` → 2 条并高亮；筛 active → 1485 条；翻页带 `page=2`；分享 URL `?q=心流` → 10 条 |
| 首页 | 更新为 v3 知识中枢，新增私库词条库入口 |

## 四、工程与体验

| 修改 | 结果 |
|---|---|
| CI 硬门禁 | 部署前执行 black / flake8 / mypy / pytest / `mkdocs build --strict`，全部通过才发布 |
| Service Worker | 双 fetch 监听合并为单一处理器，限定 `/uWise/`，导航 network-first |
| manifest | 修正 start_url/scope，移除不存在的图标声明 |
| JavaScript | 假进度条删除；8 处 `DOMContentLoaded` 改为兼容 Material `document$` 的 `onPageInit` |
| CSS | 定义 `--uwise-radius`；新增未解析双链样式 |
| SEO | canonical + OG / Twitter 元信息 |

## 五、每周自动化

- `sync-uwise-vault.yml`：每周一 03:47 UTC 拉取私库词条并生成页面。
- 同步后自动重建 Explorer 搜索索引、质量仪表盘与各类报告。
- `governance-report.yml`：每周一 04:30 UTC 输出影子治理报告。
- 两条工作流均幂等：内容无变化不提交、不触发部署。
- 加密 secret `VAULT_SYNC_PAT` 已配置；手动触发实测成功。

## 六、验收记录

- 本地：black ✅ / flake8 0 错误 / mypy Success / pytest **17 passed** / mkdocs strict ✅
- 线上：词条页、目录、Explorer、质量仪表盘、各报告页均 200；私库路径 0 命中
- 工作流：test / deploy / governance 均 success

## 七、明确未完成

1. **事实核验**：词条内容正确性、出处可靠性未逐篇核对。
2. **人工发布准入**：白名单尚未在私库源文件中设置，影子报告仍为 0 可发布；现有页面保持公开，未无声下架。
3. **浏览器性能实测**：未跑 Lighthouse / PageSpeed，无 INP/LCP/CLS 实测数据。
4. **Knowledge Explorer 之外的深层应用**：学习路径、专题知识包、AI 问答尚未实施。
5. **模糊断链**：约 3586 处引用保留标记，需人工判断或建目标词条后再连接。
