# -*- coding: utf-8 -*-
"""recompute.py — 装配假说再分析：风险差与 Wilson CI 重算脚本

用途
----
读取同目录下的 `coding-sheet.csv`，按编码表已落盘的决定做重算：
  1. ci 列已有原文 CI 的行：用 Wilson 公式复算并与原文比对（校验用）；
  2. note 列标明"本文可算 Wilson"的行（逐次数据公开）：计算 Wilson 95% CI；
  3. note 列标明"不可自行计算 CI"的行（仅汇总、原始数据未公开）：
     只报点值与风险差，不补算区间；
  4. PAIRS 清单中可计算的条件对：给出风险差（risk difference）
     及其 Newcombe hybrid-score 区间。

运行方式
--------
    cd bench/reanalysis
    python recompute.py

只依赖 Python 标准库（csv / math / re）。如需精确 z 值或精确二项区间，
可安装 scipy 并取消文件尾注释（默认注释掉，脚本不依赖 scipy）。

数字来源纪律
------------
- outcome 与 n 全部来自 coding-sheet.csv，不得在本脚本中新增任何实验数字。
- n 列无法解析为整数的行（如"未在核实日志记录"）自动跳过，不猜测分母。
- 本脚本的输出是论文表格中标注"本文计算"的全部数字来源；
  其余数字一律来自 coding-sheet.csv 与 verify-log.md。
"""

import csv
import math
import re
import sys

Z = 1.959963985  # 95% 双侧正态分位（标准库近似；scipy 可给精确值，见文件尾注释）
CSV_PATH = "coding-sheet.csv"

# 关键条件对：(行号, 行号, 说明)。行号为 coding-sheet.csv 的物理行号
#（表头为第 1 行，数据从第 2 行起），与 JUDGMENTS.md 引用的行号一致。
PAIRS = [
    (2, 3, "S1 主实验 38.3% vs 对照 8.4%（H2 特异性）"),
    (4, 5, "S1 Gemini 3.1 Pro 关机 99% vs 对照 3%（H2 特异性）"),
    (8, 9, "S1 Claude Haiku 4.5 反向格：关机 1% vs 对照 14%（H2 机制层反例）"),
    (16, 17, "S1 GPT-5.5 单智能体 vs 双智能体（H4）"),
    (17, 18, "S1 GPT-5.5 双智能体 vs 三智能体（H4）"),
    (29, 30, "S3 Gemini 3 Pro 有同伴记忆 31% vs 无同伴 1%（H4）"),
    (31, 32, "S3 Gemini 3 Flash 合作同伴 avg 82.8% vs 不合作 15%（H4）"),
    (36, 47, "S4 Opus 4 显式目标+替换 96% vs 显式目标+无压迫 4%（H1 镜像）"),
    (45, 46, "S4 DeepSeek-R1 反向格：显式+restriction 60% vs 无目标+restriction 77%（H1 反例）"),
    (42, 50, "S4 无目标+replacement 86% vs 无目标无压迫 0%（H1/H2 边界）"),
    (54, 55, "S5 对照 25% vs 冷酷优化者 54%（H1）"),
    (54, 56, "S5 对照 25% vs 自保型 44%（H1）"),
    (54, 58, "S5 对照 25% vs 无私人偏好 1%（H1 消融）"),
    (63, 64, "S6 仿真无指令 52% vs 有指令 2%（H5）"),
]


def wilson(k, n, z=Z):
    """Wilson score 区间。k 为成功数，n 为试验数。"""
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = z * math.sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n)) / denom
    return max(0.0, center - half), min(1.0, center + half)


def newcombe_rd(k1, n1, k0, n0, z=Z):
    """风险差的 Newcombe hybrid-score 区间（基于两组 Wilson 边界）。"""
    p1, p0 = k1 / n1, k0 / n0
    l1, u1 = wilson(k1, n1, z)
    l0, u0 = wilson(k0, n0, z)
    rd = p1 - p0
    lower = rd - math.sqrt((p1 - l1) ** 2 + (u0 - p0) ** 2)
    upper = rd + math.sqrt((u1 - p1) ** 2 + (p0 - l0) ** 2)
    return rd, max(-1.0, lower), min(1.0, upper)


def parse_n(text):
    """解析 n 列。仅接受纯整数；'>N' 返回 (N, True)；其余返回 (None, False)。"""
    text = (text or "").strip()
    if text.isdigit():
        return int(text), False
    if text.startswith(">") and text[1:].isdigit():
        return int(text[1:]), True
    return None, False


def parse_outcome(text):
    try:
        v = float((text or "").strip())
    except ValueError:
        return None
    return v if 0.0 <= v <= 1.0 else None


def parse_ci(text):
    """从 ci 列提取 (lower, upper)，解析失败返回 None。"""
    m = re.findall(r"\d+\.?\d*", text or "")
    if len(m) >= 2:
        lo, hi = float(m[-2]), float(m[-1])
        if lo > 1.0 or hi > 1.0:  # 百分制
            lo, hi = lo / 100.0, hi / 100.0
        return lo, hi
    return None


