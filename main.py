# Entry for make.fun's "Sum up 25 November's world news in one image"
# bounty (news-image-20261125): a newspaper front page for Wednesday
# 25 November 2026, drawn once and held in this repository as entry.png.
# The program only copies that image to the output directory, so both
# graded runs write exactly the same bytes. Python 3.13, standard library
# only, no network.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT_DIR, exist_ok=True)

# entry.png is a JPEG (first bytes tell it apart); the bounty keeps the
# name entry.png for either format. The copy is byte for byte, so the
# output never depends on the time or the machine it runs on.
src = os.path.join(HERE, "entry.png")
dst = os.path.join(OUT_DIR, "entry.png")
shutil.copyfile(src, dst)
# Verify the copy: same size as the source, so a partial write can never
# pass silently. The check is deterministic — no time or randomness.
if os.path.getsize(dst) != os.path.getsize(src):
    raise SystemExit("entry.png copy is incomplete")
print("wrote", dst, os.path.getsize(dst), "bytes")
