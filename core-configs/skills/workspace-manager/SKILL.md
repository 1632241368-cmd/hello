---
name: workspace-manager
description: This skill should be used when the user says 'save to workspace' or 'save to working directory'. It manages file output to task-specific directories under D:\桌面\文件\自学\项目文件\WorkBuddy\workplace.
---

# Workspace Manager Skill

## Purpose

Manage file outputs for WorkBuddy tasks. When user says "save to workspace" or "save to working directory", all generated files must be saved to task-specific directories under the base workspace path.

## Base Workspace Path

```
D:\桌面\文件\自学\项目文件\WorkBuddy\workplace
```

## Rules

### Rule 1: Detect Task Name

When user says "save to workspace", identify the current task name from context:
- Current conversation topic
- User's explicit task name
- File/content being processed

Common task names:
- 持仓分析与优化
- 财报分析
- 学习投资
- 内存清理
- 公众号价值投资文章写作

### Rule 2: Create Task Directory (First Time)

If this is the first time saving for this task:
1. Create folder: `{BASE_WORKSPACE}\{task_name}`
2. Create subfolder with date: `{BASE_WORKSPACE}\{task_name}\YYYY-MM-DD`
3. Save all files to this dated folder

### Rule 3: Use Existing Directory (Subsequent)

If task directory already exists:
1. Find the task folder: `{BASE_WORKSPACE}\{task_name}`
2. Use today's dated subfolder, or create new one
3. Save files there

### Rule 4: File Naming

Name files according to task requirements:
- Include task name
- Include date
- Include version if multiple runs

Example:
- `持仓汇总_2026-03-26.xlsx`
- `财报分析_2026-03-26.pdf`
- `投资学习笔记_2026-03-26.md`

## Workflow

```python
from scripts.workspace_manager import get_task_workspace, save_file_to_workspace

# Get or create workspace for current task
task_name = "持仓分析与优化"  # Detect from context
workspace = get_task_workspace(task_name)

# Save files
save_file_to_workspace(task_name, "output.xlsx", excel_content)
save_file_to_workspace(task_name, "chart.png", chart_bytes)
```

## Directory Structure

```
D:\桌面\文件\自学\项目文件\WorkBuddy\workplace\
├── 持仓分析与优化\
│   └── 2026-03-26\
│       ├── 持仓汇总_2026-03-26.xlsx
│       └── 持仓分析图表_2026-03-26.png
├── 财报分析\
│   └── 2026-03-26\
│       ├── 财报数据_2026-03-26.xlsx
│       └── 分析报告_2026-03-26.pdf
└── 学习投资\
    └── 2026-03-26\
        └── 学习笔记_2026-03-26.md
```

## Trigger Phrases

- "保存到工作目录"
- "save to workspace"
- "保存到workspace"
- "放到工作目录"
- "保存结果"

## Example Usage

User: "分析我的持仓，保存到工作目录"

Response:
1. Detect task: "持仓分析与优化"
2. Create folder: `workplace\持仓分析与优化\2026-03-26\`
3. Generate reports
4. Save to that folder
