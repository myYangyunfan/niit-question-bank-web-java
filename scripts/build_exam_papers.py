# -*- coding: utf-8 -*-
"""生成 8 套 Java + 8 套 Web 纯英文仿真期末卷（LaTeX）。

题库来源：question-bank/刷题.html 的 DATA（真题 + 预测题 + 教师题）
缺口题：scripts/exam_extra_java.py / scripts/exam_extra_web.py（自编，含中文答案英译覆盖）
输出：exam-papers/<Java|Web>/<Subject>-Mock-Paper-N.tex + exam-papers/_selection.json
用法：python3 scripts/build_exam_papers.py
"""
import json
import os
import random
import re
import sys
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import exam_extra_java as EJ  # noqa: E402
import exam_extra_web as EW  # noqa: E402

BANK_HTML = os.path.join(ROOT, "question-bank", "刷题.html")
OUT_DIR = os.path.join(ROOT, "exam-papers")
LETTERS = "ABCDEFGH"
CJK = re.compile(r"[\u4e00-\u9fff]")

# ---------------------------------------------------------------- 结构
# 两种模式：
#   bank-only（默认）: 只用题库原题（真题 / 教师题 / 预测题），零自编题；题量按题库库存重新配平，
#                      8 套 × 100 分，一套 8 卷可刷掉题库 93%～94% 的题。
#   with-extra      : 对齐试卷结构图的完整仿真版（含 64 道 Java + 31 道 Web 自编补题）。
# 每节: (题型 key, 标题, 每套题数, 每题分值, 答题说明)
BASE_SECTIONS = {
    "single": ("single", "Multiple Choice Questions",
               r"Choose the best answer for each question and write its letter (A, B, C or D) in the space provided."),
    "blank": ("blank", "Fill in the Blanks", r"Write the missing word or phrase on the blank line."),
    "tf": ("tf", "True or False", r"Write \textbf{T} if the statement is true and \textbf{F} if it is false."),
    "match": ("match", "Match the Following",
              r"Match each item in Column A with the correct option in Column B and write the letter in the answer column."),
    "descriptive": ("descriptive", "Descriptive Questions", r"Answer briefly in one or two sentences."),
    "essay": ("essay", "Essay Questions",
              r"Answer in a short paragraph. A correct code example earns full marks where one is asked for."),
    "long": ("long", "Long Questions",
             r"Answer in detail. Where code is requested, write complete, correct and well-indented code."),
}


def _struct(groups):
    """groups: [(ty, count, mark), ...] → 完整节定义列表"""
    out = []
    for ty, cnt, mark in groups:
        k, title, instr = BASE_SECTIONS[ty]
        out.append((k, title, cnt, mark, instr))
    return out


STRUCTS = {
    # 题库原题版：配平公式 单×1 + 填×2 + 判×1 + 配对×2 + 简答×8 + 论述×10 = 100
    "bank-only": {
        "Java": _struct([("single", 28, 1), ("blank", 10, 2), ("tf", 10, 1),
                         ("match", 2, 2), ("descriptive", 1, 8), ("essay", 3, 10)]),
        "Web": _struct([("single", 31, 1), ("blank", 8, 2), ("tf", 7, 1),
                        ("match", 3, 2), ("long", 4, 10)]),
    },
    # 完整仿真版（结构图题量；Java TF/Match 结构图 Total 栏 10 与 6×2 矛盾，保持 6 题并改 2 分→12）
    "with-extra": {
        "Java": _struct([("single", 20, 2), ("blank", 5, 2), ("tf", 6, 2),
                         ("match", 6, 2), ("descriptive", 5, 2), ("essay", 4, 4)]),
        "Web": _struct([("single", 20, 2), ("blank", 5, 2), ("tf", 5, 2),
                        ("match", 5, 2), ("long", 6, 5)]),
    },
}
SUBJECT_TITLE = {"Java": "Java Programming", "Web": "Web Technology"}
NUM_PAPERS = 8
SEED = 20261229
ACTIVE_MODE = "with-extra" if "--with-extra" in sys.argv else "bank-only"
STRUCT = STRUCTS[ACTIVE_MODE]

MARK_NOTES = {
    "bank-only": {
        "Java": r"Bank-only edition: every question is taken from the question bank (past-paper, teacher and "
                r"prediction questions); no self-authored questions are included. To fit eight complete papers "
                r"of 100 marks to the available bank stock, each paper has 28 MCQs (1 mark each), 10 fill-in-the-blank "
                r"items (2 each), 10 true/false items (1 each), 2 matching items (2 each), 1 descriptive question "
                r"(8 marks) and 3 essay questions (10 each).",
        "Web": r"Bank-only edition: every question is taken from the question bank (past-paper, teacher and "
               r"prediction questions); no self-authored questions are included. To fit eight complete papers "
               r"of 100 marks to the available bank stock, each paper has 31 MCQs (1 mark each), 8 fill-in-the-blank "
               r"items (2 each), 7 true/false items (1 each), 3 matching items (2 each) and 4 long questions "
               r"(10 marks each).",
    },
    "with-extra": {
        "Java": r"The official blueprint lists TWENTY MCQs, FIVE fill-in-the-blank items, SIX true/false items, "
                r"SIX matching items, FIVE descriptive questions and FOUR essay questions. This paper keeps those "
                r"question counts exactly; to make the total exactly 100 marks the six true/false and six matching "
                r"items are marked at 2 marks each and the four essay questions at 4 marks each.",
        "Web": r"The paper follows the official blueprint exactly: 20 MCQs (40), 5 fill-in-the-blank items (10), "
               r"5 true/false items (10), 5 matching items (10) and 6 long questions (30), total 100 marks.",
    },
}
MARK_NOTE = MARK_NOTES[ACTIVE_MODE]


# ---------------------------------------------------------------- 文本工具
UNI_MAP = {
    "\u2192": "->", "\u2212": "-", "\u2026": "...", "\u2018": "'", "\u2019": "'",
    "\u201c": "``", "\u201d": "''", "\u2013": "-", "\u2014": "---", "\u00a0": " ",
}


