import importlib.util, os
BA = '/home/claude/ba/blog-assets'
SRC = {'0324g3': 'v2_0324g3', '05g3': 'v2_05g3', '06g3': 'v2_06g3', '07g3': 'v2_07g3', '09g3': 'v2_09g3', '10g3': 'v2_10g3'}
C = '①②③④⑤'
_M = {}
def M(code):
    if code not in _M:
        p = f'{BA}/{SRC[code]}/src/m{code}.py'
        s = importlib.util.spec_from_file_location('m' + code, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); _M[code] = m
    return _M[code]

def D(n, clues, sn):
    """clues: {code: 핵심 단서}, sn: (정답, 해설) for 수능"""
    out = {}
    for code in SRC:
        m = M(code)
        out[code] = {n: dict(ans=C[m.ANS[n] - 1], note=m.R[n], clue=clues[code], pt3=n in m.PT3)}
    out['sn27'] = {n: dict(ans=sn[0], note=sn[1], clue=clues['sn27'], pt3=False)}
    return out

TYPES = {'고3': {}}
T = TYPES['고3']

T['purpose'] = dict(
    name='글의 목적', items=[18], color='#1a73e8', sub='편지·공지문에서 “그래서 무엇을 원하는가” 찾기',
    slug='2026-고3-영어-글의-목적-18번-유형-기출-해설',
    tags=['고3 영어 18번', '글의 목적 유형', '영어 목적 문제', '고3 모의고사 기출', '수능 영어 유형별', '고3 영어 유형별 해설'],
    intro='18번은 2점짜리 첫 독해 문항이지만, 여기서 시간을 아껴야 뒤의 3점 문항에 여유가 생깁니다. 7회 문항을 이어서 풀면 “목적 문장이 나오는 자리”가 눈에 들어옵니다.',
    what='글의 목적은 편지·이메일·공지문을 주고 <b>글쓴이가 독자에게 원하는 행동</b>(요청·촉구·문의·통보·거절)을 고르는 유형입니다. 앞부분은 인사와 배경 설명이고, 목적은 대개 <b>후반부의 한 문장</b>에 있습니다.',
    steps=['발문을 보고 글의 형식(편지·공지)과 글쓴이·받는 사람의 관계를 먼저 확인합니다.',
           '<b>I am writing to, I would like to, We urge, Unfortunately, So</b> 같은 신호어 뒤의 문장을 찾습니다.',
           '선택지의 동사(요청·문의·항의·안내·거절)가 그 문장의 동사와 일치하는지 비교합니다. 앞부분의 배경 정보만 담은 선택지는 지웁니다.'],
    data=D(18, {
        '0324g3': 'the column will take a one-month break → 칼럼 휴재 공지',
        '05g3': 'We urge the committee to investigate → 조사 촉구',
        '06g3': 'we would like to request your participation → 대회 참가 요청',
        '07g3': '불법 투기 관리 감독 강화를 촉구',
        '09g3': '해외 출장으로 연설 초대를 거절',
        '10g3': 'Unfortunately … 주문한 사과파이를 준비할 수 없음을 통보',
        'sn27': 'So, I am writing to ask where I can purchase pillows → 구입처 문의'},
        ('⑤', '호텔 숙박 후기(시설·직원·숙면)는 배경이고, <b>So, I am writing to ask where I can purchase pillows like those used at your hotel</b>이 목적입니다 → 호텔 베개의 구입처를 문의하려고(⑤). 침구류 불만(②)은 숙면을 칭찬한 글과 반대입니다.')),
    pattern=['<b>목적 유형 7회 분포</b>: 요청·촉구 3회(5월 조사 촉구, 6월 참가 요청, 7월 단속 촉구), 통보 2회(3월 휴재 공지, 10월 주문 불가), 거절 1회(9월 연설 거절), 문의 1회(수능 구입처 문의). 정답 번호는 ①·⑤가 각각 2회 이상으로 고르게 퍼져 있습니다.',
             '<b>목적 문장의 위치</b>: 7회 모두 글의 <b>후반부</b>에 있었습니다. 특히 So, Unfortunately, We urge처럼 흐름을 바꾸는 말 바로 뒤가 정답의 근거였습니다.',
             '<b>단골 오답</b>: 글 앞부분의 배경(졸업 축하, 숙박 칭찬)을 그대로 옮긴 선택지, 본문에 없는 구체적 수단(감시 카메라, 쓰레기통 설치, 환불 절차)을 덧붙인 선택지가 반복해서 나왔습니다.']
)

