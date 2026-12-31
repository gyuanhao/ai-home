# -*- coding: utf-8 -*-
"""解析 2027 全年重磅日程公众号 HTML → 结构化 JSON。

用法：python scripts/parse_macro_calendar.py "<源文件.html>"
输出：scripts/macro-calendar-data.json
"""
import json
import os
import re
import sys
from bs4 import BeautifulSoup

SRC = sys.argv[1] if len(sys.argv) > 1 else r"C:/Users/gyu/WorkBuddy/2026-12-31-12-19-26/2027全年重磅日程_公众号粘贴版.html"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "scripts", "macro-calendar-data.json")

REGION_NAMES = {
    "US": "美国", "EU": "欧盟", "JP": "日本", "UK": "英国",
    "INT": "国际", "GLB": "全球", "DE": "德国", "FR": "法国",
    "MX": "墨西哥", "NG": "尼日利亚",
}

def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()

def classify(text):
    t = text
    if any(k in t for k in ["议息", "点阵图", "央行年会", "货币政策委员会", "会议纪要"]):
        return "央行议息"
    if any(k in t for k in ["GDP", "经济数据", "统计公报", "70城", "销售价格", "经济运行结果"]):
        return "经济数据"
    if any(k in t for k in ["施行", "生效", "到期", "届满", "退税", "禁令", "关税", "清缴", "截止", "取消", "调整", "新规", "优惠政策", "期满", "限额", "管制"]):
        return "政策窗口"
    if any(k in t for k in ["选举", "投票", "就职", "总裁选举"]):
        return "选举换届"
    if any(k in t for k in ["假期", "周年", "纪念日", "公祭日", "诞辰", "成立"]):
        return "假期纪念"
    if any(k in t for k in ["峰会", "论坛", "会议", "全会", "两会", "大会", "年会", "对话", "理事会", "座谈会", "会晤", "磋商"]):
        return "会议峰会"
    return "其他节点"

def parse_date(text, month_hint):
    """提取 sortMonth / sortDay / dateLabel，尽量定位到具体日或旬。"""
    m = re.search(r"(\d{1,2})月(\d{1,2})日", text)
    if m:
        return int(m.group(1)), int(m.group(2)), m.group(0)
    m_r = re.search(r"(\d{1,2})月(\d{1,2})\s*(?:至|到|-|~)\s*(\d{1,2})日", text)
    if m_r:
        return int(m_r.group(1)), int(m_r.group(2)), text[:m_r.end()]
    if month_hint:
        m2 = re.match(r"^(\d{1,2})日", text)
        if m2:
            return month_hint, int(m2.group(1)), m2.group(0)
        m3 = re.match(r"^(\d{1,2})\s*(?:至|到|-|~)\s*(\d{1,2})日", text)
        if m3:
            return month_hint, int(m3.group(1)), text[:m3.end()]
    # 无明确日：从文本里的「X月」或 month_hint 推月份，按旬给排序锚点
    mo = month_hint
    if not mo:
        mm = re.search(r"(\d{1,2})月", text)
        if mm:
            mo = int(mm.group(1))
    if mo:
        anchor = 18
        if any(k in text for k in ["月底", "底前", "年末", "下旬"]): anchor = 26
        elif any(k in text for k in ["中旬", "月中"]): anchor = 15
        elif any(k in text for k in ["上旬", "月初", "第一周"]): anchor = 5
        return mo, anchor, ""
    return None, None, ""

def norm_title(text):
    """用于 37 项速览与逐月明细的模糊去重/匹配。"""
    s = re.sub(r"\[[A-Z]{2,3}\]", "", text)
    s = re.sub(r"[\s，。·、（）()《》：:；;—\-]", "", s)
    s = re.sub(r"^(?:最晚)?\d{1,2}月\d{1,2}(?:至|到|-|~)\d{1,2}日(?:前后|起)?", "", s)
    s = re.sub(r"^(?:最晚)?\d{1,2}月\d{1,2}日(?:前后|起|、\d{1,2}日)?", "", s)
    s = re.sub(r"^(?:最晚)?\d{1,2}(?:至|到|-|~)\d{1,2}日", "", s)
    s = re.sub(r"^(?:最晚)?\d{1,2}日(?:前后|起)?", "", s)
    s = re.sub(r"^\d{1,2}月(?:内|上中旬|中下旬|上旬|中旬|下旬|底前|前后)?", "", s)
    return s

