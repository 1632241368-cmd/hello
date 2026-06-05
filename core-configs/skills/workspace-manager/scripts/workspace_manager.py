# -*- coding: utf-8 -*-
"""
工作目录管理器
管理WorkBuddy任务的文件输出目录
"""

import os
from datetime import datetime
from pathlib import Path

# 基础工作目录
BASE_WORKSPACE = r"D:\桌面\文件\自学\项目文件\WorkBuddy\workplace"

# 已知的任务名称映射（可以从WorkBuddy任务列表获取）
KNOWN_TASKS = [
    "持仓分析与优化",
    "财报分析",
    "学习投资",
    "内存清理",
    "公众号价值投资文章写作"
]


def get_task_workspace(task_name, create_if_not_exists=True):
    """
    获取或创建任务的工作目录
    
    Args:
        task_name: 任务名称
        create_if_not_exists: 如果不存在是否创建
    
    Returns:
        任务工作目录路径（包含日期子目录）
    """
    # 清理任务名称（去除非法字符）
    safe_task_name = "".join(c for c in task_name if c.isalnum() or c in " _-").strip()
    
    # 任务主目录
    task_dir = os.path.join(BASE_WORKSPACE, safe_task_name)
    
    # 日期子目录
    today = datetime.now().strftime('%Y-%m-%d')
    dated_dir = os.path.join(task_dir, today)
    
    if create_if_not_exists:
        os.makedirs(dated_dir, exist_ok=True)
    
    return dated_dir


def save_file_to_workspace(task_name, filename, content, subfolder=None):
    """
    保存文件到任务工作目录
    
    Args:
        task_name: 任务名称
        filename: 文件名
        content: 文件内容（字符串或字节）
        subfolder: 可选的子文件夹
    
    Returns:
        保存的文件路径
    """
    # 获取工作目录
    workspace = get_task_workspace(task_name)
    
    # 如果有子文件夹
    if subfolder:
        workspace = os.path.join(workspace, subfolder)
        os.makedirs(workspace, exist_ok=True)
    
    # 完整文件路径
    file_path = os.path.join(workspace, filename)
    
    # 写入文件
    mode = 'wb' if isinstance(content, bytes) else 'w'
    encoding = None if isinstance(content, bytes) else 'utf-8'
    
    with open(file_path, mode, encoding=encoding) as f:
        f.write(content)
    
    return file_path


def detect_task_from_context(user_query, current_task=None):
    """
    从用户输入中检测任务名称
    
    Args:
        user_query: 用户输入
        current_task: 当前任务（如果有）
    
    Returns:
        检测到的任务名称
    """
    # 如果提供了当前任务，直接使用
    if current_task:
        return current_task
    
    # 从用户输入中检测关键词
    query_lower = user_query.lower()
    
    # 持仓分析相关
    if any(kw in query_lower for kw in ['持仓', '股票', 'portfolio', '证券', '账户']):
        return "持仓分析与优化"
    
    # 财报分析相关
    if any(kw in query_lower for kw in ['财报', '财务', '报表', '年报', 'financial report']):
        return "财报分析"
    
    # 学习投资相关
    if any(kw in query_lower for kw in ['学习', '投资', 'study', 'learn']):
        return "学习投资"
    
    # 内存清理相关
    if any(kw in query_lower for kw in ['内存', '清理', 'clean', 'memory']):
        return "内存清理"
    
    # 文章写作相关
    if any(kw in query_lower for kw in ['公众号', '文章', '写作', 'writing', 'article']):
        return "公众号价值投资文章写作"
    
    # 默认返回通用任务
    return "通用任务"


def list_task_workspaces():
    """
    列出所有任务工作目录
    
    Returns:
        任务目录列表
    """
    tasks = []
    
    if not os.path.exists(BASE_WORKSPACE):
        return tasks
    
    for item in os.listdir(BASE_WORKSPACE):
        item_path = os.path.join(BASE_WORKSPACE, item)
        if os.path.isdir(item_path) and not item.startswith('.'):
            # 获取该任务的子目录（日期文件夹）
            subdirs = []
            if os.path.exists(item_path):
                subdirs = [d for d in os.listdir(item_path) 
                          if os.path.isdir(os.path.join(item_path, d))]
            
            tasks.append({
                'task_name': item,
                'path': item_path,
                'dated_folders': sorted(subdirs, reverse=True)
            })
    
    return tasks


def get_latest_task_files(task_name, limit=10):
    """
    获取任务最新的文件
    
    Args:
        task_name: 任务名称
        limit: 返回文件数量限制
    
    Returns:
        文件列表
    """
    workspace = get_task_workspace(task_name, create_if_not_exists=False)
    
    if not os.path.exists(workspace):
        return []
    
    files = []
    for root, dirs, filenames in os.walk(workspace):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            stat = os.stat(file_path)
            files.append({
                'name': filename,
                'path': file_path,
                'modified': datetime.fromtimestamp(stat.st_mtime),
                'size': stat.st_size
            })
    
    # 按修改时间排序
    files.sort(key=lambda x: x['modified'], reverse=True)
    return files[:limit]


# ==================== 便捷函数 ====================

def save_to_portfolio_workspace(filename, content):
    """保存到持仓分析任务目录"""
    return save_file_to_workspace("持仓分析与优化", filename, content)


def save_to_financial_report_workspace(filename, content):
    """保存到财报分析任务目录"""
    return save_file_to_workspace("财报分析", filename, content)


def save_to_study_workspace(filename, content):
    """保存到学习投资任务目录"""
    return save_file_to_workspace("学习投资", filename, content)


# ==================== 示例用法 ====================
if __name__ == '__main__':
    # 示例1: 保存持仓分析结果
    workspace = get_task_workspace("持仓分析与优化")
    print(f"持仓分析工作目录: {workspace}")
    
    # 保存文件
    file_path = save_file_to_workspace(
        "持仓分析与优化",
        "测试文件_2026-03-26.txt",
        "这是持仓分析的测试内容"
    )
    print(f"文件已保存: {file_path}")
    
    # 示例2: 检测任务
    task = detect_task_from_context("帮我分析这个股票的持仓情况")
    print(f"检测到的任务: {task}")
    
    # 列出所有任务
    print("\n所有任务工作目录:")
    for t in list_task_workspaces():
        print(f"  {t['task_name']}: {t['path']}")
