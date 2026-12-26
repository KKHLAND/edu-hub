import os
# 학년별·유형별 모의고사 해설 생성기
# 사용: python3 gen.py <day_folder> <type_key> <type_key> <type_key>
import json, os, shutil, sys, importlib.util, asyncio
from types_data import TYPES
BA = '/home/claude/ba/blog-assets'
G3 = [
    ('0324g3', '3월 학평', '2026.3.24', 'v2_0324g3', 'https://kkhland.tistory.com/entry/2026-3월-고3-영어-모의고사-독해-18-30-해설', 'https://kkhland.tistory.com/entry/2026-3월-고3-영어-모의고사-독해-31-45-해설'),
    ('05g3', '5월 학평', '2026.5.7', 'v2_05g3', 'https://kkhland.tistory.com/entry/2026-5월-고3-영어-모의고사-독해-18-30-해설', 'https://kkhland.tistory.com/entry/2026-5월-고3-영어-모의고사-독해-31-45-해설'),
    ('06g3', '6월 모평', '2026.6.4', 'v2_06g3', 'https://kkhland.tistory.com/entry/2026-6월-고3-영어-모의고사-독해-18-30-해설', 'https://kkhland.tistory.com/entry/2026-6월-고3-영어-모의고사-독해-31-45-해설'),
    ('07g3', '7월 학평', '2026.7.8', 'v2_07g3', 'https://kkhland.tistory.com/entry/2026-7월-고3-영어-모의고사-독해-18-30-해설', 'https://kkhland.tistory.com/entry/2026-7월-고3-영어-모의고사-독해-31-45-해설'),
    ('09g3', '9월 모평', '2026.9.2', 'v2_09g3', 'https://kkhland.tistory.com/entry/2026-9월-고3-영어-모의고사-독해-18-30-해설', 'https://kkhland.tistory.com/entry/2026-9월-고3-영어-모의고사-독해-31-45-해설'),
    ('10g3', '10월 학평', '2026.10.20', 'v2_10g3', 'https://kkhland.tistory.com/entry/2026-10월-고3-영어-모의고사-독해-18-30-해설', 'https://kkhland.tistory.com/entry/2026-10월-고3-영어-모의고사-독해-31-45-해설'),
    ('sn27', '2027 수능', '2026.11.19', 'suneung2027/full_v3', 'https://kkhland.tistory.com/entry/2027-수능-영어-빠른-정답-총평', 'https://kkhland.tistory.com/entry/2027-수능-영어-빠른-정답-총평'),
]
G2 = [(c, l, d, f'v2_{c}', f'https://kkhland.tistory.com/entry/2026-{m}-고2-영어-모의고사-독해-18-30-해설', f'https://kkhland.tistory.com/entry/2026-{m}-고2-영어-모의고사-독해-31-45-해설')
      for c, l, d, m in [('0324g2', '3월 학평', '2026.3.24', '3월'), ('06g2', '6월 학평', '2026.6.4', '6월'), ('09g2', '9월 학평', '2026.9.2', '9월'), ('10g2', '10월 학평', '2026.10.20', '10월')]]
G1 = [(c, l, d, f'v2_{c}', f'https://kkhland.tistory.com/entry/2026-{m}-고1-영어-모의고사-독해-18-30-해설', f'https://kkhland.tistory.com/entry/2026-{m}-고1-영어-모의고사-독해-31-45-해설')
      for c, l, d, m in [('0324g1', '3월 학평', '2026.3.24', '3월'), ('06g1', '6월 학평', '2026.6.4', '6월'), ('09g1', '9월 학평', '2026.9.2', '9월'), ('10g1', '10월 학평', '2026.10.20', '10월')]]
