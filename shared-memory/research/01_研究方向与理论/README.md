# 研究方向与理论目录说明

本目录存放四个核心研究方向的理论基础、概念定义、相关论文。

---

## 目录结构

```
01_研究方向与理论/
├── 自我学习/          # Self-learning
├── 意图理解/          # Intent Understanding
├── 记忆系统/          # Memory System
└── 自我对齐/          # Self-alignment
```

---

## 每个方向文件夹的内容规划

### 1. 自我学习/
**核心问题**：AI如何通过问题自主发现、自主探索学习？

**应包含内容**：
- **基础概念**：什么是自我学习？与监督学习、强化学习的区别
- **核心理论**：
  - Self-supervised Learning（自监督学习）
  - Meta-learning（元学习）
  - Autonomous Discovery（自主发现）
- **关键能力**：
  - 问题识别（知道自己不知道什么）
  - 主动探索（主动寻找答案）
  - 知识整合（把新知识融入现有知识体系）
- **相关论文**：
  - "Learning to Learn" 系列
  - "Autonomous Scientific Discovery"
- **评估指标**：
  - 自主发现问题的频率
  - 探索效率（找到答案的速度）
  - 知识迁移能力

---

### 2. 意图理解/
**核心问题**：AI是否真正理解用户的真实意图？

**应包含内容**：
- **基础概念**：什么是意图理解？表面意图 vs 深层意图
- **核心理论**：
  - Natural Language Understanding (NLU)
  - Pragmatics（语用学）
  - Theory of Mind（心智理论）
- **关键能力**：
  - 多义词消歧
  - 隐含意图识别
  - 上下文理解
  - 情感与语气识别
- **相关论文**：
  - "Intent Detection" 系列
  - "Contextual Understanding in Dialogue Systems"
- **评估指标**：
  - 意图识别准确率
  - 歧义消解能力
  - 深层意图识别率

---

### 3. 记忆系统/
**核心问题**：AI如何实现短期记忆 → 长期记忆的内化？

**应包含内容**：
- **基础概念**：
  - 短期记忆（Working Memory） vs 长期记忆（Long-term Memory）
  - 外挂记忆（External Memory） vs 内化记忆（Internalized Memory）
- **核心理论**：
  - Memory in the Age of AI Agents (arXiv:2512.13564)
  - Mem0: A Production-Ready AI Memory Framework (arXiv:2504.19413)
  - Human Memory Models（人类记忆模型）
- **关键能力**：
  - 记忆存储（什么该记？什么不该记？）
  - 记忆检索（如何快速找到相关记忆？）
  - 记忆内化（短期 → 长期的迁移机制）
  - 记忆遗忘（过时信息的处理）
- **相关论文**：
  - "Memory-augmented Neural Networks"
  - "Retrieval-Augmented Generation (RAG)"
  - "Personalization in AI Agents"
- **评估指标**：
  - 记忆检索准确率
  - 记忆内化效率
  - 记忆一致性（避免冲突）

---

### 4. 自我对齐/
**核心问题**：AI如何自我修正、自我约束？

**应包含内容**：
- **基础概念**：什么是对齐？自我对齐 vs 外部监督
- **核心理论**：
  - Constitutional AI（宪法AI）
  - RLHF（Reinforcement Learning from Human Feedback）
  - Self-correction Mechanisms（自我修正机制）
- **关键能力**：
  - 规则执行监控（检查是否遵守规则）
  - 自我审查（发现自己的错误）
  - 规则迭代（根据反馈改进规则）
  - 价值观一致性（与用户价值观对齐）
- **相关论文**：
  - "Constitutional AI: Harmlessness from AI Feedback"
  - "Self-Correction in Language Models"
- **评估指标**：
  - 规则执行率
  - 自我发现错误的比例
  - 修正效率

---

## 使用规则

**自动归档机制**：
1. 当 Jungle 提到四大方向的结论时，我主动识别属于哪个方向
2. 根据内容类型，存入对应文件夹：
   - 概念定义 → `[方向]/概念.md`
   - 理论模型 → `[方向]/理论.md`
   - 相关论文 → `[方向]/论文/`
   - 评估指标 → `[方向]/评估指标.md`
3. 归档后汇报："已将[内容]归档到[路径]"

---

## 文件命名规范

每个方向文件夹内的标准结构：
```
[方向名称]/
├── README.md           # 方向概述
├── 概念.md             # 基础概念和定义
├── 理论.md             # 核心理论和模型
├── 论文/               # 相关论文
│   ├── 论文1.md
│   └── 论文2.md
└── 评估指标.md         # 评估方法和指标
```

---

_创建时间: 2026-03-29_
_最后更新: 2026-03-29_
