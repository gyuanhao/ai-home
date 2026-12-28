#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deploy merge: 2026-12-28 batch (14) into tools.json; remove 2 dead links.

- Byte-fidelity verified before write (json.dumps roundtrip must equal original).
- New entries aligned to 28-field schema (affiliate/affiliateUrl/editorNote backfilled).
- Dead links removed: flowise, inkforge.
- Backup written before overwrite.
"""
import json, os, shutil

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, 'scripts', 'tools.json')
DRAFT = os.path.join(BASE, 'scripts', '_draft_newtools_1228.json')
BAK = os.path.join(BASE, 'scripts', 'tools.json.bak.deploy1228')
TODAY = '2026-12-28'

REMOVE = ['flowise', 'inkforge']

ORDER = ['id', 'name', 'nameEn', 'category', 'tags', 'tagsEn', 'pricing', 'priceLabel',
         'priceLabelEn', 'priceDetail', 'priceDetailEn', 'website', 'company', 'companyEn',
         'region', 'summary', 'summaryEn', 'strengths', 'strengthsEn', 'weaknesses',
         'weaknessesEn', 'bestFor', 'bestForEn', 'affiliate', 'source', 'lastUpdated',
         'affiliateUrl', 'editorNote']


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

    check = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if check != raw:
        raise SystemExit('ABORT: json roundtrip not byte-identical to original; refusing to write.')

    d = json.load(open(DRAFT, encoding='utf-8'))
    drafts = d['tools'] if isinstance(d, dict) and 'tools' in d else d

    existing_ids = {t['id'] for t in data}
    existing_domains = {t.get('website', '') for t in data}

    removed = [rid for rid in REMOVE if rid in existing_ids]
    data = [t for t in data if t['id'] not in REMOVE]

    added, skipped = [], []
    for e in drafts:
        tid = e['id']
        if tid in existing_ids or e.get('website') in existing_domains:
            skipped.append(tid)
            continue
        full = dict(e)
        full['affiliate'] = False
        full['affiliateUrl'] = ''
        full['editorNote'] = ''
        full['lastUpdated'] = TODAY
        data.append(reorder(full))
        added.append(tid)

    shutil.copyfile(SRC, BAK)
    with open(SRC, 'w', encoding='utf-8') as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

    print('REMOVED:', removed)
    print('ADDED(%d):' % len(added), added)
    print('SKIPPED:', skipped)
    print('TOTAL:', len(data))
    print('BACKUP:', BAK)


if __name__ == '__main__':
    main()