ROUNDS = {'고3': G3, '고2': G2, '고1': G1}
DESC = {'고3': ('학평·모평·수능 7회', '7회(3·5·7·10월 학평, 6·9월 모평, 2027 수능)', '학평 · 모평 · 수능 7회 기출'),
        '고2': ('전국연합학력평가 4회', '4회(3·6·9·10월 전국연합학력평가)', '전국연합학력평가 4회 기출'),
        '고1': ('전국연합학력평가 4회', '4회(3·6·9·10월 전국연합학력평가)', '전국연합학력평가 4회 기출')}
CIRC = '①②③④⑤'

def load_m(src, code):
    p = f'{BA}/{src}/src/m{code}.py'
    if not os.path.exists(p):
        return None
    s = importlib.util.spec_from_file_location('m' + code, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m

CSS = open('/home/claude/w10g3/src/out/P2_티스토리.html').read().split('</style>')[0] + '''
.mx table.rd{border-collapse:collapse;width:100%;margin:10px 0;font-size:.93em}
.mx table.rd th,.mx table.rd td{border:1px solid #ccd;padding:6px 6px;text-align:left;vertical-align:top}
.mx table.rd th{background:#eef3f9;text-align:center}
.mx table.rd td.c{text-align:center;white-space:nowrap}
.mx .step{background:#f5f9ff;border-radius:8px;padding:12px 16px;margin:10px 0}
.mx .step ol{margin:6px 0 0 18px;padding:0}
.mx .pat{background:#fbfaf3;border:1px solid #eadfb8;border-radius:10px;padding:14px 18px;margin:14px 0}
</style>'''

def build(day, keys, grade='고3'):
    out = f'{BA}/type/{day}'; os.makedirs(out, exist_ok=True)
    meta = {}; tl = []
    for i, k in enumerate(keys, 1):
        g, k = k.split(':') if ':' in k else (grade, k)
        rounds = ROUNDS[g]; D1, D2, D3 = DESC[g]
        T = TYPES[g][k]; P = f'P{i}'; tl.append((P, T, g))
        imgs = []; items_html = []
        for code, lab, date, src, u1, u2 in rounds:
            groups = [T['items']] if T.get('img') else [[n] for n in T['items']]
            for grp in groups:
                n0 = grp[0]
                fn = T['img'] if T.get('img') else f'q{n0}.png'
                dst = f'{code}_{fn}'
                shutil.copy(f'{BA}/{src}/{fn}', f'{out}/{dst}')
                imgs.append(dst)
                url = u1 if n0 <= 30 else u2
                lbl = f'{grp[0]}~{grp[-1]}번' if len(grp) > 1 else f'{n0}번'
                pts = any(T['data'][code][n].get('pt3') for n in grp)
                if len(grp) > 1:
                    tip = ''.join(f'<p><b>{n}번 정답 {T["data"][code][n]["ans"]}</b>' + (' <span class="pt">[3점]</span>' if T['data'][code][n].get('pt3') else '') + f' · {T["data"][code][n]["note"]}</p>' for n in grp)
                else:
                    tip = f'<p><b>정답 {T["data"][code][n0]["ans"]}</b> · {T["data"][code][n0]["note"]}</p>'
                items_html.append(
                    f'<div class="item"><h3>{lab}<span class="ty">{date} · {lbl}</span>'
                    + ('<span class="pt">[3점]</span>' if pts and len(grp) == 1 else '') + '</h3>'
                    + f'<!--IMG:{dst}|2026학년도 {g} 영어 {lab} {lbl} {T["name"]} 발문 지문 선택지 해석 어휘-->'
                    + f'<div class="tip">{tip}'
                    + f'<p class="small">▶ <a href="{url}">{lab} 전체 해설 보기</a></p></div></div>')
        rows = ''.join(f'<tr><td class="c">{lab}</td><td class="c">{n}번</td><td class="c">{T["data"][code][n]["ans"]}</td><td>{T["data"][code][n]["clue"]}</td></tr>'
                       for code, lab, date, *_ in rounds for n in T['items'])
        num = T.get('num') or '·'.join(str(n) for n in T['items'])
        title = f'2026학년도 {g} 영어 {T["name"]} 유형 기출 모음 ({num}번) — {D1} 해설'
        html = (CSS + '\n<div class="mx">\n<!--THUMB-->\n'
            + f'<p>2026학년도 {g} 영어 모의고사 <b>{D2}</b>에 나온 <b>{T["name"]}({num}번)</b> 문항을 한 곳에 모았습니다. {T["intro"]}</p>\n'
            + '<div class="how"><b>이렇게 공부하세요</b><br>① 아래 풀이 전략을 먼저 읽고 → ② 회차별 문항을 시간을 재며 풀어 본 뒤 → ③ 쌤의 해설로 정답 근거를 확인하고 → ④ 마지막의 출제 패턴 정리로 유형 감각을 굳히세요.</div>\n'
            + f'<h2>{T["name"]} 유형, 이것만 알면 된다</h2><p>{T["what"]}</p>'
            + '<div class="step"><b>풀이 전략 3단계</b><ol>' + ''.join(f'<li>{s}</li>' for s in T['steps']) + '</ol></div>\n'
            + '<h2>회차별 정답과 핵심 단서</h2><table class="rd"><tr><th>회차</th><th>번호</th><th>정답</th><th>핵심 단서</th></tr>' + rows + '</table>\n'
            + '<h2>회차별 문항 해설</h2>\n' + '\n'.join(items_html) + '\n'
            + f'<h2>2026학년도 {T["name"]} 출제 패턴 정리</h2><div class="pat">' + ''.join(f'<p>{p}</p>' for p in T['pattern']) + '</div>\n'
            + '<div class="nav"><b>📚 회차별 전체 해설</b><ul>' + ''.join(f'<li><a href="{u1}">{lab} 해설</a></li>' for code, lab, date, src, u1, u2 in rounds) + '</ul></div>\n'
            + '<p class="small">해설지는 현직 영어 교사가 직접 만든 자료입니다. 문항 원문의 저작권은 출제 기관(시·도교육청, 한국교육과정평가원)에 있으며, 학습 목적으로만 활용해 주세요.</p>\n</div>')
        open(f'{out}/{P}_티스토리.html', 'w').write(html)
        meta[P] = dict(title=title, slug=T['slug'], tags=T['tags'], images=imgs, category='유형별 모의고사')
    json.dump(meta, open(f'{out}/meta.json', 'w'), ensure_ascii=False, indent=1)
    asyncio.run(thumbs(out, tl))
    return meta

async def thumbs(out, lst):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 675})
        for P, T, grade in lst:
            c = T.get('color', '#1a73e8'); num = T.get('num') or '·'.join(str(n) for n in T['items'])
            await pg.set_content(f"""<html><body style="margin:0"><div style="width:1200px;height:675px;box-sizing:border-box;
background:#fbfaf6;font-family:'Noto Sans CJK KR';padding:66px 80px;position:relative;border-top:18px solid {c}">
<div style="font-size:34px;color:#555;font-weight:500">2026학년도 {DESC[grade][2]}</div>
<div style="font-size:86px;font-weight:900;margin-top:24px;color:#111;line-height:1.1">{grade} 영어 유형별 해설</div>
<div style="font-size:{116 if len(T['name'])<=9 else 84}px;font-weight:900;color:{c};margin-top:14px;line-height:1.1">{T['name']} <span style="font-size:64px;white-space:nowrap">({num}번)</span></div>
<div style="font-size:40px;margin-top:30px;color:#333;font-weight:700">{T['sub']}</div>
<div style="position:absolute;right:80px;bottom:56px;font-size:30px;color:#777;font-weight:700">{os.environ.get('BRAND','쌤의 이슈노트')} · 유형별 모의고사</div>
</div></body></html>""")
            await pg.screenshot(path=f'{out}/thumb_{P}.png')
        await b.close()

if __name__ == '__main__':
    m = build(sys.argv[1], sys.argv[2:])
    for k, v in m.items(): print(k, v['title'], v['slug'], len(v['images']))
