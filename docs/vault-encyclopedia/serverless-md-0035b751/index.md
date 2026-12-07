---
title: "Serverless"
description: "Serverless（无服务器架构）是一种云计算执行模型，开发者无需管理服务器，只需编写函数代码，由云平台自动管理扩缩容和资源分配。"
---

# Serverless

Serverless（无服务器架构）是一种云计算执行模型，开发者无需管理服务器，只需编写函数代码，由云平台自动管理扩缩容和资源分配。

## 核心特征

| 特征 | 说明 |
|:---|:---|
| **按需执行** | 函数只在被触发时运行，空闲时不计费 |
| **自动扩缩** | 平台根据请求量自动伸缩实例 |
| **无状态** | 每次调用独立，状态存外部存储 |
| **事件驱动** | 通过 HTTP/消息队列/定时器触发 |

## 主流产品

- AWS Lambda / Azure Functions / Google Cloud Functions
- Cloudflare Workers（边缘计算）
- Vercel Serverless Functions / Netlify Functions

## 适用边界

**适合**：API 端点、定时任务、事件处理、Webhook
**不适合**：长连接、有状态服务、冷启动敏感场景

## 相关笔记

- [Netlify](../netlify-md-5422b89a/)
- <span class="uw-unresolved" data-target="Vercel" title="未解析的双链目标：Vercel">Vercel</span>
- CloudFlare

## 关联
- <span class="uw-unresolved" data-target="Serverless计算" title="未解析的双链目标：Serverless计算">Serverless计算</span>

---

## 调用示例
**·自动整理·** 由本词条已有内容整理，**非独立工作案例**，使用前请核对事实。
> **对照定义**：--- title: "Serverless" created: 2026-06-30 updated: 2026-09-30 tags: - "维度/架构" - "类型/概念" - "项目/uWise" - "来源/项目" source: "01-BRAIN"
> **再对照下方边界约束**，尤其「不适用」与「风险提示」，判断当前情形是否落在适用范围内。

## 边界约束
**·自动整理·** 由本词条已有内容整理，不新增事实。
- **适用范围**：见上文定义与关键要点所述的场景
- **不适用**：不替代该领域专业判断；当前情形不满足上文定义/前提时不适用
- **前置条件**：先确认上文定义与要点成立，所用信息来自可核实的一手材料
- **风险提示**：本条为结构化整理，记忆转述可能偏差；原始来源标注为「01-BRAIN」；关键决策请回查一手来源

---

<details>
<summary>来源与口径</summary>

- 来源：个人知识库（每周同步，未逐条事实核验）
- 来源标识：`e-0035b75139c6`（稳定 ID，不暴露私库路径）
- 状态：draft · 分类：02-AI-Architecture
- 未解析双链：2 条（已保留目标标记）
- 本页由每周同步自动生成；内容来自个人笔记，未经逐条事实核验。

</details>
