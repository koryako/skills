# OpenCode Skills 技能集合

<p align="center">
  <img src="https://img.shields.io/badge/Skills-5-green" alt="Skills Count">
  <img src="https://img.shields.io/badge/Platform-OpenCode%20%2F%20Claude%20Code-blue" alt="Platform">
  <img src="https://img.shields.io/badge/License-MIT-orange" alt="License">
</p>

> 这是一个专为 OpenCode 和 Claude Code 设计的技能集合，提供电商、办公、开发方法论等多种能力。

## 📦 Skills 列表

| # | Skill 名称 | 功能描述 | 适用场景 |
|---|------------|----------|----------|
| 1 | [amazon-product-collector](#1-amazon-product-collector-亚马逊商品数据采集) | 亚马逊美国站商品数据采集 | 电商选品、市场调研 |
| 2 | [bmad-method-practice](#2-bmad-method-practice-ai驱动开发方法论) | BMAD-METHOD AI驱动开发方法论 | 项目管理、团队协作 |
| 3 | [feishutable](#5-feishutable-飞书多维表格) | 飞书多维表格操作技能 | 办公自动化 |


---

## 技能详细介绍

### 1. amazon-product-collector (亚马逊商品数据采集)

**功能描述**：
亚马逊美国商品数据采集工具。通过关键词搜索商品、通过ASIN获取商品详情、获取任务产品列表，支持顺序执行三个采集步骤，最终自动保存为JSON格式数据。

**触发场景**：
- ✅ 用户要求采集亚马逊商品数据
- ✅ 用户要求获取亚马逊产品信息
- ✅ 用户要求通过关键词搜索亚马逊商品
- ✅ 用户要求通过ASIN查询亚马逊商品
- ✅ 用户要求导出亚马逊商品数据

**前置条件**：
```bash
pip install oneliai
```

**核心功能**：
| 功能 | 说明 |
|------|------|
| 关键词搜索 | 通过关键词搜索商品ASIN |
| ASIN查询 | 通过ASIN获取商品详情 |
| 数据导出 | 支持JSON/CSV/Excel格式 |

---

### 2. bmad-method-practice (AI驱动开发方法论)

**功能描述**：
BMAD-METHOD (Breakthrough Method of Agile AI-Driven Development) AI 驱动开发方法论实践指南。将多代理（Multi-Agent）与工程化"门禁/工件/度量"结合的研发方法论。

**触发场景**：
- ✅ 用户提到 "BMAD"、"多智能体开发"、"AI团队协作"、"敏捷AI开发"
- ✅ 需要将开发流程标准化、工件化、可度量
- ✅ 需要建立"计划-实现-验证-交付"闭环
- ✅ 需要从"AI编程助手"模式升级为"AI开发团队"模式

**核心概念**：

| 角色 | 职责 | 输出工件 |
|------|------|----------|
| Owner/Tech Lead | 目标定义、方案把关、门禁规则与风险控制 | 需求文档、架构决策 |
| Specialist Agents | 搜索/分析/生成/测试等专长任务 | 补丁、代码、测试用例 |
| Reviewer/QA | 代码与工件审核、测试与验收 | 审核报告、验收清单 |

**标准作业流程**：
1. **输入与建模** - 收集需求、语义解构
2. **方案与计划** - 输出架构、生成里程碑
3. **执行与工件产出** - 补丁为单元、配套测试
4. **联调与验证** - 五类测试闭环
5. **上线与复盘** - 灰度发布、监控指标

---



### 3. feishutable (飞书多维表格)

**功能描述**：
飞书多维表格（Bitable）操作技能。支持创建表格、管理字段（增删改查）、管理记录（增删改查、检索）等完整的多维表格操作能力。

**触发场景**：
- ✅ 用户提到飞书多维表格
- ✅ bitable
- ✅ 表格操作
- ✅ 字段管理
- ✅ 记录管理
- ✅ 增删改查

**功能模块**：

| 模块 | 功能 |
|------|------|
| 表格管理 | 获取表格列表、创建表格、删除表格 |
| 字段管理 | 获取字段列表、创建字段、更新字段、删除字段 |
| 记录管理 | 获取记录列表、创建记录、更新记录、删除记录 |
| 记录检索 | 高级查询、过滤条件、排序 |

**支持字段类型**：
- 📝 多行文本 (Text)
- 🔢 数字 (Number)
- ☑️ 单选 (SingleSelect)
- ☑️ 多选 (MultiSelect)
- 📅 日期时间 (DateTime)
- 🔗 超链接 (Url)
- 👤 人员 (User)
- 📎 附件 (Attachment)
- 📐 公式 (Formula)

---

## 🚀 快速开始

### 安装 Skills

这些 Skills 已预装在 OpenCode/Claude Code 环境中，可直接使用。

### 使用方式

在 OpenCode 或 Claude Code 中，直接描述您的需求即可触发对应的 Skill：

```
# 亚马逊数据采集
"帮我搜索蓝牙耳机相关的亚马逊商品"

# BMAD方法论
"用BMAD方法论来管理这个项目"

# 飞书表格
"在飞书表格中创建一条订单记录"
```

---

## 📁 项目结构

```
C:/skills/
├── amazon-product-collector/     # 亚马逊商品采集
│   ├── SKILL.md
│   ├── references/
│   └── scripts/
├── bmad-method-practice/       # BMAD开发方法论
│   ├── SKILL.md
│   └── references/
└── feishutable/               # 飞书表格
    ├── SKILL.md
    └── references/

```

---

## 📋 版本信息

| Skill | 版本 | 更新日期 |
|-------|------|----------|
| amazon-product-collector | 1.0 | 2024-02-26 |
| bmad-method-practice | 1.0 | 2024-02-22 |
| feishutable | 1.0 | 2024-02-24 |



---

## 📄 License

MIT License

---

<p align="center">
  Made with ❤️ for OpenCode & Claude Code
</p>