T['mood'] = dict(
    name='심경 변화', items=[19], color='#0f9d58', sub='처음 감정 → 전환점 → 나중 감정의 3단 구조',
    slug='2026-고3-영어-심경-변화-19번-유형-기출-해설',
    tags=['고3 영어 19번', '심경 변화 유형', '영어 심경 문제', '고3 모의고사 기출', '수능 영어 유형별', '고3 영어 유형별 해설'],
    intro='19번은 이야기의 앞과 뒤에서 인물의 감정을 각각 한 단어로 고르는 유형입니다. 7회를 이어서 보면 감정이 바뀌는 “전환점”이 늘 비슷한 방식으로 나온다는 것을 알 수 있습니다.',
    what='심경 변화는 짧은 이야기를 읽고 인물의 감정이 <b>A → B</b>로 어떻게 바뀌었는지 고르는 유형입니다. 감정 형용사를 직접 쓰지 않고 <b>표정·몸짓·신체 반응</b>으로 보여 주는 경우가 많아서, 행동을 감정으로 바꾸는 연습이 핵심입니다.',
    steps=['글의 앞부분에서 인물의 첫 감정을 나타내는 단서(표정, 한숨, 심장 박동, 미소)를 표시합니다.',
           '<b>However, But, Then, Suddenly, After a few minutes</b>처럼 상황이 바뀌는 전환점을 찾습니다.',
           '전환점 뒤의 단서로 나중 감정을 정한 뒤, 선택지에서 <b>앞뒤가 모두 맞는</b> 것을 고릅니다. 한쪽만 맞는 선택지가 가장 흔한 함정입니다.'],
    data=D(19, {
        '0324g3': '투명 인간처럼 느낌 → 꽃다발과 소개로 환영받음 (isolated → welcomed)',
        '05g3': 'felt alive with anticipation → heart raced, hands grew sweaty (excited → panicked)',
        '06g3': '멍하니 창밖, 졸음 → opened his mouth, marvelous (bored → amazed)',
        '07g3': 'sinking into despair → felt relief (helpless → relieved)',
        '09g3': '눈물을 닦음 → 사과를 받고 환한 미소 (sad → delighted)',
        '10g3': '설렘, 미소 → 구름·비, 한숨, downhearted (excited → disappointed)',
        'sn27': 'sighed, frown → eyes widened, heart pounding (frustrated → excited)'},
        ('①', '반죽이 부풀지 않아 <b>“Ugh! This isn’t working!”</b>, sighed loudly, with a frown(좌절) → 아빠의 조언대로 베이킹파우더를 넣자 반죽이 부풀고 <b>eyes widened, heart began pounding, eagerly</b>(신남). frustrated → excited(①). 전환점은 Seeing her struggle, … offered some advice입니다.')),
    pattern=['<b>감정 방향</b>: 7회 중 5회가 <b>부정 → 긍정</b>(3월, 6월, 7월, 9월, 수능), 2회가 <b>긍정 → 부정</b>(5월 설렘 → 당황, 10월 설렘 → 실망)이었습니다. 긍정 → 부정이 나올 때는 처음의 기대감(anticipation, smiling)이 강하게 묘사된다는 공통점이 있습니다.',
             '<b>신체 반응 단서</b>: heart raced·pounding(설렘 또는 당황), sighed·lowered his head(실망·좌절), eyes widened·opened his mouth(놀람·흥분)가 반복해서 쓰였습니다. 같은 heart raced라도 앞뒤 상황에 따라 설렘(10월)과 당황(5월)으로 갈립니다.',
             '<b>전환점</b>: However(10월), Within minutes(10월), 다른 사람의 행동(3월 동료의 소개, 9월 친구의 사과, 수능 아빠의 조언)이 감정을 바꾸는 계기로 자주 나왔습니다.']
)