def clean(s):
    s = s or ""
    for k, v in UNI_MAP.items():
        s = s.replace(k, v)
    return s


def esc(s):
    s = clean(s)
    out = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch == "&":
            out.append(r"\&")
        elif ch == "%":
            out.append(r"\%")
        elif ch == "$":
            out.append(r"\$")
        elif ch == "#":
            out.append(r"\#")
        elif ch == "_":
            out.append(r"\_")
        elif ch == "{":
            out.append(r"\{")
        elif ch == "}":
            out.append(r"\}")
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch == "^":
            out.append(r"\textasciicircum{}")
        elif ch == "<":
            out.append(r"\textless{}")
        elif ch == ">":
            out.append(r"\textgreater{}")
        elif ch == "|":
            out.append(r"\textbar{}")
        else:
            out.append(ch)
    return "".join(out)


def norm_text(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


STOP = {"the", "a", "an", "of", "in", "to", "is", "are", "and", "or", "for", "what", "which", "does", "do", "with", "on", "that", "this", "be", "by", "as", "it", "from", "java", "in", "following"}


def tokens(s):
    return {w for w in norm_text(s).split() if w not in STOP and len(w) > 1}


def similar(a, b, thr=0.62):
    ta, tb = tokens(a), tokens(b)
    if len(ta) < 3 or len(tb) < 3:
        return False
    inter = len(ta & tb)
    if inter < 4:
        return False
    return inter / len(ta | tb) >= thr


def strip_blank_hint(t):
    return re.sub(r"\s*\((?:Type|type)[^)]*\)\s*$", "", t or "").strip()


# ---------------------------------------------------------------- 读取题库
REMOVED_PRED = os.path.join(ROOT, "question-bank", "removed-predicted-questions.json")


def load_bank():
    s = open(BANK_HTML, encoding="utf-8").read()
    i = s.index("const DATA =")
    j = s.index("const LETTERS", i)
    blob = s[i:j].strip()[len("const DATA ="):].rstrip().rstrip(";")
    data = json.loads(blob)
    # 2026-12-26 起刷题本（刷题.html）已剔除 AI 预测题（pred-*），只留真题 + 教师题；
    # 16 套仿真卷仍按完整题库（含预测题）组卷：从存档 JSON 读回预测题，按原顺序合并（真题 → 预测 → 教师）。
    if os.path.exists(REMOVED_PRED):
        rem = json.load(open(REMOVED_PRED, encoding="utf-8"))
        for sub in data["subjects"]:
            have = {str(q.get("qid")) for q in sub["items"]}
            pred = [dict(q) for q in (rem.get("questions", {}).get(sub["key"]) or [])
                    if str(q.get("qid")) not in have]
            if not pred:
                continue
            reals = [q for q in sub["items"] if not str(q.get("qid", "")).startswith("tchr-")]
            tchrs = [q for q in sub["items"] if str(q.get("qid", "")).startswith("tchr-")]
            merged = reals + pred + tchrs
            for k, q in enumerate(merged, 1):
                q["id"] = k
            sub["items"] = merged
            sub["count"] = len(merged)
            sub["answered"] = sum(1 for q in merged if q.get("a") and not q.get("ref"))
            sub["refCount"] = sum(1 for q in merged if q.get("ref"))
    return data


JAVA_SRC_RULES = [
    (r"Part1", "jvm"), (r"Part2", "constructors"), (r"构造", "constructors"),
    (r"Ch2", "basics"), (r"Ch3", "arrays-strings"), (r"Ch4", "oop"),
    (r"Ch5", "modern-java"), (r"Ch6", "exceptions"), (r"Ch7", "collections"),
]
JAVA_KW_RULES = [
    (r"ArrayList|LinkedList|HashMap|HashSet|TreeMap|Collection|Iterator|Comparator|Comparable|\bSet\b|\bMap\b|\bList\b|\bQueue\b", "collections"),
    (r"exception|throw|catch|finally|try\b|JUnit|assert|Optional|NullPointer", "exceptions"),
    (r"record\b|sealed|enum\b|lambda|Stream|var\b|switch", "modern-java"),
    (r"constructor|overload|override|inherit|polymorph|abstract|interface|encapsul|object|class\b|static\b|final\b|super\b", "oop"),
    (r"String|array|substring|index|length", "arrays-strings"),
    (r"JDK|JRE|JVM|bytecode|platform|garbage|heap|stack", "jvm"),
    (r"loop|while|for\b|if\b|operator|boolean|double|char|cast|type|variable|int\b", "basics"),
]
WEB_SRC_RULES = [
    (r"Ch1", "html"), (r"Ch2", "css"), (r"Ch3", "tables"), (r"Ch4-1", "forms"),
    (r"Ch4", "js"), (r"Ch5", "jquery"), (r"Ch6", "vue"), (r"Vue", "vue"),
]
WEB_KW_RULES = [
    (r"Vue|v-bind|v-model|v-for|v-if|v-on|v-show|computed|watch|component|prop|emit|directive|lifecycle|router", "vue"),
    (r"jQuery|\$\(", "jquery"),
    (r"JavaScript|DOM|function|var\b|let\b|const\b|event|onclick|onsubmit|onload|onchange|JSON|localStorage", "js"),
    (r"<table|<tr|<td|<th|colspan|rowspan|thead|tbody|tfoot|caption|frameset|iframe|<frame", "tables"),
    (r"<form|<input|<select|<textarea|radio|checkbox|submit|placeholder|required|action|method", "forms"),
    (r"CSS|style|color|font|margin|padding|border|selector|background|display|position|z-index|text-transform|float", "css"),
    (r"<html|<head|<body|<title|<meta|tag|attribute|href|src|alt=|HTML|<br|<ol|<ul|<a\b|<img|<video|<audio|<li", "html"),
]


def tag_of(subject, text, srcs):
    blob = " ".join(srcs or [])
    rules = JAVA_SRC_RULES if subject == "Java" else WEB_SRC_RULES
    for pat, tag in rules:
        if re.search(pat, blob):
            return tag
    kw = JAVA_KW_RULES if subject == "Java" else WEB_KW_RULES
    for pat, tag in kw:
        if re.search(pat, text or "", re.I):
            return tag
    return "general"


def priority(qid):
    if isinstance(qid, int) or (isinstance(qid, str) and qid.isdigit()):
        return 0  # 真题优先
    if str(qid).startswith("tchr"):
        return 1
    if str(qid).startswith("exam"):
        return 2
    return 3


def build_pools(with_extra=None):
    if with_extra is None:
        with_extra = ACTIVE_MODE == "with-extra"
    data = load_bank()
    pools = {}
    stats = {}
    for sub in data["subjects"]:
        subject = sub["key"]
        pools[subject] = OrderedDict((k, []) for k in
                                     (["single", "blank", "tf", "match", "descriptive", "essay"]
                                      if subject == "Java" else ["single", "blank", "tf", "match", "long"]))
        for q in sub["items"]:
            ty = q.get("ty")
            o = q.get("o") or []
            t = q.get("t") or ""
            a = q.get("a") or []
            if ty is None:
                ty2 = "tf" if len(o) == 2 else ("single" if len(o) >= 3 else None)
            elif ty == "essay":
                sub_t = q.get("sub")
                if subject == "Java":
                    ty2 = "descriptive" if sub_t == "descriptive" else "essay"
                else:
                    ty2 = "long"
            else:
                ty2 = ty
                if (ty2 == "single" and len(o) == 2
                        and o[0].strip().lower() == "true"
                        and o[1].strip().lower() == "false"):
                    ty2 = "tf"
            if ty2 not in pools[subject]:
                continue
            item = {
                "qid": str(q.get("qid")),
                "ty": ty2,
                "t": clean(t),
                "o": [clean(x) for x in o],
                "a": [clean(x) for x in a] if isinstance(a, list) else [str(a)],
                "L": [clean(x) for x in (q.get("L") or [])],
                "R": [clean(x) for x in (q.get("R") or [])],
                "sub": q.get("sub"),
                "src": q.get("src") or [],
                "tag": tag_of(subject, t, q.get("src") or []),
                "origin": "bank",
            }
            if subject == "Web" and str(q.get("qid")) in EW.WEB_OVERRIDES:
                ov = EW.WEB_OVERRIDES[str(q.get("qid"))]
                if "a" in ov:
                    item["a"] = [clean(x) for x in ov["a"]]
                if "t" in ov:
                    item["t"] = clean(ov["t"])
            if subject == "Java" and str(q.get("qid")) in EJ.JAVA_OVERRIDES:
                ov = EJ.JAVA_OVERRIDES[str(q.get("qid"))]
                if "o" in ov:
                    item["o"] = [clean(x) for x in ov["o"]]
                if "a" in ov:
                    item["a"] = [clean(x) for x in ov["a"]]
                if "t" in ov:
                    item["t"] = clean(ov["t"])
            if item["qid"] == "pred-web-210" and item["a"] and item["a"][0].startswith("props"):
                item["a"][0] = "Props" + item["a"][0][5:]
            # 过滤含中文或空内容的题（保证纯英文）
            blob = item["t"] + " ".join(item["o"]) + " ".join(item["a"]) + " ".join(item["L"]) + " ".join(item["R"])
            if CJK.search(blob) or not item["t"].strip() or not item["a"]:
                continue
            if ty2 == "single":
                if not o or item["a"][0] not in LETTERS[:len(item["o"])]:
                    continue
            if ty2 == "tf":
                if item["a"][0] not in ("A", "B"):
                    continue
            if ty2 == "match":
                n = len(item["L"])
                if n < 3 or len(item["R"]) != n or sorted(item["a"]) != sorted(LETTERS[:n]):
                    continue
            pools[subject][ty2].append(item)
        # 去重（按规范化题干）
        for ty2, items in pools[subject].items():
            items.sort(key=lambda x: priority(x["qid"]))
            seen = {}
            for it in items:
                k = norm_text(it["t"])
                if k in seen:
                    continue
                seen[k] = it
            pools[subject][ty2] = list(seen.values())

    # 加入自编补题（仅 with-extra 模式；bank-only 模式剔除）
    if with_extra:
        for i, (t, pairs, tag) in enumerate(EJ.JAVA_MATCH):
            pools["Java"]["match"].append({
                "qid": "exam-java-m%02d" % (i + 1), "ty": "match", "t": clean(t), "o": [], "a": [],
                "L": [clean(l) for l, _ in pairs], "R_raw": [(clean(l), clean(r)) for l, r in pairs],
                "sub": None, "src": ["自编 · 仿真卷补题"], "tag": tag, "origin": "extra",
            })
        for i, (t, ans, tag) in enumerate(EJ.JAVA_DESCRIPTIVE):
            pools["Java"]["descriptive"].append({
                "qid": "exam-java-d%02d" % (i + 1), "ty": "descriptive", "t": clean(t), "o": [],
                "a": [clean(ans)], "L": [], "R": [], "sub": "descriptive", "src": ["自编 · 仿真卷补题"],
                "tag": tag, "origin": "extra",
            })
        for i, (t, ans, tag) in enumerate(EJ.JAVA_ESSAY):
            pools["Java"]["essay"].append({
                "qid": "exam-java-e%02d" % (i + 1), "ty": "essay", "t": clean(t), "o": [],
                "a": [clean(ans)], "L": [], "R": [], "sub": "essay", "src": ["自编 · 仿真卷补题"],
                "tag": tag, "origin": "extra",
            })
        for i, (t, pairs, tag) in enumerate(EW.WEB_MATCH):
            pools["Web"]["match"].append({
                "qid": "exam-web-m%02d" % (i + 1), "ty": "match", "t": clean(t), "o": [], "a": [],
                "L": [clean(l) for l, _ in pairs], "R_raw": [(clean(l), clean(r)) for l, r in pairs],
                "sub": None, "src": ["自编 · 仿真卷补题"], "tag": tag, "origin": "extra",
            })
        for i, (t, ans, tag) in enumerate(EW.WEB_LONG):
            pools["Web"]["long"].append({
                "qid": "exam-web-l%02d" % (i + 1), "ty": "long", "t": clean(t), "o": [],
                "a": [clean(ans)], "L": [], "R": [], "sub": "long", "src": ["自编 · 仿真卷补题"],
                "tag": tag, "origin": "extra",
            })
    stats = {s: {k: len(v) for k, v in pools[s].items()} for s in pools}
    return pools, stats


# ---------------------------------------------------------------- 选项打乱 / 配答案
NO_SHUFFLE = re.compile(r"(above|both|all of|none of|only [a-d]\b|a and b|a & b)")


def shuffle_single(item, rng):
    opts = list(item["o"])
    if len(set(opts)) < len(opts) or NO_SHUFFLE.search(" ".join(opts).lower()):
        return opts, item["a"][0]
    correct = LETTERS.index(item["a"][0])
    perm = list(range(len(opts)))
    rng.shuffle(perm)
    new_opts = [opts[i] for i in perm]
    return new_opts, LETTERS[perm.index(correct)]


def prepare_match(item, rng):
    """返回 (L, R_display, [每个 L 对应的字母])。自编题按 pairs 打乱 R；题库题保持原序并核对。"""
    if "R_raw" in item:
        pairs = item["R_raw"]
        r_order = list(range(len(pairs)))
        rng.shuffle(r_order)
        R = [pairs[i][1] for i in r_order]
        L = [pairs[i][0] for i in r_order] if False else [p[0] for p in pairs]
        ans = [LETTERS[r_order.index(i)] for i in range(len(pairs))]
        return L, R, ans
    return list(item["L"]), list(item["R"]), list(item["a"])


# ---------------------------------------------------------------- 分配（均匀分到 8 套）
def allocate(pools_by_bucket, quota, rng, log=None):
    """pools_by_bucket: {bucket: [items]}；quota: {bucket: [每套需要数]*8}。
    贪心：每题放到「同考点最少 -> 已装题量最少 -> 随机」的还缺题的卷里。"""
    assigned = [[] for _ in range(NUM_PAPERS)]
    rem = {b: list(quota[b]) for b in pools_by_bucket}
    for b, items in pools_by_bucket.items():
        if len(items) < sum(rem[b]):
            raise RuntimeError("题库不足: %s 需要 %d 只有 %d" % (b, sum(rem[b]), len(items)))
        items = list(items)
        rng.shuffle(items)
        for it in items:
            cands = [p for p in range(NUM_PAPERS) if rem[b][p] > 0]
            if not cands:
                break

            def score(p):
                tagc = sum(1 for x in assigned[p] if x["tag"] == it["tag"])
                simc = sum(1 for x in assigned[p] if similar(x["t"], it["t"], 0.6))
                return (simc, tagc, len(assigned[p]), rng.random())

            best = min(cands, key=score)
            assigned[best].append(it)
            rem[b][best] -= 1
        assert all(v == 0 for v in rem[b]), rem[b]
    if log is not None:
        log.append((b, len(items), sum(rem[b])))
    return assigned


def build_all(rng):
    pools, stats = build_pools()
    papers = {}
    for subject in ("Java", "Web"):
        P = pools[subject]
        S = STRUCT[subject]
        plan = {}
        # single
        need = {ty: cnt * NUM_PAPERS for ty, _, cnt, _, _ in S}
        plan["single"] = allocate({"single": P["single"]}, {"single": [need["single"] // NUM_PAPERS] * NUM_PAPERS}, rng)
        # blank
        plan["blank"] = allocate({"blank": P["blank"]}, {"blank": [need["blank"] // NUM_PAPERS] * NUM_PAPERS}, rng)
        # tf：按 True/False 平衡
        tf_t = [q for q in P["tf"] if q["a"][0] == "A"]
        tf_f = [q for q in P["tf"] if q["a"][0] == "B"]
        n_tf = dict((ty, cnt) for ty, _, cnt, _, _ in S)["tf"]
        # 题库判断题本身 T 多 F 少（Java 58T/28F，Web 41T/25F）：先按每卷各半取基准，再按库存把 F 调满、余量换成 T
        qf = [n_tf // 2] * NUM_PAPERS
        qt = [n_tf - x for x in qf]
        i = 0
        while sum(qf) > len(tf_f) and any(x > 0 for x in qf):
            j = i % NUM_PAPERS
            if qf[j] > 0:
                qf[j] -= 1
                qt[j] += 1
            i += 1
        i = 0
        while sum(qf) < min(len(tf_f), n_tf * NUM_PAPERS) and any(x < n_tf for x in qf):
            j = i % NUM_PAPERS
            if qf[j] < n_tf:
                qf[j] += 1
                qt[j] -= 1
            i += 1
        if sum(qt) > len(tf_t):
            raise RuntimeError("%s 判断题库存不足: 需 T %d 只有 %d" % (subject, sum(qt), len(tf_t)))
        a_t = allocate({"A": tf_t}, {"A": qt}, rng)
        a_f = allocate({"B": tf_f}, {"B": qf}, rng)
        plan["tf"] = [a_t[p] + a_f[p] for p in range(NUM_PAPERS)]
        # match / descriptive / essay / long
        for ty in ("match", "descriptive", "essay", "long"):
            if ty in P:
                per = dict((k, c) for k, _, c, _, _ in S)[ty]
                plan[ty] = allocate({ty: P[ty]}, {ty: [per] * NUM_PAPERS}, rng)

        papers[subject] = []
        for p in range(NUM_PAPERS):
            paper = {"subject": subject, "paper": p + 1, "sections": []}
            for ty, title, cnt, mark, instr in S:
                items = plan[ty][p]
                assert len(items) == cnt, (subject, ty, p, len(items))
                items = list(items)
                rng.shuffle(items)  # 卷内顺序再打乱
                rendered = []
                for it in items:
                    r = {"qid": it["qid"], "t": it["t"], "tag": it["tag"], "ty": ty, "origin": it["origin"],
                         "src": it["src"]}
                    if ty == "single":
                        opts, ans = shuffle_single(it, rng)
                        r["o"] = opts
                        r["a"] = [ans]
                    elif ty == "tf":
                        r["a"] = [it["a"][0]]
                    elif ty == "blank":
                        r["a"] = list(it["a"])
                    elif ty == "match":
                        L, R, ans = prepare_match(it, rng)
                        r["L"] = L
                        r["R"] = R
                        r["a"] = ans
                    else:
                        r["a"] = [it["a"][0]]
                    rendered.append(r)
                paper["sections"].append({"key": ty, "title": title, "marks": mark, "instr": instr,
                                          "items": rendered})
            papers[subject].append(paper)
    return papers, stats, pools


# ---------------------------------------------------------------- LaTeX 渲染
PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage[margin=2cm,top=1.7cm,bottom=2cm,headheight=14pt]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{array,tabularx,booktabs,multirow}
\usepackage{enumitem}
\usepackage{multicol}
\usepackage{xcolor}
\usepackage{fancyhdr}
\usepackage{lastpage}
\usepackage{needspace}
\usepackage{fvextra}
\usepackage[hidelinks]{hyperref}

\definecolor{headblue}{HTML}{1F4E79}
\definecolor{rulegray}{HTML}{8C8C8C}

\setlength{\parindent}{0pt}
\setlength{\parskip}{2pt}
\setlength{\emergencystretch}{3em}
\sloppy
\renewcommand{\arraystretch}{1.12}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textbf{__SUBJECT__} --- Final Examination (Mock Paper __N__)}
\fancyhead[R]{\small Shihezi University}
\fancyfoot[C]{\small Page \thepage\ of \pageref{LastPage}}
\renewcommand{\headrulewidth}{0.4pt}

\newcommand{\sectionhead}[1]{%
  \par\vspace{8pt plus 2pt minus 2pt}%
  \needspace{5\baselineskip}%
  \noindent{\large\bfseries #1}\par\vspace{2pt}%
  \vspace{2pt}\noindent\rule{\linewidth}{0.6pt}\par\vspace{3pt}%
}

\DefineVerbatimEnvironment{codeblock}{Verbatim}{fontsize=\small,breaklines=true,xleftmargin=1.6em,framesep=2.2mm,frame=leftline,rulecolor=\color{rulegray}}
"""


def is_code_line(line):
    s = line.strip()
    if not s:
        return False
    if s.startswith(("<", "</", "$", "$(", "//", "/*", "*/", "@", "}", ".", "#", "{", "'")):
        return True
    if re.search(r"[;{}]\s*(//.*)?$", s):
        return True
    if re.match(r"^(function|const|let|var|document|Vue|console|for|while|if|else|public|private|protected|"
                r"static|final|int|double|boolean|char|String|return|import|package|class|interface|enum|record|"
                r"try|catch|finally|throw|throws|System\.|new|abstract|void|this)\b", s) and ("(" in s or "=" in s or "{" in s):
        return True
    if re.match(r"^[A-Za-z_$][\w$.]*\(\)\s*(=|\(|\{)", s):
        return True
    return False


def answer_blocks(text):
    """把答案文本切成 ('text', str) / ('code', [lines]) 块。以 | 开头的行是代码行。"""
    raw_lines = []
    for ln in text.replace("\r\n", "\n").split("\n"):
        if ln.startswith("|"):
            ln = ln[1:]
            if ln.startswith(" "):
                ln = ln[1:]
        raw_lines.append(ln)
    blocks = []
    cur = None
    for ln in raw_lines:
        if ln.strip() == "":
            if cur:
                blocks.append(cur)
                cur = None
            continue
        code = is_code_line(ln)
        if code:
            if cur and cur[0] != "code":
                blocks.append(cur)
                cur = None
            if not cur:
                cur = ["code", []]
            cur[1].append(ln.rstrip())
        else:
            if cur and cur[0] != "text":
                blocks.append(cur)
                cur = None
            if not cur:
                cur = ["text", []]
            cur[1].append(ln.strip())
    if cur:
        blocks.append(cur)
    return blocks


def render_answer(text):
    out = []
    for kind, payload in answer_blocks(text):
        if kind == "text":
            out.append(esc(" ".join(payload)))
        else:
            body = "\n".join(payload)
            out.append("\\begin{codeblock}\n" + body + "\n\\end{codeblock}")
    return "\n\n\\smallskip\n".join(out)


def mcq_latex(num, item):
    opts = item["o"]
    lines = []
    lines.append("\\needspace{5\\baselineskip}")
    lines.append("\\item %s" % esc(item["t"]))
    n = len(opts)
    longest = max(len(x) for x in opts)
    letters = list(LETTERS[:n])
    if n == 4 and longest <= 40:
        cells = []
        for i, o in enumerate(opts):
            cells.append("\\textbf{(%s)}~%s" % (letters[i], esc(o)))
        lines.append("\\par\\vspace{1pt}\\noindent\\hspace*{2.2em}%")
        lines.append("\\begin{tabularx}{\\dimexpr\\linewidth-2.2em\\relax}{@{}X@{\\hspace{1.6em}}X@{}}")
        lines.append(cells[0] + " & " + cells[1] + " \\\\[1pt]")
        lines.append(cells[2] + " & " + cells[3])
        lines.append("\\end{tabularx}")
    else:
        lines.append("\\par\\vspace{1pt}\\noindent\\hspace*{2.2em}%")
        lines.append("\\begin{tabularx}{\\dimexpr\\linewidth-2.2em\\relax}{@{}X@{}}")
        for i, o in enumerate(opts):
            lines.append("\\textbf{(%s)}~%s%s" % (letters[i], esc(o), "\\\\[1pt]" if i < n - 1 else ""))
        lines.append("\\end{tabularx}")
    return "\n".join(lines)


def tf_latex(num, item):
    t = esc(item["t"])
    if (re.search(r"\(\s*true\s*[/,]\s*false\s*\)", item["t"], re.I)
            or re.search(r"\btrue\s+or\s+false\b", item["t"], re.I)):
        return "\\item %s\\hfill \\mbox{\\underline{\\hspace{0.9cm}}}" % t
    return ("\\item %s\\hfill \\mbox{\\textit{(True / False)}\\hspace{4mm}\\underline{\\hspace{0.9cm}}}"
            % t)


def blank_latex(num, item):
    t = strip_blank_hint(item["t"])
    if re.search(r"_{2,}", t):
        # 题干本身已有空线（如 "traversed using a ______ when ..."），不再追加下划线
        return "\\item %s" % esc(t)
    return "\\item %s\\hfill \\underline{\\hspace{2.9cm}}" % esc(t)


def match_latex(num, item):
    L, R, ans = item["L"], item["R"], item["a"]
    need = 4 + 2 * len(L)
    out = ["\\needspace{%d\\baselineskip}" % need,
           "\\item %s" % esc(item["t"]),
           "\\par\\vspace{1pt}\\noindent\\hspace*{2.2em}%",
           "\\begin{tabularx}{\\dimexpr\\linewidth-2.2em\\relax}{@{}p{0.31\\linewidth} c X@{}}",
           "\\textbf{Column A} & \\textbf{Answer} & \\textbf{Column B} \\\\ \\hline"]
    for i, l in enumerate(L):
        out.append("(%s)~%s & \\underline{\\hspace{0.75cm}} & \\textbf{%s.}~%s \\\\[2pt]"
                   % ("i ii iii iv v vi".split()[i], esc(l), LETTERS[i], esc(R[i])))
    out.append("\\end{tabularx}")
    return "\n".join(out)


def open_latex(num, item, marks, space_cm):
    return ("\\needspace{7\\baselineskip}\\item %s\\hfill \\textit{(%d mark%s)}\n\\par\\vspace{%.1fcm}"
            % (esc(item["t"]), marks, "" if marks == 1 else "s", space_cm))


def render_paper(paper):
    subject = paper["subject"]
    n = paper["paper"]
    S = STRUCT[subject]
    pre = PREAMBLE.replace("__SUBJECT__", SUBJECT_TITLE[subject]).replace("__N__", str(n))
    out = [pre]
    out.append("\\begin{document}")
    out.append("\\thispagestyle{fancy}")
    # 抬头
    out.append(r"""\begin{center}
{\large\bfseries SHIHEZI UNIVERSITY}\\[2pt]
{\normalsize School of Information Science and Technology \quad\textbullet\quad Software Engineering (NIIT)}\\[8pt]
{\Large\bfseries %s --- Final Examination}\\[3pt]
{\large\bfseries Mock Paper %d}\\[3pt]
{\small 2025--2026 Academic Year, Semester 1 \quad\textbullet\quad Time Allowed: 2 Hours \quad\textbullet\quad Total Marks: 100}
\end{center}
\vspace{2pt}
\noindent\begin{tabularx}{\linewidth}{@{}l@{\hspace{4pt}}X@{\hspace{14pt}}l@{\hspace{4pt}}X@{\hspace{14pt}}l@{\hspace{4pt}}X@{}}
Candidate Name: & \dotfill & Student ID: & \dotfill & Class: & \dotfill
\end{tabularx}
\vspace{4pt}
\noindent\rule{\linewidth}{0.8pt}
""" % (SUBJECT_TITLE[subject], n))
    total_q = sum(c for _, _, c, _, _ in S)
    if subject == "Java":
        sec_desc = ("six sections (Multiple Choice, Fill in the Blanks, True or False, Match the Following, "
                    "Descriptive Questions and Essay Questions)")
    else:
        sec_desc = ("five sections (Multiple Choice, Fill in the Blanks, True or False, Match the Following "
                    "and Long Questions)")
    out.append(r"""\section*{Instructions}
\begin{enumerate}[label=\textbf{\arabic*.},leftmargin=1.6em,itemsep=1pt,topsep=2pt]
\item Write your name, student ID and class in the spaces above.
\item This paper contains %s and %d questions in total. Answer \textbf{ALL} questions.
\item All answers must be written in \textbf{English}.
\item For Section~1 write the letter of the best answer; for Section~2 write the missing word on the blank line; for Section~3 write T or F; for Section~4 write the matching letter in the Answer column.
\item Marks for each section are shown in the table below. Show brief working or a short code example where a question asks for one.
\item Calculators, mobile phones and other electronic devices are not allowed.
\end{enumerate}
""" % (sec_desc, total_q))
    # 分值表
    rows = []
    total = 0
    for i, (ty, title, cnt, mark, instr) in enumerate(S, 1):
        m = cnt * mark
        total += m
        rows.append("%d & %s & %d & %d & %d \\\\" % (i, title, cnt, mark, m))
    out.append(r"""\begin{center}
\renewcommand{\arraystretch}{1.25}
\setlength{\tabcolsep}{4.5pt}
\begin{tabular}{@{}c l c c c@{}}
\hline
\textbf{Section} & \textbf{Question Type} & \textbf{No. of Questions} & \textbf{Marks per Question} & \textbf{Total Marks} \\
\hline
%s
\hline
\multicolumn{4}{@{}r@{}}{\textbf{Total}} & \textbf{%d} \\
\hline
\end{tabular}
\end{center}
{\footnotesize\itshape %s\par}
\vspace{4pt}
""" % ("\n".join(rows), total, MARK_NOTE[subject]))
    if total != 100:
        raise RuntimeError("总分不是 100: %s %d" % (subject, total))

    qno = 1
    for si, (ty, title, cnt, mark, instr) in enumerate(S, 1):
        sec_items = paper["sections"][si - 1]["items"]
        assert len(sec_items) == cnt
        out.append("\\sectionhead{Section %d. %s (%d questions, %d %s each, %d marks total)}"
                   % (si, title, cnt, mark, "mark" if mark == 1 else "marks", cnt * mark))
        out.append("\\noindent{\\itshape %s}\\par\\vspace{4pt}" % instr)
        out.append("\\begin{enumerate}[label=\\textbf{\\arabic*.},leftmargin=2.4em,itemsep=5pt,topsep=2pt,start=%d]" % qno)
        for it in sec_items:
            if ty == "single":
                out.append(mcq_latex(qno, it))
            elif ty == "blank":
                out.append(blank_latex(qno, it))
            elif ty == "tf":
                out.append(tf_latex(qno, it))
            elif ty == "match":
                out.append(match_latex(qno, it))
            elif ty == "descriptive":
                out.append(open_latex(qno, it, mark, 2.3 if mark <= 2 else 4.0))
            elif ty == "essay":
                out.append(open_latex(qno, it, mark, 5.2 if mark <= 4 else 6.0))
            elif ty == "long":
                out.append(open_latex(qno, it, mark, 5.6 if mark <= 5 else 6.2))
            qno += 1
        out.append("\\end{enumerate}")
    out.append("\\vspace{10pt}")
    out.append("\\begin{center}\\small\\itshape --- End of Question Paper ---\\end{center}")

    # ---------------- 答案册
    out.append("\\newpage")
    out.append("\\begin{center}")
    out.append("{\\Large\\bfseries Answer Key and Marking Guide}\\\\[3pt]")
    out.append("{\\large %s --- Mock Paper %d}\\\\" % (SUBJECT_TITLE[subject], n))
    out.append("{\\small Total: 100 marks \\quad\\textbullet\\quad For self-marking after a timed 2-hour attempt}")
    out.append("\\end{center}")
    out.append("\\vspace{4pt}")
    out.append("\\noindent{\\itshape Score strictly: award the marks only when the answer matches the key or is clearly equivalent in meaning. "
               "For code questions any correct working solution earns full marks.}\\par\\vspace{4pt}")
    qno = 1
    for si, (ty, title, cnt, mark, instr) in enumerate(S, 1):
        sec_items = paper["sections"][si - 1]["items"]
        out.append("\\sectionhead{Section %d. %s (%d $\\times$ %d = %d marks)}" % (si, title, cnt, mark, cnt * mark))
        if ty == "single":
            out.append("\\begin{tabularx}{\\linewidth}{@{}XXXX@{}}")
            cells = ["%d.~\\textbf{%s}" % (qno + k, it["a"][0]) for k, it in enumerate(sec_items)]
            for r in range(0, len(cells), 4):
                out.append(" & ".join(cells[r:r + 4]) + " \\\\[1pt]")
            out.append("\\end{tabularx}")
            # 附正确选项原文，防止核对时对不上
            out.append("\\par\\vspace{2pt}{\\small")
            for k, it in enumerate(sec_items):
                idx = LETTERS.index(it["a"][0])
                out.append("\\noindent %d.~%s\\par" % (qno + k, esc(it["o"][idx])))
            out.append("}")
        elif ty == "blank":
            out.append("\\begin{tabularx}{\\linewidth}{@{}XX@{}}")
            cells = []
            for k, it in enumerate(sec_items):
                ans = " / ".join(a.strip() for a in it["a"] if a.strip())
                cells.append("%d.~%s" % (qno + k, esc(ans)))
            for r in range(0, len(cells), 2):
                row = cells[r:r + 2]
                if len(row) == 1:
                    row.append("")
                out.append(" & ".join(row) + " \\\\[2pt]")
            out.append("\\end{tabularx}")
        elif ty == "tf":
            cells = ["%d.~\\textbf{%s} (%s)" % (qno + k, "T" if it["a"][0] == "A" else "F",
                                                 "True" if it["a"][0] == "A" else "False")
                     for k, it in enumerate(sec_items)]
            out.append("\\begin{tabularx}{\\linewidth}{@{}XX@{}}")
            for r in range(0, len(cells), 2):
                row = cells[r:r + 2]
                if len(row) == 1:
                    row.append("")
                out.append(" & ".join(row) + " \\\\[2pt]")
            out.append("\\end{tabularx}")
        elif ty == "match":
            for k, it in enumerate(sec_items):
                ans = ", ".join("(%s)~%s" % ("i ii iii iv v vi".split()[i], it["a"][i]) for i in range(len(it["L"])))
                out.append("\\noindent\\textbf{%d.} %s\\par" % (qno + k, ans))
                pairs = []
                for i, l in enumerate(it["L"]):
                    idx = LETTERS.index(it["a"][i])
                    pairs.append("%s $\\rightarrow$ %s" % (esc(l), esc(it["R"][idx])))
                out.append("{\\small\\itshape %s}\\par\\vspace{2pt}" % "; ".join(pairs))
        else:
            for k, it in enumerate(sec_items):
                out.append("\\needspace{4\\baselineskip}")
                out.append("\\noindent\\textbf{%d.} \\textit{(%d mark%s)}\\quad\\textbf{Model answer:}\\par"
                           % (qno + k, mark, "" if mark == 1 else "s"))
                out.append("\\begingroup\\leftskip=1.2em\\rightskip=0pt plus 1fil")
                out.append(render_answer(it["a"][0]))
                out.append("\\par\\endgroup\\vspace{5pt}")
        qno += cnt
    out.append("\\vfill")
    out.append("\\begin{center}\\small\\itshape --- End of Answer Key ---\\end{center}")
    out.append("\\end{document}")
    return "\n".join(out) + "\n"


def extra_questions_payload():
    """自编补题清单（bank-only 版剔除的题；保留完整题面与答案，便于日后恢复）。"""
    java, web = [], []
    for i, (t, pairs, tag) in enumerate(EJ.JAVA_MATCH):
        java.append({"qid": "exam-java-m%02d" % (i + 1), "ty": "match", "tag": tag,
                     "t": clean(t), "pairing": [{"left": clean(l), "right": clean(r)} for l, r in pairs]})
    for i, (t, ans, tag) in enumerate(EJ.JAVA_DESCRIPTIVE):
        java.append({"qid": "exam-java-d%02d" % (i + 1), "ty": "descriptive", "tag": tag,
                     "t": clean(t), "a": clean(ans)})
    for i, (t, ans, tag) in enumerate(EJ.JAVA_ESSAY):
        java.append({"qid": "exam-java-e%02d" % (i + 1), "ty": "essay", "tag": tag,
                     "t": clean(t), "a": clean(ans)})
    for i, (t, pairs, tag) in enumerate(EW.WEB_MATCH):
        web.append({"qid": "exam-web-m%02d" % (i + 1), "ty": "match", "tag": tag,
                    "t": clean(t), "pairing": [{"left": clean(l), "right": clean(r)} for l, r in pairs]})
    for i, (t, ans, tag) in enumerate(EW.WEB_LONG):
        web.append({"qid": "exam-web-l%02d" % (i + 1), "ty": "long", "tag": tag,
                    "t": clean(t), "a": clean(ans)})

    def summarize(items):
        c = Counter(x["ty"] for x in items)
        return {"total": len(items), "by_type": dict(c)}
    return {
        "description": "Self-authored supplementary questions (written only to fill gaps in the question bank). "
                       "They are EXCLUDED from the current bank-only mock papers; every paper now uses bank "
                       "questions only (past-paper / teacher / prediction).",
        "source": ["scripts/exam_extra_java.py", "scripts/exam_extra_web.py"],
        "status": "excluded_from_bank_only_papers",
        "excluded_in_edition": "bank-only (2026-12-26)",
        "restore_with": "python3 scripts/build_exam_papers.py --with-extra && python3 scripts/compile_exam_papers.py",
        "counts": {"Java": summarize(java), "Web": summarize(web)},
        "match_answer_rule": "Left item i in the listed order matches right item i in the listed order; "
                             "the paper shuffles Column B and derives the answer letters accordingly.",
        "questions": {"Java": java, "Web": web},
    }


def coverage_payload(papers, bank_pools):
    """题库覆盖情况：每科题库总题数、已进卷题数、逐题未覆盖清单（供查漏）。"""
    out = {}
    for subject in ("Java", "Web"):
        used = {}
        for paper in papers[subject]:
            for sec in paper["sections"]:
                for it in sec["items"]:
                    used[it["qid"]] = paper["paper"]
        items = []
        for ty, lst in bank_pools[subject].items():
            for it in lst:
                items.append(it)
        unused = [it for it in items if it["qid"] not in used]
        unused.sort(key=lambda x: (x["ty"], x["qid"]))
        by_ty = Counter(it["ty"] for it in unused)
        out[subject] = {
            "bank_total": len(items),
            "used_total": len(used),
            "coverage_pct": round(100.0 * len(used) / len(items), 1),
            "unused_total": len(unused),
            "unused_by_type": dict(by_ty),
            "unused": [{"qid": it["qid"], "ty": it["ty"], "t": it["t"]} for it in unused],
        }
    return out


def main():
    rng = random.Random(SEED)
    papers, stats, pools = build_all(rng)
    print("构建模式:", ACTIVE_MODE)
    print("题库池（%s）:" % ("题库原题" if ACTIVE_MODE == "bank-only" else "题库 + 自编"))
    for s in ("Java", "Web"):
        print(" ", s, stats[s])
    report = {
        "mode": ACTIVE_MODE,
        "edition": "bank-only: 题库原题（真题 / 教师题 / 预测题），零自编题" if ACTIVE_MODE == "bank-only"
                   else "with-extra: 结构图完整仿真版（含自编补题）",
        "seed": SEED,
        "struct": {sub: [{"key": ty, "title": title, "count": cnt, "marks": mark}
                         for ty, title, cnt, mark, _ in STRUCT[sub]] for sub in ("Java", "Web")},
        "papers": [],
        "pool_stats": stats,
        "extra_questions_file": "extra-questions.json",
        "coverage_file": "bank-coverage.json",
    }
    for subject in ("Java", "Web"):
        d = os.path.join(OUT_DIR, subject)
        os.makedirs(d, exist_ok=True)
        for paper in papers[subject]:
            tex = render_paper(paper)
            fn = os.path.join(d, "%s-Mock-Paper-%d.tex" % (subject, paper["paper"]))
            open(fn, "w", encoding="utf-8").write(tex)
            report["papers"].append(paper)
    os.makedirs(OUT_DIR, exist_ok=True)
    bank_pools, _ = build_pools(with_extra=False)
    report["bank_coverage"] = coverage_payload(papers, bank_pools)
    json.dump(report, open(os.path.join(OUT_DIR, "_selection.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    extra = extra_questions_payload()
    json.dump(extra, open(os.path.join(OUT_DIR, "extra-questions.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    json.dump(report["bank_coverage"], open(os.path.join(OUT_DIR, "bank-coverage.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    # 统计摘要
    for subject in ("Java", "Web"):
        qids = []
        for paper in papers[subject]:
            for sec in paper["sections"]:
                for it in sec["items"]:
                    qids.append(it["qid"])
        c = Counter(qids)
        dup = {k: v for k, v in c.items() if v > 1}
        tags = Counter(it["tag"] for paper in papers[subject] for sec in paper["sections"] for it in sec["items"])
        cov = report["bank_coverage"][subject]
        print("%s: 共 %d 题，重复 qid %d 个；考点标签 %d 种；覆盖题库 %d/%d (%.1f%%)，未覆盖 %d 题"
              % (subject, len(qids), len(dup), len(tags), cov["used_total"], cov["bank_total"],
                 cov["coverage_pct"], cov["unused_total"]))
    print("自编剔除:", extra["counts"])
    print("输出目录:", OUT_DIR)


if __name__ == "__main__":
    main()
