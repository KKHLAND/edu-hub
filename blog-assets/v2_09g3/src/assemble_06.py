import json, sys
S = json.load(open('secs_09g3.json')); css = open('css.html').read()
REF = sys.argv[1]; LINKS = json.loads(sys.argv[2])  # {"P1":url,"P2":url,"P3":url}
CAT = 'https://kkhland.tistory.com/category/%EB%AA%A8%EC%9D%98%EA%B3%A0%EC%82%AC%20%ED%95%B4%EC%84%A4'
P = {
 'P1': dict(name='함축 의미·어휘·어법', items=['21','29','30','42'],
   title='2026년 9월 고3 영어 모의고사(모평) 고난도 해설 ① 함축 의미·어휘·어법 (21·29·30·42번)',
   intro='함축 의미, 문맥상 낱말의 쓰임(어휘), 어법은 <b>문장 하나하나를 정확히 읽는 힘</b>을 묻는 유형입니다. 2027학년도 9월 모의평가(2026년 9월 2일 시행)에서 이 세 유형의 4문항(21·29·30·42번)을 골라 선택지 다섯 개를 모두 분석했습니다. 21·30·42번이 3점이고, 42번과 한 지문인 41번(제목)도 함께 정리했습니다.',
   rows=[('21','함축 의미','②','3점','사회를 비추는 거울 = 수백만 사용자의 공통점과 공유된 관심사를 드러냄'),('29','어법','③','2점','동명사구 주어 Listening to … → enable이 아니라 enables'),('30','어휘','⑤','3점','only further these initial imbalances and ___ → shorten이 아니라 lengthen'),('42','장문 어휘','④','3점','호기심 어린 불신 집단 44% → indifferent가 아니라 curious')],
   rules=[('밑줄 앞 Since 이유절이 비유를 풀어 준다','거울 = 많은 사람의 모습을 비춤','21'),('동명사·to부정사 주어는 단수','주어 끝 복수 명사는 수식어','29'),('and로 이어진 결과·실험 수치와 방향을 맞춘다','가장 높은 수치를 낸 집단의 특징','30, 42')]),
 'P2': dict(name='빈칸 추론', items=['31','32','33','34'],
   title='2026년 9월 고3 영어 모의고사(모평) 고난도 해설 ② 빈칸 추론 (31~34번)',
   intro='빈칸 추론은 해마다 <b>1등급을 가르는 유형</b>입니다. 2027학년도 9월 모의평가 31~34번 네 문항(33·34번 3점)을 빈칸 문장의 역할, 정답 근거, 다섯 개 선택지의 함정까지 모두 풀었습니다.',
   rows=[('31','빈칸(단어)','①','2점','집단에서 배제되지 않는 것이 생존 문제 → Belonging'),('32','빈칸(구)','⑤','2점','and hence are more difficult to surprise → 자극을 더 잘 예측한다'),('33','빈칸(구)','③','3점','approaching, entering, walking → 묘사를 움직이는 신체에 결부'),('34','빈칸(절)','④','3점','협곡이 너무 멀어도 가까워도 안 됨 → 약간의 노력을 해야 할 때')],
   rules=[('글 끝 빈칸은 반복된 개념을 뒤집은 명사','excluded ↔ Belonging','31'),('and hence 뒤 결과의 원인을 고른다','놀라게 하기 어렵다 ← 예측을 잘한다','32'),('해결책 빈칸은 뒤 예시의 동사들을 요약, 양극단 비교 뒤는 중간','a moving body, a little work','33, 34')]),
 'P3': dict(name='글의 순서·문장 삽입·요약', items=['36','37','38','39','40'],
   title='2026년 9월 고3 영어 모의고사(모평) 고난도 해설 ③ 글의 순서·문장 삽입·요약 (36~40번)',
   intro='글의 순서, 문장 삽입, 요약문은 <b>글의 논리 흐름</b>을 묻는 유형입니다. 2027학년도 9월 모의평가 36~40번 다섯 문항(37·39번 3점)을 지시어·연결어 단서표와 위치별 점검으로 정리했습니다.',
   rows=[('36','글의 순서','③','2점','고객 관리 발언 → (B) That’s a signal, 전화 수 인센티브 → (C) Such mixed signals → (A) 한 측면만 보상'),('37','글의 순서','④','3점','40개 강 → (C) Every salmon river → (A) But whatever the manifestation of difference → (B) And because 자손이 많아'),('38','문장 삽입','⑤','2점','시민 과학의 과학 활동 → 시민 참여는 정부를 돕는다 → Examples 재난 대응'),('39','문장 삽입','③','3점','선율 집중·음색 변화 피하기 → However 선율만으론 부족 → 반복과 다양성의 균형'),('40','요약문','①','2점','more was better → maximizing, selective visibility → strategic')],
   rules=[('Such + 명사는 앞 단락의 구체적 내용을 받는다','Such mixed signals ← 두 신호','36'),('But whatever + 추상 명사는 예들이 나열된 단락 뒤','the manifestation of difference','37'),('앞뒤 내용이 바뀌는 지점, 앞뒤 키워드가 동시에 맞는 자리','citizen engagement, melody alone ↔ variety','38, 39')]),
}
ORDER = ['P1', 'P2', 'P3']
def build(k):
    p = P[k]
    h = [css, '<div class="hd">',
         f'<img src="https://raw.githubusercontent.com/KKHLAND/edu-hub/{REF}/blog-assets/v2_09g3/hard_thumb_{k}.png" alt="{p["title"]}">',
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
    nav = '<div class="nav"><b>📚 2026년 9월 고3 영어 모의고사(모평) 고난도 해설 시리즈</b><ol>'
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
