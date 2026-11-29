# 署名与来源声明

本项目（ffmpeg-skill 中文增强版）是基于以下开源项目的二次整理版本：

- **原项目**：[kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)
- **原作者**：kajisho5
- **协议**：MIT License（完整原文见 `LICENSE` 文件，未做任何修改）
- **原始版权**：Copyright (c) 2026 kajisho5

## 本版本修改内容

1. 新增中文文档 `README.zh-CN.md`（原版仅有英文/日文）
2. 新增 Windows 一键环境检测脚本 `install_windows.bat`
3. 新增九平台批量导出脚本 `scripts/batch_export_cn.py`（含首选四平台 `--primary` 模式），尺寸依据《各平台视频/封面通用规格表》2026-11-29
4. 新增本声明文件 `NOTICE.md`

核心工具脚本（`scripts/` 下的原文件）保持原样，未改动原作者代码逻辑。

## 协议遵循

- MIT 协议要求保留版权声明和许可声明：本版本完整保留 `LICENSE`，未删改原作者署名。
- 新增内容同样以 MIT 协议提供。
- FFmpeg 本身有独立协议，商用分发请自行核对本机 FFmpeg 构建的授权（`python scripts/_contract.py doctor` 可查看）。

Modified by 米白 · 2026-11-29
