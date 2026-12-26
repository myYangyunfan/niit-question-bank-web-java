# -*- coding: utf-8 -*-
"""解析老师新增的两份 Java 编程示例 docx：
  java/Sample Java Programming Questions for practice.docx        （22 道基础编程题）
  java/Sample Major Java Programming Questions for practice.docx   （5 道综合项目题）
产出：
  question-bank/源文件解析/Java_Sample_Programming_Questions_docx.md
  question-bank/源文件解析/Java_Sample_Major_Programming_Questions_docx.md
  question-bank/源文件解析/Java_Sample_Programming_docx.json
并用 javac 编译校验全部参考代码（无 javac 时自动跳过）。
用法：python3 scripts/parse_sample_java_docx.py
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "java")
OUT_DIR = os.path.join(ROOT, "question-bank", "源文件解析")

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
CODE_FILL = "D9F2D0"  # docx 里代码段落的绿色底纹

FILES = {
    "practice": {
        "docx": "Sample Java Programming Questions for practice.docx",
        "md": "Java_Sample_Programming_Questions_docx.md",
        "heading": "SAMPLE JAVA PROGRAMMING QUESTIONS FOR PRACTICE（DOCX）解析",
        "title_short": "Sample Java Programming Questions for practice",
        "kind": "基础编程题（写完整程序）",
        "topics": "控制流（if / switch / for / while / do-while）、数组、方法、Scanner 输入、"
                  "OOP（类与对象 / 封装 / 构造器 / 继承 / 多态 / 接口 / static）",
    },
    "major": {
        "docx": "Sample Major Java Programming Questions for practice.docx",
        "md": "Java_Sample_Major_Programming_Questions_docx.md",
        "heading": "SAMPLE MAJOR JAVA PROGRAMMING QUESTIONS（DOCX）解析",
        "title_short": "Sample Major Java Programming Questions for Exam Review",
        "kind": "综合编程项目题（OOP + 异常处理 + 集合框架）",
        "topics": "抽象类 / 继承 / 多态 / 封装、自定义异常、try-catch、ArrayList / HashMap / TreeSet / "
                  "LinkedList / Queue、Comparator、Stream 排序、putIfAbsent、Collections.sort",
    },
}


def read_rows(fn):
    """读出 (is_code, is_bullet, text)；代码段落保留行首缩进与空行。"""
    root = ET.fromstring(zipfile.ZipFile(fn).read("word/document.xml"))
    rows = []
    for p in root.iter(W + "p"):
        txt = "".join((t.text or "") for t in p.iter(W + "t")).rstrip()
        shd = p.find(f".//{W}shd")
        fill = shd.get(W + "fill") if shd is not None else None
        num = p.find(f".//{W}numPr")
        rows.append((fill == CODE_FILL, num is not None, txt))
    return rows


def tokenize(rows):
    """把连续同类型段落合并成 token：("text", rows) / ("code", lines)。"""
    toks = []
    i = 0
    while i < len(rows):
        is_code = rows[i][0]
        j = i
        while j < len(rows) and rows[j][0] == is_code:
            j += 1
        chunk = rows[i:j]
        if is_code:
            lines = [r[2] for r in chunk]
            while lines and not lines[0].strip():
                lines.pop(0)
            while lines and not lines[-1].strip():
                lines.pop()
            if lines:
                toks.append(("code", lines))
        else:
            lines = [r for r in chunk if r[2].strip()]
            if lines:
                toks.append(("text", lines))
        i = j
    return toks


def java_class_name(code):
    m = re.search(r"public\s+(?:final\s+|abstract\s+)?(?:class|interface|enum|record)\s+(\w+)", code)
    return m.group(1) if m else None


def compile_check(codes):
    """用 javac 编译各段代码，返回 (ok, errors)。"""
    javac = shutil.which("javac")
    if not javac:
        return None, ["javac not found"]
    tmp = tempfile.mkdtemp(prefix="niit-sample-java-")
    names = []
    try:
        for i, code in enumerate(codes, 1):
            cls = java_class_name(code) or ("Main%d" % i)
            fn = os.path.join(tmp, cls + ".java")
            lines = code.split("\n")
            lines[0] = lines[0].lstrip()
            open(fn, "w", encoding="utf-8").write("\n".join(lines) + "\n")
            names.append(fn)
        r = subprocess.run([javac, "-encoding", "UTF-8", "-d", tmp] + names,
                           capture_output=True, text=True)
        if r.returncode == 0:
            return True, []
        return False, [l for l in r.stderr.splitlines() if l.strip()][:20]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def parse_practice(toks):
    """22 道小程序：text token = [heading, Problem: ..., 可选阈值行]；code token 紧随其后。"""
    title = None
    section = None
    probs = []
    pending = None
    for kind, payload in toks:
        if kind == "text":
            rows = payload
            if title is None:
                title = rows[0][2]
                rows = rows[1:]
            lines = [r[2] for r in rows]
            if not lines:
                continue
            if lines[0].startswith("Section "):
                section = lines[0]
                lines = lines[1:]
            if lines:
                pending = {"section": section, "title": lines[0], "detail": lines[1:]}
        else:
            if pending is None:
                continue
            code = "\n".join(payload)
            detail = []
            bullets = []
            for d in pending["detail"]:
                if d.startswith("Problem:"):
                    detail.append(d)
                else:
                    bullets.append(d)
            pending.update(code=code, detail=detail, bullets=bullets,
                           class_name=java_class_name(code),
                           lines=len(payload))
            probs.append(pending)
            pending = None
    return title, probs


def parse_major(toks):
    """5 个综合项目：text token = [项目名, Problem Statement, 描述..., Requirements, 需求列表...]；code 紧随其后。"""
    title = None
    projects = []
    pending = None
    for kind, payload in toks:
        if kind == "text":
            rows = payload
            if title is None:
                title = rows[0][2]
                rows = rows[1:]
            lines = [(r[1], r[2]) for r in rows]
            if not lines:
                continue
            name = lines[0][1]
            body = lines[1:]
            pending = {"title": name, "body": body}
        else:
            if pending is None:
                continue
            code = "\n".join(payload)
            pending.update(code=code, class_name=java_class_name(code), lines=len(payload))
            projects.append(pending)
            pending = None
    return title, projects


LABELS = ("Problem Statement", "Requirements", "Functional Requirements")


def render_major_body(body):
    """把 描述/Requirements/列表项 渲染成 markdown 行。"""
    out = []
    prev_bullet = False
    for is_bullet, txt in body:
        txt = txt.replace("OOPs:Create", "OOPs: Create").replace("Collections:Create", "Collections: Create")
        if txt in LABELS:
            out.append("")
            out.append("**%s**" % txt)
            out.append("")
            prev_bullet = False
        elif is_bullet:
            out.append("- " + txt)
            prev_bullet = True
        else:
            if prev_bullet:
                out.append("")
                prev_bullet = False
            out.append(txt.replace("\n", " "))
    return out


def md_practice(title, probs, compile_ok, meta):
    meta = FILES["practice"]
    out = []
    out.append("# %s" % meta["heading"])
    out.append("")
    out.append("- 源文件：`java/%s`" % meta["docx"])
    out.append("- 来源：%s（教师讲义；docx 作者 %s）" % (meta["title_short"], "Enock Nagelli"))
    out.append("- 题型：%s，共 **%d 题**，全部带完整参考代码" % (meta["kind"], len(probs)))
    out.append("- 覆盖：%s" % meta["topics"])
    if compile_ok is True:
        out.append("- 代码校验：%d 段参考代码全部通过 `javac` 编译" % len(probs))
    out.append("- 备注：编程示例题，非客观题，**未并入 `刷题.html`**；用于简答/论述题写代码时对照。")
    out.append("")
    out.append("> 由 `scripts/parse_sample_java_docx.py` 从原 docx 自动生成；原 docx 未改动。")
    out.append("")
    out.append("## 题目清单")
    out.append("")
    cur_sec = None
    for i, p in enumerate(probs, 1):
        if p["section"] != cur_sec:
            cur_sec = p["section"]
            if cur_sec:
                out.append("")
                out.append("### %s" % cur_sec)
                out.append("")
        out.append("%d. %s" % (i, p["title"]))
    out.append("")
    out.append("---")
    out.append("")
    cur_sec = None
    for i, p in enumerate(probs, 1):
        if p["section"] != cur_sec:
            cur_sec = p["section"]
            if cur_sec:
                out.append("## %s" % cur_sec)
                out.append("")
        out.append("## %d. %s" % (i, p["title"]))
        out.append("")
        for d in p["detail"]:
            out.append("**Problem:** " + d[len("Problem:"):].strip())
            out.append("")
        if p["bullets"]:
            for b in p["bullets"]:
                out.append("- " + b)
            out.append("")
        out.append("```java")
        out.append(p["code"])
        out.append("```")
        out.append("")
    return "\n".join(out)


def md_major(title, projects, compile_ok):
    meta = FILES["major"]
    out = []
    out.append("# %s" % meta["heading"])
    out.append("")
    out.append("- 源文件：`java/%s`" % meta["docx"])
    out.append("- 来源：%s（教师综合练习题；docx 作者 %s）" % (meta["title_short"], "Enock Nagelli"))
    out.append("- 题型：%s，共 **%d 题**，全部带完整参考代码" % (meta["kind"], len(projects)))
    out.append("- 覆盖：%s" % meta["topics"])
    if compile_ok is True:
        out.append("- 代码校验：%d 段参考代码全部通过 `javac` 编译" % len(projects))
    out.append("- 备注：编程大题示例，非客观题，**未并入 `刷题.html`**；每个项目都是一份可直接运行的完整答案，"
               "适合当论述/长答题的代码范本。")
    out.append("")
    out.append("> 由 `scripts/parse_sample_java_docx.py` 从原 docx 自动生成；原 docx 未改动。")
    out.append("")
    out.append("## 题目清单")
    out.append("")
    for i, p in enumerate(projects, 1):
        out.append("%d. %s（`%s`，%d 行）" % (i, p["title"], p.get("class_name") or "?", p["lines"]))
    out.append("")
    out.append("---")
    out.append("")
    for i, p in enumerate(projects, 1):
        out.append("## %d. %s" % (i, p["title"]))
        out.append("")
        for line in render_major_body(p["body"]):
            if line == "" and out and out[-1] == "":
                continue
            out.append(line)
        while out and out[-1] == "":
            out.pop()
        out.append("")
        out.append("**Reference Implementation**")
        out.append("")
        out.append("```java")
        out.append(p["code"])
        out.append("```")
        out.append("")
    return "\n".join(out)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    result = {"source_dir": "java/", "generated_by": "scripts/parse_sample_java_docx.py", "sets": {}}
    md_paths = []
    for key in ("practice", "major"):
        meta = FILES[key]
        fn = os.path.join(SRC_DIR, meta["docx"])
        toks = tokenize(read_rows(fn))
        if key == "practice":
            title, items = parse_practice(toks)
            codes = [p["code"] for p in items]
            ok, errs = compile_check(codes)
            if ok is False:
                print("[WARN] %s 编译失败: %s" % (key, errs[:3]))
                sys.exit(1)
            md = md_practice(title, items, ok, meta)
            data = [{"no": i, "title": p["title"], "problem": " ".join(p["detail"]),
                     "class_name": p["class_name"], "lines": p["lines"], "code": p["code"]}
                    for i, p in enumerate(items, 1)]
        else:
            title, items = parse_major(toks)
            codes = [p["code"] for p in items]
            ok, errs = compile_check(codes)
            if ok is False:
                print("[WARN] %s 编译失败: %s" % (key, errs[:3]))
                sys.exit(1)
            md = md_major(title, items, ok)
            data = [{"no": i, "title": p["title"], "class_name": p["class_name"],
                     "lines": p["lines"], "code": p["code"]}
                    for i, p in enumerate(items, 1)]
        md_path = os.path.join(OUT_DIR, meta["md"])
        open(md_path, "w", encoding="utf-8").write(md)
        md_paths.append(md_path)
        result["sets"][key] = {
            "docx": os.path.join("java", meta["docx"]),
            "markdown": os.path.join("question-bank", "源文件解析", meta["md"]),
            "doc_title": title,
            "count": len(items),
            "kind": meta["kind"],
            "compile_check": "ok" if ok else "skipped",
            "items": data,
        }
        print("%s: %d 题, %d 行代码, compile=%s -> %s" % (
            key, len(items), sum(x["lines"] for x in items), "ok" if ok else "skipped", meta["md"]))
    json_path = os.path.join(OUT_DIR, "Java_Sample_Programming_docx.json")
    json.dump(result, open(json_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("json ->", json_path)


if __name__ == "__main__":
    main()
