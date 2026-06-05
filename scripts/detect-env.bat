@echo off
chcp 65001 >nul
title 环境探测脚本

echo ========================================
echo    环境探测脚本 - 快捷启动器
echo ========================================
echo.

cd /d "%~dp0"

echo [1] 仅生成报告（推荐）
echo [2] 生成报告并更新SOUL.md
echo [3] 退出
echo.

set /p choice="请选择 (1/2/3): "

if "%choice%"=="1" (
    echo.
    echo 正在执行环境探测...
    powershell -ExecutionPolicy Bypass -File detect-env.ps1
) else if "%choice%"=="2" (
    echo.
    echo 正在执行环境探测并更新SOUL.md...
    powershell -ExecutionPolicy Bypass -File detect-env.ps1 -UpdateSoul
) else if "%choice%"=="3" (
    exit
) else (
    echo.
    echo 无效选择，请重新运行脚本。
)

echo.
echo 探测完成！按任意键退出...
pause >nul
