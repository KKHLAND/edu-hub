import json, sys
S = json.load(open('secs_10g1.json')); css = open('css.html').read()
REF = sys.argv[1]; LINKS = json.loads(sys.argv[2])  # {"P1":url,"P2":url,"P3":url}
CAT = 'https://kkhland.tistory.com/category/%EB%AA%A8%EC%9D%98%EA%B3%A0%EC%82%AC%20%ED%95%B4%EC%84%A4'
P = {
 'P1': dict(name='함축 의미·어휘·어법', items=['21','29','30','42'],
   title='2026년 10월 고1 영어 모의고사 고난도 해설 ① 함축 의미·어휘·어법 (21·29·30·42번)',
   intro='함축 의미, 문맥상 낱말의 쓰임(어휘), 어법은 <b>문장 하나하나를 정확히 읽는 힘</b>을 묻는 유형입니다. 2026년 10월 20일 시행 고1 전국연합학력평가에서 이 세 유형의 4문항(21·29·30·42번)을 골라 선택지 다섯 개를 모두 분석했습니다. 21·29·30번이 3점이고, 42번과 한 지문인 41번(제목, 3점)도 함께 정리했습니다.',
   rows=[('21','함축 의미','①','3점','타이타닉호의 갑판 의자 재배치 = 경력을 개선하지 못하는 쓸모없는 행동'),('29','어법','②','3점','주어 their property 뒤 본동사가 없음 → making이 아니라 makes'),('30','어휘','③','3점','expansion + at the expense of → 회사의 자유는 decreased가 아니라 increased'),('42','장문 어휘','⑤','2점','they can reduce environmental impact → powerless가 아니라 powerful')],
   rules=[('비유는 앞 사례와 바로 뒤 결론으로 푼다','비유 속 물건을 그대로 살린 선택지 주의','21'),('긴 of 수식어 뒤에는 본동사부터 확인','문장에 동사가 없으면 -ing 자리가 정답','29'),('득실·결과 표현의 방향을 화살표로','at the expense of, and 뒤 결과','30, 42')]),
 'P2': dict(name='빈칸 추론', items=['31','32','33','34'],
   title='2026년 10월 고1 영어 모의고사 고난도 해설 ② 빈칸 추론 (31~34번)',
   intro='빈칸 추론은 해마다 <b>1등급을 가르는 유형</b>입니다. 2026년 10월 20일 시행 고1 전국연합학력평가 31~34번 네 문항(33·34번 3점)을 빈칸 문장의 역할, 정답 근거, 다섯 개 선택지의 함정까지 모두 풀었습니다.',
   rows=[('31','빈칸(단어)','②','2점','isn’t usually enough of anything + however → Star Trek에는 희소성이 없다'),('32','빈칸(구)','②','2점','outward signal that indicates they listened → 들었다는 것을 보여 줘야'),('33','빈칸(구)','⑤','3점','not merely a background (as commonly supposed) → 장소 = 수동적 배경이라는 생각에 도전'),('34','빈칸(구)','⑤','3점','take as a given, just accept and move on → 다른 수준을 다 설명하지 않고도')],
   rules=[('however 빈칸은 앞 전제의 반대 상황','글 끝 요약 단어로 검증(abundant)','31'),('나열 속 빈칸은 앞 항목과 겹치지 않는 새 조건','This last part is key 뒤가 설명','32'),('통념 반박·반복 표현이 빈칸을 증명한다','as commonly supposed, take as a given','33, 34')]),
 'P3': dict(name='글의 순서·문장 삽입·요약', items=['36','37','38','39','40'],
   title='2026년 10월 고1 영어 모의고사 고난도 해설 ③ 글의 순서·문장 삽입·요약 (36~40번)',
   intro='글의 순서, 문장 삽입, 요약문은 <b>글의 논리 흐름</b>을 묻는 유형입니다. 2026년 10월 20일 시행 고1 전국연합학력평가 36~40번 다섯 문항(37번 3점)을 지시어·연결어 단서표와 위치별 점검으로 정리했습니다.',
   rows=[('36','글의 순서','②','2점','빛의 색 → (B) The same is true of sound → (A) that disturbance, 나무 수수께끼 → (C) No'),('37','글의 순서','③','3점','대면 협업 → (B) this = seamless, However 원격 → (C) For example 화상 회의 → (A) So 인위적 이음매'),('38','문장 삽입','④','2점','What they found was astonishing → 반복될수록 믿음 상승 → In other words'),('39','문장 삽입','②','2점','수압도 작용 → 안팎 압력을 같게 → To achieve this'),('40','요약문','①','2점','understood by all → broadly, beneficial to both → benefiting')],
   rules=[('The same is true·No/Yes는 앞 내용을 요구한다','다른 대상의 같은 원리, 질문','36'),('일반 진술 → For example → So','However로 대비, 예시, 결론','37'),('In other words·To achieve this가 받는 대상을 찾는다','받을 대상이 없는 문장 바로 앞이 빈자리','38, 39')]),
}
ORDER = ['P1', 'P2', 'P3']
def build(k):
    p = P[k]
    h = [css, '<div class="hd">',
         f'<img src="https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_10g1/hard_thumb_{k}.png" alt="{p["title"]}">',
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
    nav = '<div class="nav"><b>📚 2026년 10월 고1 영어 모의고사 고난도 해설 시리즈</b><ol>'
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
