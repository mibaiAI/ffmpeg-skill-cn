@echo off
chcp 65001 >nul
title ffmpeg-skill 中文增强版 - Windows 一键安装
echo.
echo ==========================================
echo   ffmpeg-skill 中文增强版 - 环境检测
echo   基于 kajisho5/ffmpeg-skill (MIT)
echo ==========================================
echo.

echo [1/3] 检测 Python ...
python --version >nul 2>&1
if errorlevel 1 (
    echo   [X] 没找到 Python。请先装 Python 3.10+：https://www.python.org/downloads/
    echo       安装时勾选 "Add Python to PATH"
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version 2^>^&1') do set PYVER=%%i
echo   [OK] %PYVER%

echo [2/3] 检测 FFmpeg ...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo   [X] 没找到 FFmpeg。二选一：
    echo       A. winget install Gyan.FFmpeg.Essentials
    echo       B. 去 https://www.gyan.dev/ffmpeg/builds/ 下 essentials 版，解压后把 bin 加进 PATH
    pause
    exit /b 1
)
for /f "tokens=1" %%i in ('ffmpeg -version 2^>^&1 ^| findstr /r "ffmpeg version"') do set FFVER=%%j
echo   [OK] %FFVER%

echo [3/3] 运行项目环境自检 ...
python "%~dp0scripts\_contract.py" doctor
if errorlevel 1 (
    echo   [!] 自检有问题，看上面提示补齐缺失项
) else (
    echo   [OK] 环境就绪
)

echo.
echo ==========================================
echo   安装完成。用法：
echo   1. 把本文件夹路径告诉你的 AI（WorkBuddy/Claude/Cursor）
echo   2. 对 AI 说"用 ffmpeg-skill 把这个视频转成竖屏加字幕"
echo   3. 首选四平台(B站/小红书/抖音/快手)：python scripts\batch_export_cn.py 视频.mp4 -o 输出目录 --primary
echo      全部九平台：去掉 --primary 即可
echo ==========================================
echo.
pause
