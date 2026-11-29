# ffmpeg-skill 中文增强版

> 基于 [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)（MIT 协议）二次整理。
> 原作者 kajisho5，版权归原作者所有。本版本做了：中文文档、Windows 一键安装、九平台批量导出。
> 遵循 MIT 协议，保留原始 LICENSE。Modified by 米白.

**一句话说明它是什么**：这不是一个软件，是一本"写给 AI 的视频剪辑说明书"。你用大白话提需求，AI（Claude Code / Cursor / WorkBuddy 等）读这本说明书后，自动敲 FFmpeg 命令帮你剪视频。你从头到尾不用碰代码。

- 本地运行 · 无云端 · 无 API key · 零费用
- 40+ 工具：裁剪、拼接、转竖屏、字幕、去静音、去口头禅、响度归一化、平台导出
- 纯 Python 标准库，不用 pip 装任何依赖
- 需要 FFmpeg 6.1+ 和 Python 3.10+

---

## 本版本新增（相对原版）

| 增量 | 文件 | 说明 |
|---|---|---|
| 中文文档 | 本文件 | 原版只有英文/日文，本版补中文 |
| Windows 一键安装 | `install_windows.bat` | 双击自动检测环境，不用手配 |
| 九平台批量导出 | `scripts/batch_export_cn.py` | 一条命令同时导出小红书/B站/抖音/快手/X/YouTube主站/TikTok/IG Reels/YT Shorts（依据规格表 2026-11-29） |

---

## 快速开始

### Windows（本版本新增的一键方式）

1. 确认已装 FFmpeg（`ffmpeg -version` 能跑）和 Python 3.10+（`python --version`）
2. 双击 `install_windows.bat`，按提示走完
3. 告诉你的 AI："用 ffmpeg-skill 把这个视频转成竖屏加字幕"——剩下的 AI 会做

### 通用方式（原版）

```bash
npx ffmpeg-skill
```

或手动：把 `SKILL.md`、`package.json`、`LICENSE`、`scripts/`、`templates/`、`mcp/`、`references/`、`docs/contract.md` 放进你的 AI 工具的 skills 目录。

---

## 常用场景（直接对 AI 说这些话）

| 你想做的事 | 对 AI 说 |
|---|---|
| 横屏转竖屏 | "把这个 16:9 视频转成 9:16 竖屏，主体居中" |
| 加字幕 | "给这个视频烧录中文字幕，弹跳卡拉OK效果" |
| 去口头禅/静音 | "去掉视频里的'嗯啊'和长停顿" |
| 一键发多平台 | "用 batch_export_cn 把这个视频导出七个平台尺寸" |
| 检查成片 | "验收一下这个视频的时长、分辨率、响度合不合格" |

---

## 九平台批量导出（本版本新增）

**首选四平台**（用户定：出视频先发这四个）——`--primary`：

```bash
python scripts/batch_export_cn.py 输入视频.mp4 -o 输出目录 --primary
```

顺序：B站 → 小红书 → 抖音 → 快手。

**全部九平台**（默认，不加参数）：

```bash
python scripts/batch_export_cn.py 输入视频.mp4 -o 输出目录
```

一条命令同时导出 9 个主用平台（尺寸依据《各平台视频/封面通用规格表》2026-11-29）：

| 平台 | 视频尺寸 |
|---|---|
| 小红书 | 1080×1440 (3:4) |
| B站 | 1920×1080 (16:9) |
| 抖音 | 1080×1920 (9:16) |
| 快手 | 1080×1920 (9:16) |
| X | 1920×1080 (16:9) |
| YouTube 主站 | 1920×1080 (16:9) |
| TikTok | 1080×1920 (9:16) |
| IG Reels | 1080×1920 (9:16) |
| YouTube Shorts | 1080×1920 (9:16) |

统一采用「完整居中 + 模糊填边」（`--fit blur`），不裁 UI/文字/按钮，符合规格表第 2 条。

只导指定平台：`--only douyin,kuaishou,xhs`
预览不执行：`--dry-run`

**注意**：封面要单独出图，比例不跟视频一致（如抖音/快手视频 9:16，封面却是 3:4；B站封面要 16:9 和 4:3 两版）。本脚本只导视频，封面请用封面脚本另出。

---

## 环境自检

```bash
python scripts/_contract.py doctor
```

显示能力清单和缺失项。必需项 0 缺失即可用。

---

## 协议与署名

本项目基于 [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)（MIT License, Copyright (c) 2026 kajisho5）二次整理。
原始 LICENSE 文件完整保留，未修改版权声明。新增内容同样遵循 MIT 协议。

FFmpeg 本身有独立协议，`doctor` 会显示你本机 FFmpeg 构建的协议类型；商用分发请注意 FFmpeg 的授权要求。
