#!/usr/bin/env python3
"""九平台批量导出（中文增强版新增）。

依据《各平台视频/封面通用规格表》(2026-11-29) 的 9 个主用平台视频尺寸。
统一规则：完整居中 + 模糊填边（不裁 UI/文字/按钮），来自规格表第 2 条。
复用原项目 fit.py，不重复定义编码器参数。

用法:
    python scripts/batch_export_cn.py 输入.mp4 -o 输出目录
    python scripts/batch_export_cn.py 输入.mp4 -o 输出目录 --only douyin,kuaishou,xhs
    python scripts/batch_export_cn.py 输入.mp4 --dry-run

输出（9 个）:
    小红书_3x4.mp4 / B站_16x9.mp4 / 抖音_9x16.mp4 / 快手_9x16.mp4 /
    X_16x9.mp4 / YouTube主站_16x9.mp4 / TikTok_9x16.mp4 /
    IGReels_9x16.mp4 / YTShorts_9x16.mp4

注意：封面要按规格表单独出图（抖音/快手封面是 3:4，不跟视频 9:16），
本脚本只导视频，封面用封面脚本另出。
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# 平台 -> (宽, 高, 中文标签)。尺寸来自规格表「视频分辨率」列。
PLATFORMS = {
    "xhs":       (1080, 1440, "小红书_3x4"),
    "bilibili":  (1920, 1080, "B站_16x9"),
    "douyin":    (1080, 1920, "抖音_9x16"),
    "kuaishou":  (1080, 1920, "快手_9x16"),
    "x":         (1920, 1080, "X_16x9"),
    "youtube":   (1920, 1080, "YouTube主站_16x9"),
    "tiktok":    (1080, 1920, "TikTok_9x16"),
    "ig":        (1080, 1920, "IGReels_9x16"),
    "shorts":    (1080, 1920, "YTShorts_9x16"),
}

# 首选四平台（用户 2026-11-29 定）：出视频先发这四个，其余为次要分发
PRIMARY = ["bilibili", "xhs", "douyin", "kuaishou"]


def run_one(src, dst, w, h, label, dry):
    # --fit blur: 完整缩放 + 同源模糊填充，符合规格表"完整居中+模糊填边"
    cmd = [sys.executable, os.path.join(HERE, "fit.py"), src,
           "--width", str(w), "--height", str(h),
           "--fit", "blur", "-o", dst, "--json-brief"]
    if dry:
        cmd.append("--dry-run")
    print(f"\n>>> {label}  {w}x{h}")
    r = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True)
    out = (r.stdout or "").strip()
    if r.returncode != 0:
        print(f"    [失败] {out[:250]} {(r.stderr or '')[:150]}")
        return False
    print(f"    [完成] {out.splitlines()[0][:110] if out else '(no output)'}")
    return True


def main():
    ap = argparse.ArgumentParser(description="九平台批量导出（依据规格表 2026-11-29）")
    ap.add_argument("input", help="源视频路径")
    ap.add_argument("-o", "--outdir", default="batch_out", help="输出目录")
    ap.add_argument("--only", default="", help="只导出指定平台，逗号分隔")
    ap.add_argument("--primary", action="store_true", help="只导出首选四平台：B站/小红书/抖音/快手（默认推荐）")
    ap.add_argument("--dry-run", action="store_true", help="只打印不执行")
    a = ap.parse_args()

    # 子工具在 scripts/ 下执行，路径必须先转绝对，避免相对路径解析错
    src = os.path.abspath(a.input)
    outdir = os.path.abspath(a.outdir)
    if not os.path.exists(src):
        print(f"找不到输入文件: {src}")
        return 2

    if a.only:
        keys = [k.strip() for k in a.only.split(",") if k.strip()]
    elif a.primary:
        keys = PRIMARY
    else:
        keys = list(PLATFORMS)
    bad = [k for k in keys if k not in PLATFORMS]
    if bad:
        print(f"未知平台: {bad}；可选: {', '.join(PLATFORMS)}")
        return 2

    os.makedirs(outdir, exist_ok=True)
    base = os.path.splitext(os.path.basename(src))[0]
    ok = 0
    for k in keys:
        w, h, label = PLATFORMS[k]
        dst = os.path.join(outdir, f"{base}_{label}.mp4")
        if run_one(src, dst, w, h, label, a.dry_run):
            ok += 1

    print(f"\n完成 {ok}/{len(keys)} 个平台，输出目录: {outdir}")
    return 0 if ok == len(keys) else 1


if __name__ == "__main__":
    sys.exit(main())
