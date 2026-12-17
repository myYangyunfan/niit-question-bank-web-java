#!/usr/bin/env python3
"""给平台真题中「官方未公布答案」的题目补参考答案 + 理由。

来源：raw-questions-2026-12-16.json 里 4676/4705/4803 三场 Java 考试（去重 40 题）
answers 为空。本脚本按 questionId 定位题干，写入 refAnswers / refWhy 字段，
供 build_bank_v2.py 在重建刷题页时标成「参考答案·官方未公布」。

可重复运行（幂等）。
"""
import html
import json
import os
import re

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
RAW = os.path.join(BASE, "raw-questions-2026-12-16.json")

# questionId -> (答案字母, 理由)
# 每题与 Java 课件原文 / 语法规则核对过；也与本人当时的 userAnswers 全部一致。
REF = {
    58676: ("B", "数组适用于元素个数已知且同类型的场景（PPT 原文：when the number of values is known）；声明时即固定长度。"),
    58677: ("B", "第二科 = 下标 1（下标从 0 开始）：marks[1] = 38 < 40。marks[4] 会越界。"),
    58678: ("A", "二维数组先行后列：marks[1] 是第 2 行 {80, 90}，再取 [0] 得 80。"),
    58679: ("C", "数组长度已知时用 for 循环按下标遍历最合适（PPT：for loop when number of repetitions is known）。"),
    58680: ("A", "Arrays.sort 升序后最大值在末尾 marks[marks.length - 1]；marks[marks.length] 越界。"),
    58681: ("C", "去首尾空格 + 忽略大小写比较：department.trim().equalsIgnoreCase(\"CSE\")。"),
    58682: ("C", "文本转 double 用 Double.parseDouble(\"82.5\")；Integer.parseInt 不接受小数、Boolean 也不对。"),
    58695: ("D", "super 用于调用父类构造器/访问父类成员；this 指当前对象，extends 只是声明继承。"),
    58683: ("A", "2026-07-15 → 15-Jul-2026 即 两位日-英文月缩写-四位年 = dd-MMM-yyyy。"),
    58684: ("D", "多行 SQL/JSON 文本用 Text Block（\"\"\" … \"\"\"）。"),
    58685: ("B", "String.matches(regex) 判断整个字符串是否匹配正则。"),
    58686: ("B", "「类是创建对象的结构/模板」表述正确 → True。"),
    58687: ("D", "同一个类中多个同名、参数列表不同的构造器 = 构造器重载（Constructor overloading）。"),
    58688: ("C", "把数据与操作数据的方法放在一起并控制访问 = 封装（Encapsulation）。"),
    58689: ("C", "同名、参数列表不同 → 方法重载（Method Overloading），不是重写。"),
    58690: ("C", "多态：父类引用指向子类对象，运行时调用被重写的方法，输出随实际对象类型而变。"),
    58691: ("C", "new 运算符用于创建对象。"),
    58692: ("A", "private 仅本类可见；default 同包、protected 同包+子类、public 全局。"),
    58693: ("A", "extends 继承类；implements 用于实现接口。"),
    58694: ("A", "跨包读取另一类的 private 字段应通过 public getter，而不是破坏封装改可见性。"),
    60189: ("A", "固定一组常量值（APPROVED/REJECTED/UNDER_REVIEW）用 enum 最合适。"),
    60190: ("C", "sealed class 的作用是限制哪些类可以继承它。"),
    60191: ("A", "多个字段聚合成一个不可变结果对象 → record 最简洁。"),
    60192: ("D", "int → double 属于宽化基本类型转换（widening primitive conversion），无需显式强转。"),
    60193: ("A", "声明在方法体内的类叫局部类（Local class）。"),
    60194: ("A", "A 说 enum 是 flexible set 错（enum 是 fixed set）；B「值来自已知列表」对 → false, true。"),
    60208: ("A", "finally 放清理代码，无论是否发生异常都会执行（除 System.exit 等特例）。"),
    60195: ("D", "在层/组件之间传递数据的对象 = Data Transfer Object（DTO）。"),
    60196: ("A", "sealed class + permits 精确列出允许的子类。"),
    60197: ("D", "instanceof 模式匹配：value instanceof StudentSummary summary，判断并绑定变量。"),
    60198: ("B", "先用 instanceof 判断类型再调用子类方法，避免 ClassCastException。"),
    60199: ("D", "文本含字母时 parseInt 会抛 NumberFormatException。"),
    60200: ("C", "try 块包含可能抛出异常的代码；catch 负责处理。"),
    60201: ("B", "throw 手动抛出异常对象；throws 只用于方法声明的异常列表。"),
    60202: ("B", "try-with-resources 会自动关闭声明的资源。"),
    60203: ("A", "Optional 表示一个值可能存在也可能缺失。"),
    60204: ("D", "JUnit 5 用 assertEquals 断言两个值相等。"),
    60205: ("D", "78.8 ≥ 50 应返回 \"Approved\"，最直接断言 assertEquals(\"Approved\", decision)。"),
    60206: ("C", "可能查不到 → 返回 Optional<String> 明确表示值可能缺失。"),
    60207: ("C", "BufferedReader 需关闭 → 用 try-with-resources 自动 close。"),
}


def norm(t):
    t = (t or "").strip()
    for _ in range(2):
        t = html.unescape(t)
    t = re.sub(r"<br\s*/?>", " ", t, flags=re.I)
    return re.sub(r"\s+", " ", t).strip()


def main():
    with open(RAW, encoding="utf-8") as f:
        raw = json.load(f)

    # questionId -> norm 题干（取出现过的任意一条）
    qid_title = {}
    for eid, qs in raw.items():
        for q in qs:
            qid = q.get("questionId")
            if qid is not None and qid not in qid_title:
                qid_title[qid] = norm(q.get("title"))

    title_ref = {}
    for qid, (ans, why) in REF.items():
        t = qid_title.get(qid)
        if not t:
            raise SystemExit(f"questionId {qid} 不在 raw 数据中")
        title_ref[t] = (ans, why)

    # 给所有「无官方答案」的同类题打上 refAnswers/refWhy
    touched = 0
    missing = set()
    for eid, qs in raw.items():
        for q in qs:
            has_ans = bool([a for a in (q.get("answers") or []) if a and a.strip()])
            t = norm(q.get("title"))
            if has_ans or not t:
                continue
            if t in title_ref:
                ans, why = title_ref[t]
                q["refAnswers"] = [ans]
                q["refWhy"] = why
                touched += 1
            else:
                missing.add(t[:80])

    with open(RAW, "w", encoding="utf-8") as f:
        json.dump(raw, f, ensure_ascii=False, indent=1)

    # 校验：合并口径下（同题干任一场有官方答案即算有答案）缺答案的题应全部被覆盖
    by_title = {}
    for eid, qs in raw.items():
        for q in qs:
            t = norm(q.get("title"))
            if not t:
                continue
            has_ans = bool([a for a in (q.get("answers") or []) if a and a.strip()])
            by_title.setdefault(t, {"official": False, "ref": False})
            if has_ans:
                by_title[t]["official"] = True
            if q.get("refAnswers"):
                by_title[t]["ref"] = True

    need = [t for t, v in by_title.items() if not v["official"]]
    uncovered = [t for t in need if not by_title[t]["ref"]]
    print(f"已补参考答案：{touched} 条记录；合并后无官方答案题 {len(need)} 道，未覆盖 {len(uncovered)} 道")
    if uncovered:
        for m in uncovered[:5]:
            print("  缺:", m[:120])
        raise SystemExit("还有无答案题未覆盖参考答案")


if __name__ == "__main__":
    main()
