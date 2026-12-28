#!/usr/bin/env python3
"""Pre-delivery checker for strict truejpeg breakdown prompts.

Usage: check_prompt.py <prompt-file.md> [more files...]

Extracts the longest ```text fenced block (or the whole file), splits it
into blank-line paragraphs and maps them onto the fixed 16 modules
(17 when 刺青 is single-listed after 皮肤). Reports measured module
shares and hard-rule violations. Exit 1 if any FAIL, else 0.

This exists because on 2026-12-21 three breakdowns claimed 身材 was
"about a third" while measuring 12-18%. Never state a share that was
not counted; run this before delivering and quote its numbers.
"""
import re
import sys
from pathlib import Path

MODULES = ["场景", "人物", "表情", "身材", "腿部比例", "皮肤", "姿态",
           "肢体结构", "抓拍感", "服装", "面料质感", "环境", "光线",
           "构图", "相机参数", "画面质感"]
PORTRAIT = ["人物", "表情", "身材", "皮肤"]
BACKGROUND = ["场景", "环境"]
# Modules allowed to be a single fixed line / very short. 场景 is a
# narrative one-breath origin with no labelled points by design.
SHORT_OK = {"相机参数", "表情", "场景"}


def extract(text: str) -> str:
    blocks = re.findall(r"```(?:text)?\n(.*?)```", text, re.S)
    if blocks:
        return max(blocks, key=len)
    return text


def check(path: Path) -> int:
    raw = path.read_text(encoding="utf-8")
    body = extract(raw).strip()
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    fails, warns = [], []

    names = list(MODULES)
    if len(paras) == 17:
        names = MODULES[:6] + ["刺青"] + MODULES[6:]
    if len(paras) not in (16, 17):
        fails.append(f"段落数 {len(paras)}，应为 16（单列刺青时 17）")
        names = (names + [f"多余段{i}" for i in range(len(paras))])[:len(paras)]

    total = sum(len(p) for p in paras)
    shares = {n: len(p) / total * 100 for n, p in zip(names, paras)} if total else {}

    print(f"== {path.name} ==")
    print(f"总字数 {total}（目标 2400–3400），段落 {len(paras)}")
    if not 2400 <= total <= 3400:
        warns.append(f"总字数 {total} 不在 2400–3400 长版区间")
    for n, p in zip(names, paras):
        points = p.count("：")
        negs = p.count("不要") + p.count("不是") + p.count("没有")
        print(f"  {n:<6} {len(p):>5} 字 {shares.get(n, 0):5.1f}%  分点{points:>2}  负面{negs:>2}")
        if n not in SHORT_OK and points < 3:
            fails.append(f"{n} 只有 {points} 个分点标签，疑似融成一段")
        if n not in SHORT_OK and negs == 0:
            warns.append(f"{n} 没有负面边界（不要/不是）")

    def share(group):
        return sum(shares.get(g, 0) for g in group)

    if shares:
        body_share = shares.get("身材", 0)
        portrait, background = share(PORTRAIT), share(BACKGROUND)
        texture = shares.get("画面质感", 0)
        print(f"  人像块(人物+表情+身材+皮肤) {portrait:.1f}% | "
              f"场景+环境 {background:.1f}% | 身材 {body_share:.1f}% | 画面质感 {texture:.1f}%")
        longest = max(shares, key=shares.get)
        if longest != "身材":
            fails.append(f"最长模块是 {longest}({shares[longest]:.1f}%)，不是身材")
        if body_share < 25:
            fails.append(f"身材只占 {body_share:.1f}%，离原作约三分之一（32–34%）差一截，不许报「约三分之一」")
        elif body_share < 28:
            warns.append(f"身材 {body_share:.1f}%，低于约三分之一，交付时按实测报")
        if portrait <= background:
            fails.append("人像块没有压过场景+环境，违反人像权重第一")
        if background > 18:
            warns.append(f"场景+环境 {background:.1f}%，背景有抢主体的风险")
        if not 6 <= texture <= 16:
            warns.append(f"画面质感 {texture:.1f}%，原作约一成")

    joined = "\n".join(paras)
    if re.search(r"(^|\n)\s*道具\s*[:：]", joined):
        fails.append("出现道具模块，道具应写进服装/环境")
    if re.search(r"ISO\s*\d|光圈\s*f|f/\d|焦段\s*\d|mm焦", joined):
        fails.append("相机参数里有自创 ISO/光圈/焦段数字")
    comp = paras[names.index("构图")] if "构图" in names and len(paras) >= 14 else ""
    if re.search(r"\d+\s*%", comp):
        fails.append("构图里有自创百分比，应写距离/高度/入镜范围")
    if "true jpeg" in joined.lower():
        fails.append("写了 true jpeg 水印字样，应排除")
    for trait in ("冷白", "抓拍"):
        n = joined.count(trait)
        if n < 2:
            warns.append(f"「{trait}」只出现 {n} 次，锚定要跨模块复读")

    # Template-residue checks from the 2026-12-23 09:35 study round:
    # site batches omit hairstyle/makeup wholesale and carry stockings
    # sections under long trousers / bare legs. the user's own breakdowns
    # must not copy either.
    def para(name):
        return paras[names.index(name)] if name in names and len(paras) >= 16 else ""

    def positive(text, word):
        return any(not re.search(r"(不要|不是|没有|别是|非)[^，。；：]{0,4}$", text[:m.start()])
                   for m in re.finditer(word, text))

    person = para("人物")
    if person and not re.search(r"发型|头发|长发|短发|马尾|发髻|刘海|发尾|发丝", person):
        warns.append("人物段没写发型——站上整批省略是批次性的，自己的拆解发型必写（the user 指定省略的两张除外）")
    if person and not re.search(r"妆|腮红|唇|眼影|睫毛|眉", person):
        warns.append("人物段没写妆容——同上，整批省略不照抄")
    outfit, texture_para = para("服装"), para("面料质感")
    stockings_heavy = texture_para.count("丝袜") >= 3
    if stockings_heavy and positive(outfit, "裸腿"):
        fails.append("服装写裸腿、面料质感却有成段丝袜描写，模板残留自相矛盾")
    elif stockings_heavy and positive(outfit, "长裤"):
        warns.append("服装是长裤、面料质感却成段写丝袜——核对丝袜是否真的可见，不可见就删到只剩一句")

    for w in warns:
        print(f"  WARN {w}")
    for f in fails:
        print(f"  FAIL {f}")
    print("  结果:", "不通过，改完再交付" if fails else "通过（警告项交付时如实说明）")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(2 if len(sys.argv) < 2 else 0)
    sys.exit(max(check(Path(a)) for a in sys.argv[1:]))
