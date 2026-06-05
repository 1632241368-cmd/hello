# 共享记忆库说明

> **目的**：让所有WorkBuddy实例共享相同的工作记忆，实现真正的"分布式记忆"

---

## 📁 目录结构

```
shared-memory/
├── MEMORY.md                    ← 长期工作记忆（重要结论、项目约定）
├── daily-logs/                  ← 每日工作日志
│   ├── 2026-03-29.md
│   └── 2026-03-30.md
├── research/                    ← 研究素材
│   ├── 问题案例.md             ← 所有问题案例库
│   └── 01_研究方向与理论/      ← 理论文档
└── experience/                  ← 经验总结
    └── WorkBuddy_经验规则固化版.md
```

---

## 🔄 如何同步记忆到本地

### 方法1：自动同步（推荐）

**前提**：已配置Git同步机制（见仓库根目录README）

**步骤**：
```bash
# 1. 拉取最新记忆
cd workbuddy-configure
git pull

# 2. 复制到本地工作记忆目录
cp -r shared-memory/MEMORY.md C:\Users\[用户名]\.workbuddy\memory\
cp -r shared-memory/daily-logs/* C:\Users\[用户名]\.workbuddy\memory\
```

**效果**：本地WorkBuddy获得所有历史记忆

---

### 方法2：选择性同步

**适合**：只想同步部分记忆，不想全部覆盖

**步骤**：
```bash
# 1. 只同步问题案例库（用于触发规则固化）
cp shared-memory/research/问题案例.md [你的工作区]/.workbuddy/memory/

# 2. 只同步理论文档（用于理解研究方向）
cp -r shared-memory/research/01_研究方向与理论 [你的工作区]/
```

---

### 方法3：首次完整迁移

**适合**：新电脑首次配置

**步骤**：
```bash
# 1. 克隆仓库
git clone https://gitee.com/Jungle1024/workbuddy-configure.git

# 2. 复制系统配置
cp core-configs/SOUL.md C:\Users\[用户名]\.workbuddy\
cp core-configs/USER.md C:\Users\[用户名]\.workbuddy\
cp core-configs/IDENTITY.md C:\Users\[用户名]\.workbuddy\

# 3. 复制共享记忆
mkdir C:\Users\[用户名]\.workbuddy\memory
cp shared-memory/MEMORY.md C:\Users\[用户名]\.workbuddy\memory\
cp -r shared-memory/daily-logs C:\Users\[用户名]\.workbuddy\memory\

# 4. 重启WorkBuddy
```

---

## 📝 如何更新共享记忆

### 自动更新机制

**触发**：每次记录重要问题或发现后

**流程**：
```
发现问题 → 记录到本地 → 自动复制到shared-memory/ → git push
```

**已固化到SOUL.md**：第208-223行（配置自动同步规则）

---

### 手动更新

**适合**：批量整理历史记忆

**步骤**：
```bash
# 1. 复制本地记忆到共享目录
cp C:\Users\[用户名]\.workbuddy\memory\MEMORY.md shared-memory/
cp C:\Users\[用户名]\.workbuddy\memory\2026-*.md shared-memory/daily-logs/

# 2. 提交并推送
git add shared-memory/
git commit -m "memory: 更新工作记忆"
git push
```

---

## ⚠️ 注意事项

### 隐私保护

**不要同步到共享记忆的内容**：
- ❌ 持仓金额、账户密码等敏感信息
- ❌ 个人隐私数据
- ❌ 临时调试信息

**可以同步的内容**：
- ✅ 问题描述、解决方案、经验规则
- ✅ 研究进展、理论观点
- ✅ 工作流程、项目约定

---

### 冲突处理

**场景**：多个WorkBuddy实例同时更新记忆

**解决**：
```bash
# 拉取远程最新版本
git pull

# 如有冲突，手动合并后提交
git add shared-memory/
git commit -m "memory: 解决合并冲突"
git push
```

---

## 🎯 使用场景

### 场景1：新电脑快速上手

**问题**：新电脑的WorkBuddy什么都不知道

**解决**：
```bash
git pull
cp -r shared-memory/MEMORY.md C:\Users\[用户名]\.workbuddy\memory\
```

**效果**：新WorkBuddy立即知道之前做了什么、有什么规则

---

### 场景2：多电脑协作

**问题**：办公室电脑和家里电脑记忆不同步

**解决**：
```bash
# 办公室电脑下班前
git add shared-memory/
git commit -m "memory: 今日工作记录"
git push

# 家里电脑上班前
git pull
cp -r shared-memory/MEMORY.md C:\Users\[用户名]\.workbuddy\memory\
```

**效果**：无缝切换工作环境

---

### 场景3：规则共享

**问题**：WorkBuddy A发现问题并固化规则，WorkBuddy B不知道

**解决**：
```bash
# WorkBuddy A 自动执行：
发现问题 → 固化到SOUL.md → push到Git

# WorkBuddy B 定期执行：
git pull → 获得最新规则
```

**效果**：实现"分布式学习"

---

## 🔧 高级配置

### 自动同步脚本

**位置**：`scripts/sync-memory.sh`（待创建）

**功能**：
- 自动检测本地记忆更新
- 自动复制到shared-memory/
- 自动git commit & push

**使用**：
```bash
# 添加到定时任务
*/30 * * * * /path/to/sync-memory.sh
```

---

### 记忆过滤规则

**位置**：`.gitignore`（待配置）

**示例**：
```
# 不同步敏感信息
shared-memory/sensitive/
shared-memory/*-private.md

# 不同步临时文件
shared-memory/daily-logs/temp-*.md
```

---

## 📊 当前记忆统计

| 类型 | 数量 | 最后更新 |
|------|------|----------|
| 问题案例 | 42个 | 2026-03-30 |
| 理论文档 | 10个 | 2026-03-30 |
| 经验规则 | 12条 | 2026-03-30 |
| 每日日志 | 2天 | 2026-03-30 |

---

## 🚀 下一步

- [ ] 创建自动同步脚本
- [ ] 配置.gitignore过滤隐私信息
- [ ] 在SOUL.md中固化记忆读取机制
- [ ] 测试多实例同步效果

---

_最后更新：2026-03-30_
