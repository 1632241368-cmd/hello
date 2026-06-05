@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo ==========================================
echo WorkBuddy 临时会话目录清理脚本
echo 清理目标: C:\Users\Administrator\WorkBuddy\
echo 保留最近7天的会话
echo ==========================================
echo.

set "TARGET_DIR=C:\Users\Administrator\WorkBuddy"
set "DAYS_TO_KEEP=7"
set "deleted_count=0"
set "total_size=0"

if not exist "%TARGET_DIR%" (
    echo 错误: 目标目录不存在
    pause
    exit /b 1
)

echo 扫描目录: %TARGET_DIR%
echo.

REM 创建临时文件记录删除的目录
set "temp_list=%TEMP%\cleanup_list_%RANDOM%.txt"
if exist "%temp_list%" del "%temp_list%"

REM 扫描并记录要删除的目录
forfiles /P "%TARGET_DIR%" /D -%DAYS_TO_KEEP% /C "cmd /c if @isdir==TRUE echo @path" 2>nul > "%temp_list%"

REM 统计并删除
for /f "usebackq delims=" %%d in ("%temp_list%") do (
    set "dir_path=%%d"

    REM 计算目录大小（使用du命令或估算）
    set "dir_size=0"
    for /f "tokens=3" %%s in ('dir /s /-c "!dir_path!" 2^>nul ^| findstr /C:"个文件"') do (
        set "dir_size=%%s"
    )

    REM 显示删除信息
    echo [!deleted_count!+1] 删除: !dir_path!

    REM 删除目录
    rd /s /q "!dir_path!" 2>nul
    if !errorlevel!==0 (
        set /a deleted_count+=1
        echo     ✓ 已删除
    ) else (
        echo     ✗ 删除失败
    )
)

REM 清理临时文件
if exist "%temp_list%" del "%temp_list%"

echo.
echo ==========================================
echo 清理完成！
echo ------------------------------------------
echo 删除目录数: !deleted_count! 个
echo 保留天数: %DAYS_TO_KEEP% 天
echo 清理目标: %TARGET_DIR%
echo ==========================================

if !deleted_count!==0 (
    echo 没有需要清理的旧会话目录
) else (
    echo 已清理 !deleted_count! 个过期会话目录
)

echo.
pause
