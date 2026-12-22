# -*- coding: utf-8 -*-
"""编译 exam-papers 下全部 tex -> exam-papers/pdf/*.pdf，并汇总页数 / 溢出警告。
用法：python3 scripts/compile_exam_papers.py [只编某个科目 Java|Web]
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "exam-papers")
BUILD = os.path.join(BASE, "build")
PDFDIR = os.path.join(BASE, "pdf")
PREFIX = "/Library/TeX/texbin"
LATEX = os.path.join(PREFIX, "pdflatex")


def compile_one(tex_rel):
    tex = os.path.join(BASE, tex_rel)
    stem = os.path.splitext(os.path.basename(tex_rel))[0]
    log = os.path.join(BUILD, stem + ".log")
    for _ in range(2):
        with open(log, "w", encoding="utf-8") as fh:
            p = subprocess.run([LATEX, "-interaction=nonstopmode", "-halt-on-error",
                                "-output-directory=" + BUILD, tex_rel],
                               cwd=BASE, stdout=fh, stderr=subprocess.STDOUT)
        if p.returncode != 0:
            return stem, False, "pdflatex exit %d" % p.returncode, 0, []
    txt = open(log, encoding="utf-8", errors="ignore").read()
    m = re.search(r"Output written on .*?\((\d+) pages?", txt, re.S)
    pages = int(m.group(1)) if m else 0
    over = [l for l in txt.splitlines() if l.startswith("Overfull") and "too wide" in l]
    bad = [l for l in txt.splitlines() if l.startswith("!")]
    ok = not bad and pages > 0
    shutil.copyfile(os.path.join(BUILD, stem + ".pdf"), os.path.join(PDFDIR, stem + ".pdf"))
    return stem, ok, ("; ".join(bad[:3]) if bad else "ok"), pages, over


def main():
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(PDFDIR, exist_ok=True)
    only = sys.argv[1] if len(sys.argv) > 1 else None
    texs = []
    for subject in ("Java", "Web"):
        if only and subject != only:
            continue
        d = os.path.join(BASE, subject)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".tex"):
                texs.append(os.path.join(subject, fn))
    fails = 0
    for t in texs:
        stem, ok, msg, pages, over = compile_one(t)
        print("%-24s %s  pages=%-3d overfull=%d %s" % (stem, "OK " if ok else "FAIL", pages, len(over), "" if ok else msg))
        if not ok:
            fails += 1
        for o in over:
            print("      ", o.strip()[:150])
    print("done, fails=%d" % fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
