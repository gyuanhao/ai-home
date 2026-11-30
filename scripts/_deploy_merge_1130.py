#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deploy merge: 11-23 batch (14) + 11-30 batch (11) into tools.json; remove 3 dead links.

- Byte-fidelity verified before write (json.dumps roundtrip must equal original).
- New entries aligned to 28-field schema (affiliate/affiliateUrl/editorNote backfilled).
- Dead links removed: living-web, miora, moonbeam.
- Backup written before overwrite.
"""
import json, os, shutil

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, 'scripts', 'tools.json')
DRAFT1123 = os.path.join(BASE, 'scripts', '_draft_newtools.json')
DRAFT1130 = os.path.join(BASE, 'scripts', '_draft_newtools_1130.json')
BAK = os.path.join(BASE, 'scripts', 'tools.json.bak.deploy1130')

REMOVE = ["living-web", "miora", "moonbeam"]

ORDER = ["id","name","nameEn","category","tags","tagsEn","pricing","priceLabel",
         "priceLabelEn","priceDetail","priceDetailEn","website","company","companyEn",
         "region","summary","summaryEn","strengths","strengthsEn","weaknesses",
         "weaknessesEn","bestFor","bestForEn","affiliate","source","lastUpdated",
         "affiliateUrl","editorNote"]

def reorder(d):
    out = {}
    for k in ORDER:
        if k in d:
            out[k] = d[k]
    for k, v in d.items():
        if k not in out:
            out[k] = v
    return out

def main():
    with open(SRC, encoding='utf-8') as f:
        raw = f.read()
    data = json.loads(raw)

    # --- byte fidelity check ---
    check = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if check != raw:
        raise SystemExit("ABORT: json roundtrip not byte-identical to original; refusing to write.")

    drafts = []
    for path in (DRAFT1123, DRAFT1130):
        d = json.load(open(path, encoding='utf-8'))
        drafts.extend(d['tools'] if isinstance(d, dict) and 'tools' in d else d)

    existing_ids = {t['id'] for t in data}
    existing_domains = {t.get('website','') for t in data}

    # --- remove dead links ---
    removed = []
    data = [t for t in data if t['id'] not in REMOVE]
    for rid in REMOVE:
        if rid in existing_ids:
            removed.append(rid)

    # --- add drafts ---
    added, skipped = [], []
    for e in drafts:
        tid = e['id']
        if tid in existing_ids or e.get('website') in existing_domains:
            skipped.append(tid); continue
        full = dict(e)
        full['affiliate'] = False
        full['affiliateUrl'] = ""
        full['editorNote'] = ""
        full['lastUpdated'] = "2026-11-30"  # 入库日期统一为部署当天
        data.append(reorder(full))
        added.append(tid)

    shutil.copyfile(SRC, BAK)
    out = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    with open(SRC, 'w', encoding='utf-8') as f:
        f.write(out)

    print("REMOVED:", removed)
    print("ADDED(%d):" % len(added), added)
    print("SKIPPED:", skipped)
    print("TOTAL:", len(data))
    print("BACKUP:", BAK)

if __name__ == '__main__':
    main()
