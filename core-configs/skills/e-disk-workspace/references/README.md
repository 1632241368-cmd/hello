# E Drive Workspace Usage Guide

## What This Skill Does

When this skill is active, I will:
- Save all user-requested files to `E:\WorkBuddy\` instead of the default C drive location
- Read files from `E:\WorkBuddy\` when requested
- Organize files into logical subdirectories within the E drive workspace

## What This Skill Does NOT Do

- It does NOT change WorkBuddy's default workspace path (which remains `c:\Users\Administrator\WorkBuddy\20260325185455\`)
- WorkBuddy's internal files (logs, `.workbuddy` folder, etc.) will still be saved to C drive
- Only files YOU explicitly ask me to create will be saved to E drive

## How to Use

1. **Load this skill** at the start of a conversation:
   - Say "使用 e-disk-workspace skill" or "激活E盘工作空间"
   
2. **Then request file operations as normal**:
   - "创建一个Python脚本"
   - "生成一个分析报告"
   - "保存这个图表"

3. **Files will automatically be saved to E drive**:
   - Script: `E:\WorkBuddy\scripts\script.py`
   - Report: `E:\WorkBuddy\documents\report.md`
   - Chart: `E:\WorkBuddy\output\chart.png`

## Directory Structure

```
E:\WorkBuddy\
├── projects/      # Project files
├── scripts/       # Scripts and tools
├── documents/     # Reports and docs
├── data/          # Data files
├── output/        # Generated outputs
└── temp/          # Temporary files
```

## Notes

- The `E:\WorkBuddy\` directory will be created automatically if it doesn't exist
- You can specify custom subdirectories if needed
- Always check the full file path I report after saving
