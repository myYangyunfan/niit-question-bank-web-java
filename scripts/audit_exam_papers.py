# -*- coding: utf-8 -*-
"""审计 16 套仿真卷：题量/分值/答案合法性/与题库逐题一致/跨卷不重题/纯英文/tex 与 PDF 产出。
用法：python3 scripts/audit_exam_papers.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_exam_papers as B  # noqa: E402
import exam_extra_java as EJ  # noqa: E402
import exam_extra_web as EW  # noqa: E402

BASE = os.path.join(ROOT, "exam-papers")
LETTERS = B.LETTERS
CJK = re.compile(r"[\u4e00-\u9fff]")

errors = []
warns = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warns.append(msg)


def bank_index():
    data = B.load_bank()
    idx = {}
    for sub in data["subjects"]:
        for q in sub["items"]:
            idx[(sub["key"], str(q.get("qid")))] = q
    return idx


def main():
    sel = json.load(open(os.path.join(BASE, "_selection.json"), encoding="utf-8"))
    mode = sel.get("mode", "with-extra")
    B.STRUCT = B.STRUCTS[mode]
    bank = bank_index()
    papers = sel["papers"]
    by_key = {}
    for p in papers:
        by_key[(p["subject"], p["paper"])] = p
    print("审计模式: %s（%s）" % (mode, sel.get("edition", "")))

    # 1. 结构 / 分值 / 题量
    for p in papers:
        sub = p["subject"]
        S = B.STRUCT[sub]
        if len(p["sections"]) != len(S):
            err("%s P%d 分节数 %d != %d" % (sub, p["paper"], len(p["sections"]), len(S)))
        total = 0
        nq = 0
        for sec, (ty, title, cnt, mark, instr) in zip(p["sections"], S):
            if sec["key"] != ty:
                err("%s P%d 节 %s != %s" % (sub, p["paper"], sec["key"], ty))
            if len(sec["items"]) != cnt:
                err("%s P%d %s 题量 %d != %d" % (sub, p["paper"], ty, len(sec["items"]), cnt))
            for it in sec["items"]:
                if it["ty"] != ty:
                    err("%s P%d %s 题型不符 %s" % (sub, p["paper"], it["qid"], it["ty"]))
            total += cnt * mark
            nq += cnt
        if total != 100:
            err("%s P%d 总分 %d != 100" % (sub, p["paper"], total))
        exp_nq = sum(c for _, _, c, _, _ in S)
        if nq != exp_nq:
            err("%s P%d 题数 %d != %d" % (sub, p["paper"], nq, exp_nq))

    # 2. 跨卷不重题（qid 与题干）
    for sub in ("Java", "Web"):
        seen_q = {}
        seen_t = {}
        for p in [x for x in papers if x["subject"] == sub]:
            for sec in p["sections"]:
                for it in sec["items"]:
                    qid = it["qid"]
                    if qid in seen_q:
                        err("重复 qid %s：P%d 与 P%d" % (qid, seen_q[qid], p["paper"]))
                    seen_q[qid] = p["paper"]
                    k = B.norm_text(it["t"])
                    if k in seen_t:
                        err("重复题干 %s：P%d 与 P%d (%s)" % (sub, seen_t[k][0], p["paper"], qid))
                    seen_t[k] = (p["paper"], qid)
        if len(set(seen_q)) != len(seen_q):
            err("%s 有重复 qid" % sub)

    # 卷内近似重复题
    for p in papers:
        items = [it for sec in p["sections"] for it in sec["items"]]
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                if B.similar(items[i]["t"], items[j]["t"], 0.72):
                    warn("%s P%d 卷内近似重复：%s / %s" % (p["subject"], p["paper"], items[i]["qid"], items[j]["qid"]))

    # 2.5 bank-only 模式：绝不允许出现自编题；核对剔除清单与覆盖率 JSON
    if mode == "bank-only":
        for p in papers:
            for sec in p["sections"]:
                for it in sec["items"]:
                    if it.get("origin") != "bank" or str(it["qid"]).startswith("exam-"):
                        err("%s P%d %s 非题库原题（bank-only 应剔除自编题）" % (p["subject"], p["paper"], it["qid"]))
        efn = os.path.join(BASE, "extra-questions.json")
        if not os.path.exists(efn):
            err("缺少 extra-questions.json（自编题剔除清单）")
        else:
            ej = json.load(open(efn, encoding="utf-8"))
            for sub, n_expect in (("Java", len(EJ.JAVA_MATCH) + len(EJ.JAVA_DESCRIPTIVE) + len(EJ.JAVA_ESSAY)),
                                  ("Web", len(EW.WEB_MATCH) + len(EW.WEB_LONG))):
                got = len(ej.get("questions", {}).get(sub, []))
                if got != n_expect:
                    err("extra-questions.json %s 自编题数 %d != %d" % (sub, got, n_expect))
        cfn = os.path.join(BASE, "bank-coverage.json")
        if not os.path.exists(cfn):
            err("缺少 bank-coverage.json（题库覆盖记录）")
        else:
            cov = json.load(open(cfn, encoding="utf-8"))
            for sub in ("Java", "Web"):
                c = cov.get(sub) or {}
                if not c:
                    err("bank-coverage.json 缺 %s" % sub)
                    continue
                if c["used_total"] + c["unused_total"] != c["bank_total"]:
                    err("bank-coverage.json %s 计数不平：%d + %d != %d"
                        % (sub, c["used_total"], c["unused_total"], c["bank_total"]))
                used_q = set()
                for p in papers:
                    if p["subject"] != sub:
                        continue
                    for sec in p["sections"]:
                        for it in sec["items"]:
                            used_q.add(it["qid"])
                if c["used_total"] != len(used_q):
                    err("bank-coverage.json %s 已用数 %d != 卷面实际 %d" % (sub, c["used_total"], len(used_q)))
                un = [x["qid"] for x in c.get("unused", [])]
                if len(un) != len(set(un)) or used_q & set(un):
                    err("bank-coverage.json %s 未覆盖清单有重复或与已用题冲突" % sub)

    # 3. 逐题答案合法性与题库一致性
    override_q = set(EW.WEB_OVERRIDES) | set(EJ.JAVA_OVERRIDES)
    for p in papers:
        sub = p["subject"]
        for sec in p["sections"]:
            ty = sec["key"]
            for it in sec["items"]:
                qid = it["qid"]
                blob = it["t"] + " ".join(it.get("o", [])) + " ".join(it.get("a", [])) + " ".join(it.get("L", [])) + " ".join(it.get("R", []))
                if CJK.search(blob):
                    err("%s P%d %s 含中文" % (sub, p["paper"], qid))
                if not it["t"].strip():
                    err("%s P%d %s 题干为空" % (sub, p["paper"], qid))
                if ty == "single":
                    o = it["o"]
                    if len(o) < 3 or len(set(o)) != len(o):
                        err("%s P%d %s 选项异常" % (sub, p["paper"], qid))
                    if it["a"][0] not in LETTERS[:len(o)]:
                        err("%s P%d %s 答案字母越界" % (sub, p["paper"], qid))
                    for opt in o:
                        if re.search(r"\.\s+[a-z]+\.\s*$", opt) or re.search(r"\b(is|are|to|or|and|the)\s*$", opt):
                            err("%s P%d %s 选项疑似被截断：%r" % (sub, p["paper"], qid, opt))
                elif ty == "tf":
                    if it["a"][0] not in ("A", "B"):
                        err("%s P%d %s TF 答案异常" % (sub, p["paper"], qid))
                elif ty == "match":
                    L, R, a = it["L"], it["R"], it["a"]
                    if len(L) != len(R) or len(L) < 3:
                        err("%s P%d %s 配对数量异常" % (sub, p["paper"], qid))
                    if sorted(a) != sorted(LETTERS[:len(L)]) or len(set(R)) != len(R):
                        err("%s P%d %s 配对答案非全排列" % (sub, p["paper"], qid))
                elif ty == "blank":
                    if not it["a"] or not it["a"][0].strip():
                        err("%s P%d %s 填空答案为空" % (sub, p["paper"], qid))
                else:
                    if not it["a"] or len(it["a"][0].split()) < 5:
                        err("%s P%d %s 主答答案过短/为空" % (sub, p["paper"], qid))

                # 与题库逐题核对（无覆盖的题库题）
                if it.get("origin") != "bank" or qid in override_q:
                    continue
                q = bank.get((sub, qid))
                if q is None:
                    err("题库中找不到 %s" % qid)
                    continue
                bq = {"t": B.clean(q.get("t") or ""), "o": [B.clean(x) for x in (q.get("o") or [])],
                      "a": [B.clean(x) for x in (q.get("a") or [])],
                      "L": [B.clean(x) for x in (q.get("L") or [])],
                      "R": [B.clean(x) for x in (q.get("R") or [])]}
                if B.norm_text(bq["t"]) != B.norm_text(it["t"]):
                    err("%s 题干被改动（题库不一致）" % qid)
                if ty == "single":
                    if sorted(bq["o"]) != sorted(it["o"]):
                        err("%s 选项集合与题库不一致" % qid)
                    correct_bank = bq["o"][LETTERS.index(bq["a"][0])]
                    correct_paper = it["o"][LETTERS.index(it["a"][0])]
                    if correct_bank != correct_paper:
                        err("%s 打乱选项后答案字母指向错误选项（%r != %r）" % (qid, correct_paper, correct_bank))
                elif ty == "tf":
                    if it["a"] != bq["a"]:
                        err("%s TF 答案与题库不一致" % qid)
                elif ty == "blank":
                    if it["a"] != bq["a"]:
                        err("%s 填空答案与题库不一致" % qid)
                elif ty == "match":
                    if it["L"] != bq["L"] or sorted(it["R"]) != sorted(bq["R"]):
                        err("%s 配对内容与题库不一致" % qid)
                    for i, L in enumerate(it["L"]):
                        orig_i = bq["L"].index(L)
                        orig_letter = bq["a"][orig_i]
                        orig_r = bq["R"][LETTERS.index(orig_letter)]
                        new_r = it["R"][LETTERS.index(it["a"][i])]
                        if orig_r != new_r:
                            err("%s 配应对应关系被破坏 (%s -> %r vs %r)" % (qid, L, new_r, orig_r))
                elif ty in ("descriptive", "essay", "long"):
                    bt = B.clean("\n".join(q.get("a") or []))
                    if bt != it["a"][0] and bt[:1].upper() + bt[1:] != it["a"][0]:
                        err("%s 主答答案文本与题库不一致" % qid)

    # 4. TF 平衡（题库 T/F 本身倾斜：Java 58T/28F、Web 41T/25F；bank-only 版为保证 F 题全被覆盖，
    #    单卷允许 T 多于 F，最多差 4；差 2~4 记入提示，不报错）
    skew = []
    for p in papers:
        tf = [it for sec in p["sections"] if sec["key"] == "tf" for it in sec["items"]]
        t = sum(1 for x in tf if x["a"][0] == "A")
        f = len(tf) - t
        if abs(t - f) > 4:
            err("%s P%d TF 不平衡 T=%d F=%d" % (p["subject"], p["paper"], t, f))
        elif abs(t - f) > 1:
            skew.append("%s P%d(T%d/F%d)" % (p["subject"], p["paper"], t, f))
    if skew:
        warn("TF 答案按题库库存倾斜（T 偏多）：" + " ".join(skew))

    # 5. tex 检查
    for p in papers:
        sub, n = p["subject"], p["paper"]
        stem = "%s-Mock-Paper-%d" % (sub, n)
        tex_fn = os.path.join(BASE, sub, stem + ".tex")
        if not os.path.exists(tex_fn):
            err("缺少 %s" % tex_fn)
            continue
        tex = open(tex_fn, encoding="utf-8").read()
        if "Answer Key and Marking Guide" not in tex:
            err("%s 缺少答案册" % stem)
        head, key = tex.split("Answer Key and Marking Guide", 1)
        nq = sum(len(s["items"]) for s in p["sections"])
        n_items_head = sum(len(re.findall(r"\\item ", seg))
                           for seg in re.split(r"\\sectionhead\{", head)[1:])
        if n_items_head != nq:
            err("%s 试卷部分 \\item 数 %d != %d" % (stem, n_items_head, nq))
        # 答案册里每个选择题的字母
        qno = 1
        for sec in p["sections"]:
            for it in sec["items"]:
                if sec["key"] == "single":
                    s = "%d.~\\textbf{%s}" % (qno, it["a"][0])
                    if s not in key:
                        err("%s 答案册缺选择题 %d" % (stem, qno))
                qno += 1
        # 题干/答案文本过长溢出检查已由编译日志负责；这里检查是否残留 markdown 管道或未转义
        if "\u2588" in tex:
            err("%s 含异常字符" % stem)
        # PDF 产物
        pdf = os.path.join(BASE, "pdf", stem + ".pdf")
        if not os.path.exists(pdf) or os.path.getsize(pdf) < 20000:
            err("%s 缺少 PDF 产物" % stem)
        log_fn = os.path.join(BASE, "build", stem + ".log")
        if os.path.exists(log_fn):
            lt = open(log_fn, encoding="utf-8", errors="ignore").read()
            over = [l for l in lt.splitlines() if l.startswith("Overfull") and "too wide" in l]
            if over:
                warn("%s 有 %d 条 Overfull 警告" % (stem, len(over)))

    # 6. 覆盖统计
    print("=== 题量 / 来源 / 考点覆盖 ===")
    for sub in ("Java", "Web"):
        ps = [x for x in papers if x["subject"] == sub]
        all_items = [it for p in ps for sec in p["sections"] for it in sec["items"]]
        orig = {}
        for it in all_items:
            o = it.get("origin")
            src = " ".join(it.get("src") or [])
            if o == "extra":
                k = "自编补题"
            elif src and ("SHZU" in src or "Grade 25" in src or "G25" in src or "MonthlyExam" in src):
                k = "真题"
            elif str(it["qid"]).startswith("tchr"):
                k = "教师题"
            else:
                k = "预测题"
            orig[k] = orig.get(k, 0) + 1
        tags = {}
        for it in all_items:
            tags[it["tag"]] = tags.get(it["tag"], 0) + 1
        print("%s: 共 %d 题 (8 套)  来源=%s" % (sub, len(all_items), orig))
        print("     考点标签 %d 种: %s" % (len(tags), ", ".join("%s×%d" % kv for kv in sorted(tags.items(), key=lambda x: -x[1]))))
        # 每套标签覆盖
        for p in ps:
            pt = sorted({it["tag"] for sec in p["sections"] for it in sec["items"]})
            print("     P%d 标签 %d 种" % (p["paper"], len(pt)))
        # 未用到的池
        used = {it["qid"] for it in all_items}
        for ty, items in sel["pool_stats"][sub].items():
            pass

    print("\n=== 审计结果 ===")
    print("错误 %d 条" % len(errors))
    for e in errors[:40]:
        print("  [ERR]", e)
    print("提示 %d 条" % len(warns))
    for w in warns[:30]:
        print("  [WARN]", w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
