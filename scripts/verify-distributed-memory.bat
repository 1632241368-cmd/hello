@echo off
chcp 65001 >nul
cd /d "%~dp0\.."

echo.
echo ================================
echo 分布式记忆验证脚本
echo ================================
echo.

echo [1/5] 检查核心配置文件...
if exist "core-configs\SOUL.md" (
    echo   [OK] SOUL.md 存在
) else (
    echo   [FAIL] SOUL.md 不存在
)

if exist "core-configs\USER.md" (
    echo   [OK] USER.md 存在
) else (
    echo   [FAIL] USER.md 不存在
)

if exist "core-configs\IDENTITY.md" (
    echo   [OK] IDENTITY.md 存在
) else (
    echo   [FAIL] IDENTITY.md 不存在
)

echo.
echo [2/5] 检查共享记忆库...
if exist "shared-memory\MEMORY.md" (
    echo   [OK] MEMORY.md 存在
) else (
    echo   [FAIL] MEMORY.md 不存在
)

if exist "shared-memory\research" (
    echo   [OK] research 目录存在
) else (
    echo   [FAIL] research 目录不存在
)

echo.
echo [3/5] 统计研究素材...
for /f %%i in ('dir /s /b "shared-memory\research\*.md" 2^>nul ^| find /c ".md"') do set count=%%i
echo   [INFO] 研究素材文件数: %count% 个

echo.
echo [4/5] 检查SOUL.md大小...
for %%F in ("core-configs\SOUL.md") do (
    set size=%%~zF
    set /a sizeKB=%%~zF/1024
)
echo   [INFO] 文件大小: %sizeKB% KB

for /f %%L in ('find /c /v "" "core-configs\SOUL.md"') do set lines=%%L
echo   [INFO] 行数: %lines% 行

echo.
echo [5/5] 检查Git状态...
git status --porcelain >nul 2>&1
if errorlevel 1 (
    echo   [WARN] 不在Git仓库中
) else (
    echo   [OK] 在Git仓库中
    echo.
    echo   最近5次提交:
    git log --oneline -5
)

echo.
echo ================================
echo 验证完成
echo ================================
echo.
echo 如果所有检查通过，其他电脑可以通过以下命令获得完整配置:
echo   git pull
echo   copy core-configs\*.md C:\Users\[用户名]\.workbuddy\
echo   xcopy shared-memory C:\Users\[用户名]\.workbuddy\memory\ /E /I
echo.
pause
