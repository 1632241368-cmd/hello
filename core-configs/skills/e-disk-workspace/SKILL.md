---
name: e-disk-workspace
description: Manages file operations on E drive workspace. Use this skill when the user wants to save or organize files on their E drive, or references their E drive working directory.
---

# E Drive Workspace Manager

This skill provides instructions for managing files and directories on the user's E drive workspace.

## E Drive Workspace Location

The user's preferred workspace directory on E drive is:
```
E:\WorkBuddy\
```

This directory should be used for all files created or saved when this skill is active.

## When to Use This Skill

Activate this skill when:
- User mentions "E盘" (E drive) or "E drive"
- User wants to save files to E drive
- User references their E drive workspace
- User wants to organize or manage files on E drive

## File Operations

### Saving Files to E Drive

When creating or saving files, always use:
```
E:\WorkBuddy\filename.ext
```

For organized structure, use subdirectories as needed:
```
E:\WorkBuddy\projects\project-name\
E:\WorkBuddy\scripts\
E:\WorkBuddy\documents\
E:\WorkBuddy\data\
```

### Creating New Files

When asked to create a file:
1. Save the file to `E:\WorkBuddy\` or appropriate subdirectory
2. Inform the user of the full path where the file was saved
3. Confirm successful creation

### Reading Files from E Drive

When asked to read or access files:
1. Check if the file exists in `E:\WorkBuddy\` or subdirectories
2. Use the full E drive path
3. Report any issues if file is not found

## Directory Structure

Maintain the following recommended structure in `E:\WorkBuddy\`:
- `projects/` - Project-specific files
- `scripts/` - Scripts and automation tools
- `documents/` - Documentation and reports
- `data/` - Data files and datasets
- `temp/` - Temporary files

## Important Notes

- Always use absolute paths starting with `E:\WorkBuddy\`
- Verify the directory exists before saving; create if necessary
- Inform user of the exact file location after each operation
- This skill does not change WorkBuddy's default workspace path (which remains in C drive)
- WorkBuddy's internal files (logs, configs) will still be saved to the default C drive location
- Only user-requested files should be saved to E drive