T['claim'] = dict(
    name='필자의 주장', items=[20], color='#c0392b', sub='must · should · not A but B 뒤에 숨은 한 문장',
    slug='2026-고3-영어-필자의-주장-20번-유형-기출-해설',
    tags=['고3 영어 20번', '필자의 주장 유형', '영어 주장 문제', '고3 모의고사 기출', '수능 영어 유형별', '고3 영어 유형별 해설'],
    intro='20번은 필자가 독자에게 “~해야 한다”고 말하는 한 문장을 찾는 유형입니다. 7회를 모아 보면 주장 문장이 어떤 표현으로 나오는지 분명하게 보입니다.',
    what='필자의 주장은 선택지가 모두 <b>“~해야 한다”</b>로 끝나는 우리말 문장입니다. 필자가 독자에게 권하는 행동을 정확히 옮긴 것을 고르되, 범위를 넓히거나 구체적 방법을 덧붙인 선택지를 걸러 내는 것이 핵심입니다.',
    steps=['<b>must, should, ought to, need to, It is important to</b>, 명령문을 찾아 표시합니다. 이 문장이 주장 후보입니다.',
           '<b>not A but B, Just the opposite is true, Rather</b> 뒤가 필자의 진짜 생각입니다. 앞에 나온 통념(A)은 함정입니다.',
           '고른 선택지가 <b>본문에 없는 구체적 수단</b>(기관 설립, 장비 준비, 전문가 동행)을 덧붙이지 않았는지 마지막으로 확인합니다.'],
    data=D(20, {
        '0324g3': 'Just the opposite is true → 인간 활동이라는 점이 지식의 바탕',
        '05g3': 'it must not replace the nurture → 음식이 돌봄을 대신해선 안 됨',
        '06g3': 'not sufficient … must raise participants’ awareness',
        '07g3': 'should benefit you …, not create an escape route',
        '09g3': '평생 학습은 선택이 아니라 필수 → 평생교육 강화',
        '10g3': 'Challenge everything … Do I really know? → 끊임없이 질문',
        'sn27': 'you should study and learn about it → 촬영 전 대상 동물 학습'},
        ('②', '야생 동물 촬영에는 인내·자신감·정밀함이 필요하다는 통념 뒤에 <b>Yet the factor that many don’t consider is preparedness</b> → <b>you should study and learn about it so that you can anticipate its behavior</b>. 촬영하기 전에 대상 동물에 대해 충분히 학습해야 한다(②). ③(카메라·보조 장치 준비)은 preparedness를 장비 준비로 바꾼 함정입니다.')),
    pattern=['<b>주장 신호어</b>: should(7월, 수능), must(5월, 6월), Just the opposite is true(3월), 명령문(10월 Challenge everything)이 쓰였습니다. 9월(평생 학습은 선택이 아니라 필수)을 빼면 모두 이런 표현이 들어간 문장이 정답의 근거였습니다.',
             '<b>통념 → 반박 구조</b>: 3월(과학은 인간 활동이라 약하다 → 반대다), 6월(따라 하기만 하면 된다 → 충분하지 않다), 수능(인내·정밀함 → 준비성)처럼 먼저 흔한 생각을 소개하고 뒤집는 글이 절반 이상이었습니다.',
             '<b>단골 오답</b>: 핵심어는 같지만 구체적 방법을 덧붙인 선택지가 반복됐습니다. 9월 ⑤(평생교육 기관 설립), 수능 ③(카메라·보조 장치 준비), 10월 ③(권위자 의견 존중)이 대표적입니다.']
)
