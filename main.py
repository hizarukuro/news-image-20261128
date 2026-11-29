#!/usr/bin/env python3
"""Copy entry.png from the bot directory to the output directory.

Standard library only. Reads MAKEFUN_BOT_DIR (default: this script's
directory) and MAKEFUN_OUTPUT_DIR (default: the current directory).
The copy is byte-for-byte, so two runs always produce identical output.
"""
import os
import shutil
import sys


def main():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    src = os.path.join(bot_dir, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
