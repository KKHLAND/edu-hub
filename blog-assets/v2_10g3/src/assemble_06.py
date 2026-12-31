import json, sys
S = json.load(open('secs_10g3.json')); css = open('css.html').read()
REF = sys.argv[1]; LINKS = json.loads(sys.argv[2])  # {"P1":url,"P2":url,"P3":url}
CAT = 'https://kkhland.tistory.com/category/%EB%AA%A8%EC%9D%98%EA%B3%A0%EC%82%AC%20%ED%95%B4%EC%84%A4'
P = {
 'P1': dict(name='함축 의미·어휘·어법', items=['21','29','30','42'],
   title='2026년 10월 고3 영어 모의고사 고난도 해설 ① 함축 의미·어휘·어법 (21·29·30·42번)',
   intro='함축 의미, 문맥상 낱말의 쓰임(어휘), 어법은 <b>문장 하나하나를 정확히 읽는 힘</b>을 묻는 유형입니다. 2026년 10월 20일 시행 고3 전국연합학력평가에서 이 세 유형의 4문항(21·29·30·42번)을 골라 선택지 다섯 개를 모두 분석했습니다. 21·30번이 3점이고, 42번과 한 지문인 41번(제목)도 함께 정리했습니다.',
   rows=[('21','함축 의미','①','3점','번역은 원문을 현상한다 = 새로 지어내지 않고 이미 있는 것을 드러낸다'),('29','어법','③','2점','뒤가 완전한 절 → which가 아니라 in which'),('30','어휘','③','3점','경력 상승이 독창성과 직결 → absent가 아니라 important'),('42','장문 어휘','④','2점','촉각만으로 부족 → 대안을 reject가 아니라 favor')],
   rules=[('neither A nor B 비유는 제3의 의미','한쪽 극단을 담은 선택지 제거','21'),('관계사 뒤 절이 완전한지 먼저 확인','완전하면 in which·where','29'),('since 이유와 밑줄 결과가 맞는지 대조','문제 → 대안 선호가 자연스러운 방향','30, 42')]),
 'P2': dict(name='빈칸 추론', items=['31','32','33','34'],
   title='2026년 10월 고3 영어 모의고사 고난도 해설 ② 빈칸 추론 (31~34번)',
   intro='빈칸 추론은 해마다 <b>1등급을 가르는 유형</b>입니다. 2026년 10월 20일 시행 고3 전국연합학력평가 31~34번 네 문항(33·34번 3점)을 빈칸 문장의 역할, 정답 근거, 다섯 개 선택지의 함정까지 모두 풀었습니다.',
   rows=[('31','빈칸(단어)','④','2점','traits vary, find a range → variation(변이)'),('32','빈칸(구)','⑤','2점','measure the success or failure → 과거 대화의 결과를 분석'),('33','빈칸(구)','⑤','3점','aren’t nearly as tidy, gray areas, open-world → 어떤 데이터 세트도 담을 수 없는 세상'),('34','빈칸(구)','②','3점','folk culture, small circle → 대량 문화가 민속 문화로 끌려 들어감')],
   rules=[('명령문 + and you will ~ 빈칸은 다음 문장과 같은 결과','Do the same … find a range','31'),('One key aspect 빈칸은 다음 문장이 풀어 쓴다','다음 문장의 동사를 요약','32'),('세계의 성격·첫 문장 개념까지 끌어온다','aren’t nearly as tidy, folk culture','33, 34')]),
 'P3': dict(name='글의 순서·문장 삽입·요약', items=['36','37','38','39','40'],
   title='2026년 10월 고3 영어 모의고사 고난도 해설 ③ 글의 순서·문장 삽입·요약 (36~40번)',
   intro='글의 순서, 문장 삽입, 요약문은 <b>글의 논리 흐름</b>을 묻는 유형입니다. 2026년 10월 20일 시행 고3 전국연합학력평가 36~40번 다섯 문항(36·38·40번 3점)을 지시어·연결어 단서표와 위치별 점검으로 정리했습니다.',
   rows=[('36','글의 순서','④','3점','속성 → (C) these attributes, 관찰 불가 → (A) 행동으로 추론 → (B) One may argue … However'),('37','글의 순서','⑤','2점','뇌의 속임수 → (C) For instance 출발 총 → (B) The fact that a pistol → (A) Moreover'),('38','문장 삽입','⑤','3점','다양한 자손 → Some / most → The former … the latter'),('39','문장 삽입','③','2점','경계가 흐릿 → But 과학만 확실한 건 아니다 → Rather, they …'),('40','요약문','①','3점','without even thinking → unconsciously, social cohesion is achieved → strengthens')],
   rules=[('예상 반론(One may argue)은 마지막 단계','앞 단락 끝 소재를 다음 단락이 받는다','36, 37'),('the former/the latter·Rather가 받는 대상 찾기','두 대상·부정 진술이 처음 나오는 문장 뒤','38, 39'),('두 칸을 동시에 본문과 대조','한 칸만 맞는 선택지 함정','40')]),
}
ORDER = ['P1', 'P2', 'P3']
def build(k):
    p = P[k]
    h = [css, '<div class="hd">',
         f'<img src="https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_10g3/hard_thumb_{k}.png" alt="{p["title"]}">',
         f'<p>{p["intro"]}</p>',
         '<div class="lead"><b>이 글의 구성</b> — 문항마다 ① 발문·지문·선택지·해석·어휘 한 장 → ② 지문 구조 → ③ 정답 근거 문장 → ④ 다섯 개 선택지 전부 분석 → ⑤ 핵심 구문 → ⑥ 이 유형 공략법 순서로 정리했습니다.<br>'
         f'<span class="sm">1~45번 전체 해설은 쌤의 이슈노트의 <a href="{CAT}" target="_blank" rel="noopener">모의고사 해설 카테고리</a>에서 볼 수 있습니다. 문제지와 듣기 음원은 <a href="https://www.ebsi.co.kr/ebs/xip/xipc/previousPaperList.ebs" target="_blank" rel="noopener">EBSi 기출문제</a>에서 무료로 받을 수 있습니다.</span></div>',
         f'<h2>{p["name"]} 문항 한눈에 보기</h2><table><tr><th>번호</th><th>유형</th><th>정답</th><th>배점</th><th>어려운 이유</th></tr>' +
         ''.join(f'<tr><td>{a}</td><td>{b}</td><td class="o">{c}</td><td>{d}</td><td class="l">{e}</td></tr>' for a, b, c, d, e in p['rows']) + '</table>']
    for it in p['items']:
        h.append(S[it])
    h.append(f'<h2>{p["name"]} 공략 3원칙</h2><table><tr><th>원칙</th><th>적용 문항</th></tr>' +
             ''.join(f'<tr><td class="l"><b>{i+1}. {a}</b> — {b}</td><td>{c}</td></tr>' for i, (a, b, c) in enumerate(p['rules'])) + '</table>')
    h.append('<div class="tip"><b>복습 체크리스트</b><br>□ 각 문항의 정답 근거 문장을 영어로 다시 찾아 밑줄 그어 보기<br>□ 내가 고른 오답이 왜 틀렸는지 한 줄로 써 보기<br>□ 이미지 속 어휘 체크박스에서 모르는 단어만 골라 지문 문장과 함께 외우기<br>□ 이틀 뒤 해석 없이 지문만 다시 읽기</div>')
    nav = '<div class="nav"><b>📚 2026년 10월 고3 영어 모의고사 고난도 해설 시리즈</b><ol>'
    for kk in ORDER:
        cur = ' <b>(지금 보는 글)</b>' if kk == k else ''
        url = LINKS.get(kk)
        lab = P[kk]['name'] + ' — ' + ', '.join(P[kk]['items']) + '번'
        nav += f'<li><a href="{url}">{lab}</a>{cur}</li>' if url else f'<li>{lab}{cur}</li>'
    nav += f'</ol>· 1~45번 전 문항 해설: <a href="{CAT}" target="_blank" rel="noopener">쌤의 이슈노트 · 모의고사 해설</a></div>'
    h.append(nav)
    h.append('<p class="sm">해설은 현직 영어 교사가 직접 작성했습니다. 문항 원문의 저작권은 출제 기관(서울특별시교육청 등)에 있으며, 학습 목적으로만 활용해 주세요.</p></div>')
    return '\n'.join(h)
for k in ORDER:
    open(f'hard_{k}.html', 'w').write(build(k))
json.dump({k: P[k]['title'] for k in ORDER}, open('titles.json', 'w'), ensure_ascii=False)
print('ok')
