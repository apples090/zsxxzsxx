#!/usr/bin/env python3
"""自我复制演示（带安全上限，只在自己所在目录内复制，不联网、不扩散）"""
import os, shutil, glob

MAX_COPIES = 16  # 安全上限，防止无限复制占满磁盘

def main():
    me = os.path.abspath(__file__)
    folder = os.path.dirname(me)
    base, ext = os.path.splitext(os.path.basename(me))
    # 当前同路径下同类文件数量（自己 + 副本）
    copies = glob.glob(os.path.join(folder, base + "*" + ext))
    count = len(copies)
    print(f"当前同类文件数量: {count}")
    if count >= MAX_COPIES:
        print("已达上限，停止复制")
        return
    # 打开后先复制自己一份
    n = count + 1
    dst = os.path.join(folder, f"{base}_{n}{ext}")
    shutil.copy(me, dst)
    print(f"复制一份 -> {dst}，现在共 {n} 个")
    # 检测到数量为偶数时，再复制一份
    if n % 2 == 0 and n < MAX_COPIES:
        dst2 = os.path.join(folder, f"{base}_{n+1}{ext}")
        shutil.copy(me, dst2)
        print(f"数量为偶数，再复制一份 -> {dst2}，现在共 {n+1} 个")

if __name__ == "__main__":
    main()