def similar(a, b):
    """同一事件的不同表述：最长公共子串 ≥6 字，或整体相似度 ≥0.45。"""
    if not a or not b:
        return False
    from difflib import SequenceMatcher
    s = SequenceMatcher(None, a, b)
    if s.find_longest_match(0, len(a), 0, len(b)).size >= 6:
        return True
    return s.ratio() >= 0.45

def main():
    html = open(SRC, encoding="utf-8").read()
    soup = BeautifulSoup(html, "lxml")
    article = soup.select_one("#article") or soup

    section_title = ""
    part = ""
    quarter = ""
    month_hint = None
    highlights = []
    monthly = []

    for el in article.find_all(["section", "p"]):
        if el.name == "section":
            txt = clean(el.get_text(" "))
            if not txt:
                continue
            if re.match(r"^0[123]｜", txt):
                part = txt[:2]
                month_hint = None
                quarter = ""
                continue
            if re.match(r"^第[一二三四]季度", txt):
                quarter = txt.split("（")[0]
                month_hint = None
                continue
            mm = re.match(r"^(\d{2})\s*月", txt)
            if mm:
                month_hint = int(mm.group(1))
                section_title = txt
                quarter = ["第一", "第一", "第一", "第二", "第二", "第二",
                           "第三", "第三", "第三", "第四", "第四", "第四"][month_hint - 1] + "季度"
                continue
            continue

        if part not in ("01", "02"):
            continue
        p = el
        text = clean(p.get_text(" "))
        if not text or text[0] not in ("●", "○"):
            continue
        mark = text[0]
        bold = p.find("strong") is not None
        body = text[1:].strip()
        m_reg = re.search(r"\[([A-Z]{2,3})\]\s*$", body)
        region = m_reg.group(1) if m_reg else ""
        if m_reg:
            body = body[:m_reg.start()].strip()
        sm, sd, date_label = parse_date(body, month_hint)
        cat = classify(body)
        nkey = norm_title(body)
        rec = {
            "mark": mark, "bold": bold, "region": region,
            "dateRaw": date_label or body[:12], "text": body,
            "month": sm, "day": sd,
            "quarter": quarter if part == "02" else "",
            "category": cat, "top37": part == "01",
            "section": section_title if part == "02" else "全年重磅速览",
            "nkey": nkey, "source": "highlight" if part == "01" else "monthly",
        }
        if part == "01":
            highlights.append(rec)
        else:
            monthly.append(rec)

    # 明细内部去重（同月同规范化标题）
    dedup = []
    for it in monthly:
        if any(x["nkey"] == it["nkey"] and x["month"] == it["month"] for x in dedup):
            continue
        dedup.append(it)
    monthly = dedup

    # 用 37 项速览给明细打标，匹配不上的才作为独立条目补入
    for h in highlights:
        for it in monthly:
            if it.get("top37"):
                continue
            if h["month"] and it["month"] and h["month"] != it["month"]:
                continue
            if h["nkey"] and similar(h["nkey"], it["nkey"]):
                it["top37"] = True
                it["bold"] = it["bold"] or h["bold"]
                break
        else:
            monthly.append(h)
    items = monthly

    # 央行速查表
    banks = []
    table = article.find("table")
    if table:
        for tr in table.select("tbody tr"):
            tds = tr.find_all("td")
            if len(tds) >= 2:
                name = clean(tds[0].get_text(" "))
                dates = [clean(x) for x in re.split(r"[、,，]", clean(tds[1].get_text(" "))) if clean(x)]
                banks.append({"name": name, "dates": dates})

    # 按月份、日、重磅优先排序
    def sortkey(it):
        return (it["month"] or 99, it["day"] or 99, 0 if it["top37"] else 1, 0 if it["bold"] else 1)
    items.sort(key=sortkey)

    for it in items:
        it.pop("nkey", None)

    out = {
        "year": 2027,
        "sourceTitle": "别等新闻刷屏才反应：2027 年这 37 个日子，建议现在就标进日历",
        "regionNames": REGION_NAMES,
        "banks": banks,
        "items": items,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    from collections import Counter
    print("总条目:", len(items))
    print("速览原始条数:", len(highlights))
    print("top37 标记数:", sum(1 for i in items if i["top37"]))
    print("加粗数:", sum(1 for i in items if i["bold"]))
    print("按月份:", dict(sorted(Counter(i["month"] for i in items).items(), key=lambda x: (x[0] is None, x[0]))))
    print("按分类:", dict(Counter(i["category"] for i in items)))
    print("按确定性:", dict(Counter(i["mark"] for i in items)))
    print("央行表行数:", len(banks))
    print("输出:", OUT)

if __name__ == "__main__":
    main()
