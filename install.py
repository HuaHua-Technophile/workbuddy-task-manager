#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把仓库里的技能安装/同步到宿主技能目录（扁平布局）。

仓库按 skills/<name>/SKILL.md 组织（便于 skills.sh 等目录索引），
宿主则要求 <技能目录>/SKILL.md，所以安装时把内容摊平复制过去。

用法：
    python install.py                  # 装到 ~/.workbuddy/skills
    python install.py --to ~/.qoder/skills
    python install.py --targets all    # WorkBuddy / Qoder / agents 都装
"""
import argparse
import os
import shutil
import sys

NAME = "workbuddy-task-manager"
REPO = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(REPO, "skills", NAME)
sys.path.insert(0, os.path.join(SRC, 'scripts'))
from build_pkg import collect

HOMES = {
    "workbuddy": "~/.workbuddy/skills",
    "qoder": "~/.qoder/skills",
    "agents": "~/.agents/skills",
}


def sync(dest_root):
    if not os.path.isdir(SRC):
        raise SystemExit(f"找不到技能目录: {SRC}")
    dest = os.path.join(os.path.expanduser(dest_root), NAME)
    items = collect(package=False)
    for source, rel in items:
        target = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copy2(source, target)
    return dest, len(items)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--to", help="目标技能根目录，例如 ~/.qoder/skills")
    ap.add_argument("--targets", choices=["one", "all"], default="one",
                    help="all = 同时装到 WorkBuddy / Qoder / agents")
    args = ap.parse_args()

    targets = list(HOMES.values()) if args.targets == "all" else [args.to or HOMES["workbuddy"]]
    for target in targets:
        dest, n = sync(target)
        print(f"[OK] {n} 个文件 -> {dest}")


if __name__ == "__main__":
    main()
