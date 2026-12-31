# -*- coding: utf-8 -*-
"""生成 2027 全年重磅日程查询页 macro-calendar.html。

读取 scripts/macro-calendar-data.json，复用主站侧栏骨架与反 SaaS 配色。
渐进增强：静态 HTML 已渲染全部条目（无 JS 可读），JS 接管即时筛选与 .ics 导出。
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "scripts", "macro-calendar-data.json")
OUT = os.path.join(ROOT, "macro-calendar.html")

SIDEBAR_ITEMS = [
    ("index.html", "首页", '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.6V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9.6"/><path d="M9.5 20v-5.5h5V20"/>'),
    ("models.html", "模型库", '<path d="M12 3 21 7.5 12 12 3 7.5z"/><path d="M3 12l9 4.5 9-4.5"/><path d="M3 16.5 12 21l9-4.5"/>'),
    ("tools.html", "工具库", '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>'),
    ("compare.html", "横向对比", '<path d="M4 20v-9"/><path d="M12 20V5"/><path d="M20 20v-6"/>'),
    ("compare-custom.html", "自定义对比", '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v1"/><path d="M8.5 12.5 11 15l4.5-4.8"/>'),
    ("vs/", "热门对比", '<path d="M7 8h10l-3-3"/><path d="M17 16H7l3 3"/>'),
    ("picker.html", "AI选型器", '<path d="M4 8h8"/><path d="M16 8h4"/><circle cx="14" cy="8" r="2"/><path d="M4 16h4"/><path d="M12 16h8"/><circle cx="10" cy="16" r="2"/>'),
    ("news.html", "新闻", '<path d="M4 5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v13a1 1 0 0 0 1 1 1 1 0 0 0 1-1V8"/><path d="M4 5v13a1 1 0 0 0 1 1h11"/><path d="M8 8h5"/><path d="M8 11.5h5"/>'),
    ("skills.html", "技能包", '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 12h18"/><circle cx="12" cy="14.5" r="1.5"/>'),
    ("papers.html", "白皮书", '<path d="M4 5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v14a1 1 0 0 1-1 1H6a2 2 0 0 1-2-2z"/><path d="M8 7h8"/><path d="M8 11h8"/><path d="M8 15h5"/>'),
    ("blog/", "博客", '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v4h4"/><path d="M9 12h6"/><path d="M9 15.5h6"/>'),
    ("about.html", "关于", '<circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><path d="M12 8h.01"/>'),
    ("showcase/", "展示馆", '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><path d="M3 14h7v7H3z"/><rect x="14" y="14" width="7" height="7" rx="1"/>'),
]

def esc(s):
    return html.escape(str(s or ""), quote=True)

def sidebar_html(active="news.html", mobile=False):
    lis = []
    for href, label, icon in SIDEBAR_ITEMS:
        cls = "sidebar-link active" if href == active else "sidebar-link"
        svg = f'<svg class="sb-icon" viewBox="0 0 24 24" fill="none" stroke="#E8542C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon}</svg>'
        lis.append(f'<li><a href="{href}" class="{cls}">{svg}{label}</a></li>')
    ul = '<ul class="sidebar-links">' + "".join(lis) + '</ul>'
    if mobile:
        return f'''<div class="sidebar-overlay" id="sidebarOverlay" onclick="closeSidebar()"></div>
<div class="sidebar-drawer" id="sidebarDrawer">
    <div class="drawer-head">
        <span class="d-logo"><img src="https://myaishome.com/img/logo.png" alt="AI家AI户" class="logo-icon">AI家AI户</span>
        <button class="drawer-close-btn" onclick="closeSidebar()" aria-label="close">&#10005;</button>
    </div>
    <nav class="sidebar-nav">{ul}</nav>
    <div class="sidebar-footer"><button id="langSwitch" onclick="switchLang()" class="sidebar-lang-btn">EN</button></div>
</div>'''
    return f'''<aside class="sidebar" id="sidebar">
    <a href="index.html" class="sidebar-logo">
        <img src="https://myaishome.com/img/logo.png" alt="AI家AI户" class="logo-icon">
        AI家AI户
    </a>
    <nav class="sidebar-nav">{ul}</nav>
    <div class="sidebar-footer"><button id="langSwitch" onclick="switchLang()" class="sidebar-lang-btn">EN</button></div>
</aside>
<button class="sidebar-toggle" onclick="toggleSidebar()" aria-label="menu">&#9776;</button>'''

def render_item(it, idx):
    mo, day = it.get("month"), it.get("day")
    date_raw = it.get("dateRaw") or ""
    exact = bool(mo and day and "日" in date_raw and "至" not in date_raw and "旬" not in date_raw and "前后" not in date_raw)
    badge = f"{mo:02d}/{day:02d}" if (mo and day) else "窗口"
    if mo and day and not exact:
        badge = f"{mo:02d}月"
    mark = it.get("mark", "○")
    mark_cls = "mc-certain" if mark == "●" else "mc-window"
    tags = []
    if it.get("top37"):
        tags.append('<span class="mc-tag mc-tag-top">37项重磅</span>')
    tags.append(f'<span class="mc-tag">{esc(it["category"])}</span>')
    reg = it.get("region", "")
    if reg:
        tags.append(f'<span class="mc-tag mc-tag-region">{esc(reg)}</span>')
    attrs = (
        f'data-idx="{idx}" data-month="{mo or 0}" data-day="{day or 0}" '
        f'data-mark="{mark}" data-cat="{esc(it["category"])}" '
        f'data-region="{esc(reg)}" data-top37="{1 if it.get("top37") else 0}" '
        f'data-bold="{1 if it.get("bold") else 0}" data-exact="{1 if exact else 0}" '
        f'data-year="2027" data-month-day="{mo or 0}-{(day or 0):02d}" '
        f'data-date="{esc(date_raw)}" data-text="{esc(it["text"])}"'
    )
    cls = "mc-item" + (" mc-item-top" if it.get("top37") else "")
    body = f'<strong>{esc(it["text"])}</strong>' if it.get("bold") else esc(it["text"])
    return f'''<article class="{cls}" {attrs}>
      <div class="mc-date"><span class="mc-date-num">{badge}</span><span class="mc-date-mark {mark_cls}">{mark}</span></div>
      <div class="mc-body">
        <div class="mc-line">{body}</div>
        <div class="mc-meta">{''.join(tags)}<span class="mc-raw">{esc(date_raw)}</span></div>
      </div>
      <div class="mc-acts">
        <button class="mc-act" type="button" data-act="ics" title="导出到日历">+日历</button>
        <button class="mc-act" type="button" data-act="save" title="标记关注">☆</button>
      </div>
    </article>'''

def main():
    data = json.load(open(DATA, encoding="utf-8"))
    items = data["items"]
    banks = data["banks"]
    region_names = data["regionNames"]
    cats = sorted(set(i["category"] for i in items))
    regions = sorted(set(i["region"] for i in items if i["region"]))

    # 月份分组（静态渲染全部，保证无 JS 也可读）
    groups = {}
    for idx, it in enumerate(items):
        mo = it.get("month") or 0
        groups.setdefault(mo, []).append((idx, it))
    month_order = list(range(1, 13)) + [0]
    group_html = []
    for mo in month_order:
        if mo not in groups:
            continue
        title = f"{mo:02d} 月" if mo else "全年 / 时间待定"
        group_html.append(f'<section class="mc-group" data-group-month="{mo}"><h3 class="mc-group-title">{title}<span class="mc-group-count">{len(groups[mo])} 项</span></h3>')
        for idx, it in groups[mo]:
            group_html.append(render_item(it, idx))
        group_html.append('</section>')

    # 央行速查表
    bank_rows = []
    for b in banks:
        name = esc(b["name"])
        chips = "".join(f'<button type="button" class="mc-bank-date" data-bank-date="{esc(d)}">{esc(d)}</button>' for d in b["dates"])
        bank_rows.append(f'<tr><td><strong>{name}</strong></td><td><div class="mc-bank-dates">{chips}</div></td></tr>')
    bank_table = '<table class="mc-bank-table"><thead><tr><th>央行</th><th>2027 年议息日期（点日期可直接查当天）</th></tr></thead><tbody>' + "".join(bank_rows) + '</tbody></table>'

    cat_opts = "".join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in cats)
    reg_opts = "".join(f'<option value="{esc(r)}">{esc(r)} · {esc(region_names.get(r, r))}</option>' for r in regions)
    month_btns = '<button type="button" class="mc-mbtn active" data-m="0">全部</button>' + "".join(
        f'<button type="button" class="mc-mbtn" data-m="{m}">{m}月</button>' for m in range(1, 13)
    )

    css = '''
.mc-wrap{max-width:1080px;margin:0 auto;padding:32px 16px 60px;color:#1A1A1A;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.7}
.mc-eyebrow{font-size:12px;letter-spacing:.16em;color:#4A7C59;font-weight:700;margin-bottom:10px}
.mc-title{font-size:32px;line-height:1.28;letter-spacing:-.02em;margin:0 0 14px;font-weight:800}
.mc-title u{text-decoration:none;border-bottom:3px solid #E8542C;display:inline-block;line-height:1.15}
.mc-lead{font-size:15px;color:#333;margin:0 0 12px;max-width:820px}
.mc-lead strong{color:#1A1A1A}
.mc-stats{display:flex;gap:22px;flex-wrap:wrap;padding:16px 0 20px;border-top:1px solid #E8DFD3;border-bottom:1px solid #E8DFD3;margin:20px 0 24px}
.mc-stat b{display:block;font-size:26px;line-height:1.15;color:#E8542C;font-weight:800;font-variant-numeric:tabular-nums}
.mc-stat span{font-size:12px;color:#666}
.mc-note{background:#FAF7F2;border-left:3px solid #4A7C59;padding:12px 16px;font-size:13px;color:#444;margin:0 0 24px;border-radius:0 6px 6px 0}
.mc-note b{color:#1A1A1A}
.mc-panel{background:#FAF7F2;border:1px solid #E8DFD3;border-radius:10px;padding:18px 20px;margin-bottom:22px}
.mc-searchrow{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:14px}
.mc-input{flex:1;min-width:240px;padding:11px 14px;border:1px solid #D8CEC0;border-radius:8px;background:#fff;font-size:15px;color:#1A1A1A;font-family:inherit;outline:none}
.mc-input:focus{border-color:#E8542C;box-shadow:0 0 0 3px rgba(232,84,44,.1)}
.mc-months{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px}
.mc-mbtn,.mc-vbtn,.mc-btn{border:1px solid #D8CEC0;background:#fff;color:#333;border-radius:6px;padding:6px 11px;font-size:13px;cursor:pointer;font-family:inherit;transition:all .15s}
.mc-mbtn:hover,.mc-vbtn:hover,.mc-btn:hover{border-color:#E8542C;color:#E8542C}
.mc-mbtn.active,.mc-vbtn.active{background:#1A1A1A;color:#FAF7F2;border-color:#1A1A1A}
.mc-filters{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.mc-select{padding:7px 10px;border:1px solid #D8CEC0;border-radius:6px;background:#fff;font-size:13px;color:#333;font-family:inherit}
.mc-check{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:#333;cursor:pointer;user-select:none;padding:6px 10px;border:1px solid #D8CEC0;border-radius:6px;background:#fff}
.mc-check input{accent-color:#E8542C;margin:0}
.mc-toolbar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:16px}
.mc-views{display:flex;gap:6px}
.mc-tools{display:flex;gap:8px;flex-wrap:wrap}
.mc-btn-primary{background:#E8542C;color:#fff;border-color:#E8542C}
.mc-btn-primary:hover{background:#c9431f;color:#fff;border-color:#c9431f}
.mc-count{font-size:13px;color:#666}
.mc-count b{color:#E8542C;font-variant-numeric:tabular-nums}
.mc-group{margin:0 0 30px}
.mc-group-title{font-size:19px;margin:0 0 12px;padding:0 0 8px 12px;border-left:4px solid #E8542C;border-bottom:1px solid #E8DFD3;display:flex;align-items:baseline;gap:10px}
.mc-group-count{font-size:12px;color:#888;font-weight:400}
.mc-item{display:flex;gap:14px;align-items:flex-start;padding:12px 14px;background:#fff;border:1px solid #EDE6DA;border-radius:8px;margin-bottom:8px;transition:border-color .15s,box-shadow .15s}
.mc-item:hover{border-color:#D8CEC0;box-shadow:0 2px 10px rgba(26,26,26,.04)}
.mc-item-top{border-left:3px solid #E8542C;background:#FFFDFA}
.mc-date{flex:0 0 62px;text-align:center;padding-top:1px}
.mc-date-num{display:block;font-size:14px;font-weight:800;color:#1A1A1A;font-variant-numeric:tabular-nums}
.mc-date-mark{display:block;font-size:12px;line-height:1.2;margin-top:2px}
.mc-certain{color:#E8542C}
.mc-window{color:#4A7C59}
.mc-body{flex:1;min-width:0}
.mc-line{font-size:15px;color:#1A1A1A;word-break:break-word}
.mc-line strong{font-weight:700}
.mc-meta{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:6px}
.mc-tag{font-size:11px;padding:2px 7px;border-radius:4px;background:#F3EFE8;color:#666}
.mc-tag-top{background:rgba(232,84,44,.1);color:#C9431F;font-weight:700}
.mc-tag-region{background:rgba(74,124,89,.1);color:#4A7C59}
.mc-raw{font-size:11px;color:#999;margin-left:4px}
.mc-acts{flex:0 0 auto;display:flex;gap:5px}
.mc-act{border:1px solid #E8DFD3;background:#FAF7F2;color:#555;border-radius:5px;padding:4px 8px;font-size:11px;cursor:pointer;font-family:inherit;white-space:nowrap}
.mc-act:hover{border-color:#E8542C;color:#E8542C}
.mc-act.saved{background:#E8542C;color:#fff;border-color:#E8542C}
.mc-empty{display:none;text-align:center;padding:48px 20px;background:#FAF7F2;border:1px dashed #D8CEC0;border-radius:8px;color:#666}
.mc-bank-table{width:100%;border-collapse:collapse;background:#fff;font-size:14px}
.mc-bank-table th,.mc-bank-table td{border:1px solid #E8DFD3;padding:12px 14px;text-align:left;vertical-align:top}
.mc-bank-table th{background:#FAF7F2;font-weight:700}
.mc-bank-dates{display:flex;gap:6px;flex-wrap:wrap}
.mc-bank-date{border:1px solid #E8DFD3;background:#FAF7F2;border-radius:5px;padding:3px 9px;font-size:13px;cursor:pointer;font-family:inherit;color:#333}
.mc-bank-date:hover{border-color:#E8542C;color:#E8542C}
.mc-view{display:none}
.mc-view.active{display:block}
.mc-foot{margin-top:36px;padding-top:20px;border-top:1px solid #E8DFD3;font-size:12px;color:#777}
.mc-foot a{color:#E8542C;text-decoration:none}
.mc-foot a:hover{text-decoration:underline}
mark{background:rgba(232,84,44,.18);color:#1A1A1A;padding:0 2px;border-radius:2px}
@media(max-width:900px){
  /* 让开左上角固定汉堡按钮（top:12px，高 40px） */
  .mc-wrap{padding:64px 12px 90px}
}
@media(max-width:760px){
  .mc-wrap{padding-top:64px}
  .mc-title{font-size:24px}
  .mc-item{gap:10px;padding:10px}
  .mc-date{flex-basis:50px}
  .mc-acts{flex-direction:column}
  .mc-stat b{font-size:22px}
  .mc-panel{padding:14px}
}
'''

    js = '''
(function(){
  var root = document.getElementById('mcApp');
  if(!root) return;
  var q=document.getElementById('mc-q'), selMonth=0, selMark=document.getElementById('mc-mark'),
      selCat=document.getElementById('mc-cat'), selRegion=document.getElementById('mc-region'),
      chkTop=document.getElementById('mc-top37'), chkSaved=document.getElementById('mc-saved'),
      countEl=document.getElementById('mc-count'), emptyEl=document.getElementById('mc-empty'),
      items=Array.prototype.slice.call(root.querySelectorAll('.mc-item')),
      groups=Array.prototype.slice.call(root.querySelectorAll('.mc-group')),
      STORE='aihome_macro_cal_2027';
  var saved={};
  try{ saved=JSON.parse(localStorage.getItem(STORE)||'{}'); }catch(e){saved={};}

  function syncUrl(){
    try{
      var p=new URLSearchParams();
      if(q.value.trim()) p.set('q',q.value.trim());
      if(selMonth) p.set('m',selMonth);
      if(selMark.value) p.set('mark',selMark.value);
      if(selCat.value) p.set('cat',selCat.value);
      if(selRegion.value) p.set('region',selRegion.value);
      if(chkTop.checked) p.set('top','1');
      if(chkSaved.checked) p.set('saved','1');
      var s=p.toString();
      history.replaceState(null,'',s?('?'+s):location.pathname);
    }catch(e){}
  }
  function apply(){
    var kw=q.value.trim().toLowerCase(), show=0;
    items.forEach(function(el){
      var txt=(el.getAttribute('data-text')||'').toLowerCase();
      var ok=true;
      if(kw && txt.indexOf(kw)<0) ok=false;
      if(ok && selMonth && Number(el.getAttribute('data-month'))!==selMonth) ok=false;
      if(ok && selMark.value && el.getAttribute('data-mark')!==selMark.value) ok=false;
      if(ok && selCat.value && el.getAttribute('data-cat')!==selCat.value) ok=false;
      if(ok && selRegion.value && el.getAttribute('data-region')!==selRegion.value) ok=false;
      if(ok && chkTop.checked && el.getAttribute('data-top37')!=='1') ok=false;
      if(ok && chkSaved.checked && !saved[el.getAttribute('data-idx')]) ok=false;
      el.style.display=ok?'':'none';
      if(ok) show++;
      var btn=el.querySelector('[data-act="save"]');
      if(btn){
        var isSaved=!!saved[el.getAttribute('data-idx')];
        btn.textContent=isSaved?'★':'☆';
        btn.classList.toggle('saved',isSaved);
      }
    });
    groups.forEach(function(g){
      var n=g.querySelectorAll('.mc-item:not([style*="display: none"])').length;
      g.style.display=n?'':'none';
    });
    countEl.innerHTML='显示 <b>'+show+'</b> / '+items.length+' 项';
    emptyEl.style.display=show?'none':'block';
    syncUrl();
  }
  function highlight(kw){
    kw=kw.trim();
    items.forEach(function(el){
      var line=el.querySelector('.mc-line');
      if(!line) return;
      if(line.dataset.raw===undefined) line.dataset.raw=line.innerHTML;
      if(!kw){ line.innerHTML=line.dataset.raw; return; }
      var raw=line.dataset.raw, re=new RegExp('('+kw.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')+')','gi');
      line.innerHTML=raw.replace(re,'<mark>$1</mark>');
    });
  }
  function icsEscape(s){return String(s).replace(/\\\\/g,'\\\\\\\\').replace(/,/g,'\\\\,').replace(/;/g,'\\\\;').replace(/\\n/g,'\\\\n');}
  function downloadIcs(list){
    if(!list.length){ alert('当前筛选没有可导出的确定性日期条目'); return; }
    var lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//AI家AI户//Macro Calendar 2027//ZH','CALSCALE:GREGORIAN','METHOD:PUBLISH'];
    var skipped=0;
    list.forEach(function(el){
      var mo=Number(el.getAttribute('data-month'));
      var day=Number(el.getAttribute('data-day'));
      if(!mo||!day||el.getAttribute('data-exact')!=='1'){ skipped++; return; }
      var ds='2027'+String(mo).padStart(2,'0')+String(day).padStart(2,'0');
      var de='2027'+String(mo).padStart(2,'0')+String(Math.min(day+1,new Date(2027,mo,0).getDate())).padStart(2,'0');
      var title=el.getAttribute('data-text')||'';
      var desc=(el.getAttribute('data-mark')==='●'?'● 确定性节点':'○ 时间窗口')+' | '+el.getAttribute('data-cat')
        +' | 日程原文：'+el.getAttribute('data-date')+' | 来源：AI家AI户 myaishome.com/calendar';
      lines.push('BEGIN:VEVENT','UID:'+el.getAttribute('data-idx')+'-macro2027@myaishome.com',
        'DTSTAMP:20261231T000000Z','DTSTART;VALUE=DATE:'+ds,'DTEND;VALUE=DATE:'+de,
        'SUMMARY:'+icsEscape(title),'DESCRIPTION:'+icsEscape(desc),'END:VEVENT');
    });
    lines.push('END:VCALENDAR');
    if(lines.length<=6){ alert('当前筛选结果多为时间窗口/待定安排，没有精确日期可导出'); return; }
    var blob=new Blob([lines.join('\\r\\n')],{type:'text/calendar;charset=utf-8'});
    var a=document.createElement('a');
    a.href=URL.createObjectURL(blob); a.download='2027宏观日程.ics';
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function(){URL.revokeObjectURL(a.href);},1000);
    if(skipped) setTimeout(function(){alert('已导出精确日期节点；另有 '+skipped+' 条时间窗口/待定项未写入日历，请以官方公告为准');},300);
  }
  function switchView(v){
    document.querySelectorAll('.mc-view').forEach(function(el){el.classList.toggle('active',el.getAttribute('data-mcview')===v);});
    document.querySelectorAll('.mc-vbtn').forEach(function(el){el.classList.toggle('active',el.getAttribute('data-view')===v);});
  }

  document.getElementById('mc-months').addEventListener('click',function(e){
    var b=e.target.closest('[data-m]'); if(!b) return;
    selMonth=Number(b.getAttribute('data-m'));
    this.querySelectorAll('[data-m]').forEach(function(x){x.classList.toggle('active',x===b);});
    apply();
  });
  [q,selMark,selCat,selRegion,chkTop,chkSaved].forEach(function(el){
    el.addEventListener('input',function(){ highlight(q.value); apply(); });
    el.addEventListener('change',function(){ highlight(q.value); apply(); });
  });
  document.getElementById('mc-reset').addEventListener('click',function(){
    q.value=''; selMonth=0; selMark.value=''; selCat.value=''; selRegion.value='';
    chkTop.checked=false; chkSaved.checked=false;
    highlight('');
    document.querySelectorAll('#mc-months [data-m]').forEach(function(x){x.classList.toggle('active',x.getAttribute('data-m')==='0');});
    apply();
  });
  document.getElementById('mc-ics-all').addEventListener('click',function(){
    var vis=items.filter(function(el){return el.style.display!=='none';});
    downloadIcs(vis);
  });
  document.getElementById('mc-banks').addEventListener('click',function(e){
    var b=e.target.closest('[data-bank-date]'); if(!b) return;
    q.value=b.getAttribute('data-bank-date').replace(/日$/,'');
    selMonth=0;
    document.querySelectorAll('#mc-months [data-m]').forEach(function(x){x.classList.toggle('active',x.getAttribute('data-m')==='0');});
    highlight(''); apply(); switchView('timeline');
    window.scrollTo({top:document.getElementById('mcApp').offsetTop-20,behavior:'smooth'});
  });
  root.addEventListener('click',function(e){
    var b=e.target.closest('[data-act]'); if(!b) return;
    var el=b.closest('.mc-item'); if(!el) return;
    var act=b.getAttribute('data-act'), id=el.getAttribute('data-idx');
    if(act==='save'){
      if(saved[id]) delete saved[id]; else saved[id]=1;
      try{localStorage.setItem(STORE,JSON.stringify(saved));}catch(err){}
      apply();
    }else if(act==='ics'){
      downloadIcs([el]);
    }
  });
  document.querySelectorAll('.mc-vbtn').forEach(function(b){
    b.addEventListener('click',function(){switchView(b.getAttribute('data-view'));});
  });

  // 从 URL 恢复筛选状态
  var p=new URLSearchParams(location.search);
  if(p.get('q')) q.value=p.get('q');
  if(p.get('mark')) selMark.value=p.get('mark');
  if(p.get('cat')) selCat.value=p.get('cat');
  if(p.get('region')) selRegion.value=p.get('region');
  if(p.get('top')==='1') chkTop.checked=true;
  if(p.get('saved')==='1') chkSaved.checked=true;
  if(p.get('m')){
    selMonth=Number(p.get('m'))||0;
    document.querySelectorAll('#mc-months [data-m]').forEach(function(x){x.classList.toggle('active',Number(x.getAttribute('data-m'))===selMonth);});
  }
  highlight(q.value);
  apply();
})();
'''
    side_desktop = sidebar_html("")
    side_mobile = sidebar_html("", mobile=True)

    doc = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="2027 全年重磅日程查询工具：{len(items)} 个宏观关键节点，含 37 项高关注度重磅、四大央行议息日期、政策生效与到期窗口、重要会议峰会。按月份、确定性、地区、分类即时筛选，可导出 .ics 到手机日历。">
    <meta name="keywords" content="2027日程,2027宏观日历,美联储议息2027,央行议息时间表,2027政策生效,2027重要会议,经济数据发布日历">
    <title>2027 全年重磅日程查询 — AI家AI户</title>
    <link rel="icon" type="image/svg+xml" href="/img/logo.png" />
    <link rel="canonical" href="https://myaishome.com/macro-calendar">
    <meta property="og:title" content="2027 全年重磅日程查询 — AI家AI户">
    <meta property="og:description" content="{len(items)} 个 2027 年确定性宏观节点，按月/地区/分类即时筛选，一键导出日历。">
    <meta property="og:url" content="https://myaishome.com/macro-calendar">
    <meta property="og:type" content="website">
    <meta property="og:locale" content="zh_CN">
    <meta property="og:image" content="https://myaishome.com/img/og-image.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="2027 全年重磅日程查询 — AI家AI户">
    <meta name="twitter:description" content="{len(items)} 个 2027 年宏观节点，按月/地区/分类筛选，可导出日历。">
    <meta name="twitter:image" content="https://myaishome.com/img/og-image.png">
    <!-- Google AdSense -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1082515322846897" crossorigin="anonymous"></script>
    <!-- Google Analytics -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-TBTFSXQ6NF"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-TBTFSXQ6NF');
    </script>
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="css/design-system.css">
    <link rel="stylesheet" href="css/legacy-upgrade.css">
    <script src="js/i18n.js"></script>
    <style>{css}</style>
</head>
<body>
{side_desktop}
{side_mobile}
<main class="main-content">
<div class="mc-wrap" id="mcApp">

  <div class="mc-eyebrow">MACRO CALENDAR · 2027</div>
  <h1 class="mc-title">2027 全年<u>重磅日程</u>查询</h1>
  <p class="mc-lead"><strong>核心结论：</strong>这是一张 2027 年的确定性日程表，共 <strong>{len(items)}</strong> 个节点，其中 <strong>{sum(1 for i in items if i.get("top37"))}</strong> 个是高关注度重磅。不预测、不解读，只把已公开的会议、政策生效与到期窗口、四大央行议息按时间摆出来。可按月份、确定性、地区、分类筛，也能一键导出 .ics 塞进手机日历。</p>
  <div class="mc-stats">
    <div class="mc-stat"><b>{len(items)}</b><span>全年节点</span></div>
    <div class="mc-stat"><b>37</b><span>重磅日程</span></div>
    <div class="mc-stat"><b>4</b><span>央行议息</span></div>
    <div class="mc-stat"><b>12</b><span>个月逐日</span></div>
    <div class="mc-stat"><b>2027</b><span>覆盖年份</span></div>
  </div>
  <div class="mc-note"><b>阅读指南：</b> <span style="color:#E8542C;font-weight:700">●</span> 日期明确的确定性节点 ｜ <span style="color:#4A7C59;font-weight:700">○</span> 时间窗口、区间或待定安排 ｜ 橙色左框为 37 项重磅。具体安排以各机构官方公告为准，不构成任何投资建议。</div>

  <div class="mc-panel">
    <div class="mc-searchrow">
      <input id="mc-q" class="mc-input" type="search" placeholder="搜会议、央行、政策、地区… 例如：美联储 / GDP / 到期 / 两会" aria-label="搜索日程">
    </div>
    <div class="mc-months" id="mc-months">{month_btns}</div>
    <div class="mc-filters">
      <select id="mc-mark" class="mc-select" aria-label="按确定性筛选"><option value="">全部确定性</option><option value="●">● 仅确定日期</option><option value="○">○ 仅时间窗口</option></select>
      <select id="mc-cat" class="mc-select" aria-label="按分类筛选"><option value="">全部分类</option>{cat_opts}</select>
      <select id="mc-region" class="mc-select" aria-label="按地区筛选"><option value="">全部地区</option>{reg_opts}</select>
      <label class="mc-check"><input type="checkbox" id="mc-top37"> 只看 37 项重磅</label>
      <label class="mc-check"><input type="checkbox" id="mc-saved"> 只看我标记的</label>
    </div>
  </div>

  <div class="mc-toolbar">
    <div class="mc-views">
      <button type="button" class="mc-vbtn active" data-view="timeline">时间线</button>
      <button type="button" class="mc-vbtn" data-view="banks">四大央行速查表</button>
    </div>
    <div class="mc-tools">
      <span class="mc-count" id="mc-count">显示 <b>{len(items)}</b> / {len(items)} 项</span>
      <button type="button" class="mc-btn mc-btn-primary" id="mc-ics-all">导出当前结果 .ics</button>
      <button type="button" class="mc-btn" id="mc-reset">清空筛选</button>
    </div>
  </div>

  <div class="mc-view active" data-mcview="timeline">
    {''.join(group_html)}
    <div class="mc-empty" id="mc-empty">没有匹配的日程。换个关键词，或点「清空筛选」。</div>
  </div>

  <div class="mc-view" data-mcview="banks" id="mc-banks">
    {bank_table}
    <div class="mc-note" style="margin-top:16px">注：美联储 10 月 26 至 27 日举行策略会议（美东日期），无利率决议。点任意日期可直接跳转到时间线里那一天的相关条目。</div>
  </div>

  <div class="mc-foot">
    数据来源：公开日程信息整理，具体时间与安排以各机构官方公告为准。整理自「别等新闻刷屏才反应：2027 年这 37 个日子」。<br>
    由 <a href="about.html">抱走西瓜</a> 维护 · <a href="index.html">AI家AI户</a> · 更新时间 <time datetime="2026-12-31">2026年12月31日</time>
  </div>
</div>
</main>

<nav class="mobile-tabs" id="mobileTabs">
    <a href="index.html" class="mobile-tab"><span class="tab-icon"><span class="icon icon-lg"><svg width="24" height="24" class="icon-home"><use href="img/icons.svg#icon-home"/></svg></span></span>首页</a>
    <a href="models.html" class="mobile-tab"><span class="tab-icon"><span class="icon icon-lg"><svg width="24" height="24" class="icon-models"><use href="img/icons.svg#icon-models"/></svg></span></span>模型库</a>
    <a href="compare.html" class="mobile-tab"><span class="tab-icon"><span class="icon icon-lg"><svg width="24" height="24" class="icon-compare"><use href="img/icons.svg#icon-compare"/></svg></span></span>对比</a>
    <a href="skills.html" class="mobile-tab"><span class="tab-icon"><span class="icon icon-lg"><svg width="24" height="24" class="icon-skills"><use href="img/icons.svg#icon-skills"/></svg></span></span>技能包</a>
</nav>
<script>{js}</script>
</body>
</html>
'''
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(doc)
    print("生成:", OUT, "| 大小:", len(doc.encode("utf-8")), "bytes | 条目:", len(items))

if __name__ == "__main__":
    main()