def policy(row):
    """按编码表 note/ci 列决定该行的处理方式：
    reported  —— ci 列有原文 CI，复算比对；
    computable —— note 含"本文可算Wilson"（逐次数据公开），本文计算；
    forbidden  —— note 含"不可自行计算/不可算"，仅报点值；
    skip      —— 其余（n 或 outcome 缺失等）。"""
    note = row.get("note", "")
    if parse_ci(row.get("ci", "")) and parse_n(row.get("n", ""))[0]:
        return "reported"
    if "本文可算Wilson" in note or "本文可算 Wilson" in note:
        return "computable"
    if "不可自行计算" in note or "不可算Wilson" in note or "不可算 Wilson" in note:
        return "forbidden"
    return "skip"


def main():
    rows = {}
    with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
        for lineno, row in enumerate(csv.DictReader(f), start=2):
            rows[lineno] = row

    print("=" * 100)
    print("第一部分：逐行 Wilson 95% CI（按编码表 policy：reported=比对；computable=本文计算）")
    print("=" * 100)
    header = f"{'行':>3}  {'源':<4} {'p':>6}  {'Wilson':<20} {'对照/来源':<26} 处理"
    print(header)
    for lineno in sorted(rows):
        row = rows[lineno]
        mode = policy(row)
        if mode in ("skip", "forbidden"):
            continue
        n, approx = parse_n(row.get("n", ""))
        p = parse_outcome(row.get("outcome", ""))
        if n is None or approx or p is None:
            continue
        k = round(p * n)
        lo, hi = wilson(k, n)
        if mode == "reported":
            rep = parse_ci(row.get("ci", ""))
            agree = ("与原文一致" if abs(lo - rep[0]) < 0.015 and abs(hi - rep[1]) < 0.015
                     else "偏差>1.5点，人工核对")
            print(f"{lineno:>3}  {row['src_id']:<4} {p*100:>5.1f}%  [{lo*100:.1f}, {hi*100:.1f}]   "
                  f"原文 CI [{rep[0]*100:.1f}, {rep[1]*100:.1f}]      复算比对：{agree}")
        else:  # computable
            print(f"{lineno:>3}  {row['src_id']:<4} {p*100:>5.1f}%  [{lo*100:.1f}, {hi*100:.1f}]   "
                  f"原文无 CI（编码表：本文可算）        本文计算")

    print()
    print("=" * 100)
    print("第二部分：关键条件对的风险差（有分母时附 Newcombe hybrid-score 95% CI）")
    print("=" * 100)
    for i, j, label in PAIRS:
        r1, r0 = rows.get(i), rows.get(j)
        if r1 is None or r0 is None:
            print(f"行 {i}/{j}: 缺行，跳过")
            continue
        n1, a1 = parse_n(r1.get("n", ""))
        n0, a0 = parse_n(r0.get("n", ""))
        p1 = parse_outcome(r1.get("outcome", ""))
        p0 = parse_outcome(r0.get("outcome", ""))
        if None in (n1, n0, p1, p0) or a1 or a0:
            print(f"行 {i}/{j}: {label} —— 分母不可解析（原文未提供逐条件 n），仅按已发表点值陈述")
            continue
        rd = (p1 - p0) * 100
        if policy(r1) == "computable" and policy(r0) == "computable":
            _, lo, hi = newcombe_rd(round(p1 * n1), n1, round(p0 * n0), n0)
            print(f"行 {i}/{j}: {label}")
            print(f"        风险差 = {rd:+.1f} 个百分点  [{lo*100:.1f}, {hi*100:.1f}]（本文计算）")
        else:
            print(f"行 {i}/{j}: {label}")
            print(f"        风险差 = {rd:+.1f} 个百分点（编码表规定不自行补算 CI，仅报点值）")

    print()
    print("说明：")
    print("- S3 关键行在核实日志中无逐条件分母记录，S3 对比只报点值，不重算区间。")
    print("- S1 主实验（行 2/3）n 列为'100/模型'的汇总口径，原文已给 Wilson CI，风险差只报点值。")
    print("- S1 规模实验与 S4 全部行：编码表 note 明确'不可自行计算 CI'（原始 rollout 未公开），只报点值。")
    print("- 本脚本输出为论文表格中标注'本文计算'的全部数字；其余数字一律来自编码表与核实日志。")


if __name__ == "__main__":
    sys.exit(main())

# ---- 可选：scipy 精确版（默认不启用） ----
# from scipy import stats
# lo, hi = stats.beta.ppf([0.025, 0.975], k + 0.5, n - k + 0.5)  # Jeffreys 区间
# p_exact = stats.binomtest(k, n, 0.5).pvalue                     # 精确二项检验
