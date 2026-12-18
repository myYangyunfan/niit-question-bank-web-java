#!/usr/bin/env python3
"""解析 java/Java-题库与答案(1).docx 与 web/Web-题库与答案.docx -> JSON。"""
import json, re, sys, zipfile
from collections import Counter

BR = "\x01"  # 硬边界占位符（<w:br/>）

def para_texts(fn):
    z = zipfile.ZipFile(fn)
    xml = z.read("word/document.xml").decode("utf-8")
    out = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        toks = re.findall(r"<w:t[^>]*>(.*?)</w:t>|<w:br\s*/?>", p, re.S)
        parts = []
        for x in toks:
            parts.append(BR if x == "" else x)
        t = "".join(parts)
        t = (t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
             .replace("&quot;", '"').replace("&apos;", "'"))
        out.append(t.strip())
    return [t for t in out if t]

OPT = re.compile(r'(?:^|(?<=[^A-Za-z0-9]))([ABCD])\.\s')

def split_opts(o):
    """拆 A./B./C./D.。选项常被 <w:br/> 分隔，先按 BR 边界切，再正则兜底。"""
    o = o.strip()
    d = {}
    for seg in o.split(BR):
        seg = seg.strip()
        if not seg:
            continue
        m = re.match(r'^([ABCD])\.\s*(.*)$', seg)
        if m:
            d[m.group(1)] = re.sub(r'\s+', ' ', m.group(2)).strip()
        elif d:
            k = list(d)[-1]
            d[k] = (d[k] + " " + seg).strip()
    if len(d) >= 2:
        return d
    # 兜底：正则切（无 BR 的连写情形）
    idx = [(m.start(), m.group(1), m.end()) for m in OPT.finditer(o)]
    d = {}
    for i, (st, letter, e) in enumerate(idx):
        end = idx[i + 1][0] if i + 1 < len(idx) else len(o)
        d[letter] = re.sub(r'\s+', ' ', o[e:end]).strip()
    return d

def parse(fn):
    ps = para_texts(fn)
    items, cur, ch = [], None, None
    for t in ps:
        m = re.match(r'^(\d{3})\s+(.*)$', t)
        if m:
            if cur: items.append(cur)
            cur = {"n": m.group(1), "chapter": ch, "stem": m.group(2).strip(),
                   "opts_raw": "", "ans": "", "src": ""}
            continue
        if re.match(r'^\d{2}\s+\S', t) and not t.startswith("答案"):
            if cur: items.append(cur); cur = None
            ch = t
            continue
        if cur is None: continue
        if t.startswith("答案"):
            cur["ans"] = re.sub(r'^答案\s*', '', t).strip()
        elif re.match(r'^[ABCD]\.\s', t):
            cur["opts_raw"] = (cur["opts_raw"] + BR + t).strip()
        elif cur["ans"]:
            cur["src"] = (cur["src"] + " " + t).strip()
        else:
            cur["stem"] += " " + t
    if cur: items.append(cur)

    for it in items:
        od = split_opts(it["opts_raw"]) if it["opts_raw"] else {}
        it["opts"] = od
        if "参考答案" in it["stem"]:
            it["ty"] = "essay"
        elif it["ans"] in ("True", "False") or (len(od) == 2 and set(od) == {"A", "B"} and od["A"] == "True"):
            it["ty"] = "tf"
            if it["ans"].startswith("A"):
                it["ans"] = "True"
            elif it["ans"].startswith("B"):
                it["ans"] = "False"
        elif len(od) >= 3:
            it["ty"] = "single"
        else:
            it["ty"] = "blank"
    return items

if __name__ == "__main__":
    for key, fn, out in [
        ("java", "java/Java-题库与答案(1).docx", "/tmp/docx_java.json"),
        ("web", "web/Web-题库与答案.docx", "/tmp/docx_web.json"),
    ]:
        items = parse(fn)
        json.dump(items, open(out, "w"), ensure_ascii=False, indent=1)
        print(key, len(items), Counter(x["ty"] for x in items))
        bad = [x["n"] for x in items if x["ty"] == "single" and len(x["opts"]) != 4]
        print("  single!=4opts:", bad)
