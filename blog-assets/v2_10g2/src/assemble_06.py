import json, sys
S = json.load(open('secs_10g2.json')); css = open('css.html').read()
REF = sys.argv[1]; LINKS = json.loads(sys.argv[2])  # {"P1":url,"P2":url,"P3":url}
CAT = 'https://kkhland.tistory.com/category/%EB%AA%A8%EC%9D%98%EA%B3%A0%EC%82%AC%20%ED%95%B4%EC%84%A4'
P = {
 'P1': dict(name='함축 의미·어휘·어법', items=['21','29','30','42'],
   title='2026년 10월 고2 영어 모의고사 고난도 해설 ① 함축 의미·어휘·어법 (21·29·30·42번)',
   intro='함축 의미, 문맥상 낱말의 쓰임(어휘), 어법은 <b>문장 하나하나를 정확히 읽는 힘</b>을 묻는 유형입니다. 2026년 10월 20일 시행 고2 전국연합학력평가에서 이 세 유형의 4문항(21·29·30·42번)을 골라 선택지 다섯 개를 모두 분석했습니다. 21·29번이 3점이고, 42번과 한 지문인 41번(제목)도 함께 정리했습니다.',
   rows=[('21','함축 의미','⑤','3점','a bird in the hand … = 지금 가진 돈이 나중의 같은 금액보다 가치 있다'),('29','어법','⑤','3점','콤마로만 이어진 두 절 → them이 아니라 whom'),('30','어휘','④','2점','말과 표정이 어긋나야 불신 → smiling이 아니라 displeased'),('42','장문 어휘','③','2점','an occasion to appreciate … → removing이 아니라 providing')],
   rules=[('To put it another way 앞 문장이 밑줄의 뜻','속담을 행동 지침으로 바꾼 선택지 주의','21'),('콤마 뒤 대명사는 접속사 유무부터 확인','없으면 관계대명사(of whom) 자리','29'),('예시의 밑줄은 주제 문장의 조건으로 판정','전환(rather) 뒤는 긍정 방향','30, 42')]),
 'P2': dict(name='빈칸 추론', items=['31','32','33','34'],
   title='2026년 10월 고2 영어 모의고사 고난도 해설 ② 빈칸 추론 (31~34번)',
   intro='빈칸 추론은 해마다 <b>1등급을 가르는 유형</b>입니다. 2026년 10월 20일 시행 고2 전국연합학력평가 31~34번 네 문항(32·34번 3점)을 빈칸 문장의 역할, 정답 근거, 다섯 개 선택지의 함정까지 모두 풀었습니다.',
   rows=[('31','빈칸(단어)','②','2점','설정대로 돌아가는 행동, The default → automation(자동화)'),('32','빈칸(구)','①','3점','SNS로 재판에 압력 → 법원은 대중의 압력에 영향받지 않아야'),('33','빈칸(구)','②','2점','가소성: 평생 변화·적응 → 모든 시기가 적응과 변화의 여지를 허용'),('34','빈칸(구)','④','3점','links, interdependence → 상호 연결성이 작은 실패를 즉시 퍼뜨림')],
   rules=[('빈칸을 다시 가리키는 말(The default)을 찾는다','같은 뜻의 단어가 정답','31'),('비판 대상의 반대 상태가 결론 빈칸','Although 양보절과 반대 방향','32, 33'),('반복되는 개념어를 한 단어로 묶는다','숫자·방향을 뒤집은 선택지 대조','34')]),
 'P3': dict(name='글의 순서·문장 삽입·요약', items=['36','37','38','39','40'],
   title='2026년 10월 고2 영어 모의고사 고난도 해설 ③ 글의 순서·문장 삽입·요약 (36~40번)',
   intro='글의 순서, 문장 삽입, 요약문은 <b>글의 논리 흐름</b>을 묻는 유형입니다. 2026년 10월 20일 시행 고2 전국연합학력평가 36~40번 다섯 문항(37·39·40번 3점)을 지시어·연결어 단서표와 위치별 점검으로 정리했습니다.',
   rows=[('36','글의 순서','⑤','2점','우리는 사용자가 아니다 → (C) So how …? → (B) effective way = 사용성 테스트 → (A) This technique'),('37','글의 순서','③','3점','재평가 → (B) For example 이혼 → (C) these different construals → (A) This example'),('38','문장 삽입','④','2점','여러 용도 → 같은 기준을 쓸 수 없다 → For instance 냉각수'),('39','문장 삽입','⑤','3점','엘리트 문헌 분석 → Yet such sources를 결을 거슬러 → So, for example'),('40','요약문','④','3점','in parallel, rather than sequentially → simultaneously, allowing → enabling')],
   rules=[('질문으로 끝난 단락 다음은 그 답','For example → these + 명사 → This example','36, 37'),('such + 명사가 처음 가리킬 대상 바로 뒤가 자리','For instance가 무엇의 예인지 확인','38, 39'),('A, rather than B에서 B는 함정','sequentially·serially 선택지 제거','40')]),
}
ORDER = ['P1', 'P2', 'P3']
def build(k):
    p = P[k]
    h = [css, '<div class="hd">',
         f'<img src="https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_10g2/hard_thumb_{k}.png" alt="{p["title"]}">',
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
    nav = '<div class="nav"><b>📚 2026년 10월 고2 영어 모의고사 고난도 해설 시리즈</b><ol>'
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
