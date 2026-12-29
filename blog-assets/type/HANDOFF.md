# 모의고사 유형별 해설 — 인수인계 (2026-12-29 기준)

새 프로젝트의 Claude가 이 문서를 먼저 읽고 작업을 이어 간다.

## 1. 지금 상태
- **매일 발행 중단(2026-12-26~).** '쌤의 이슈노트'(kkhland.tistory.com)의 모의고사 해설 글을 '고등영어 모의고사 해설'(https://kkhlandbr.tistory.com/)로 사용자가 옮기는 중이다.
- **발행 완료:** 고3 전 유형, 고2 전 유형, 고1 18~22번이 kkhland의 '유형별 모의고사 해설' 카테고리에 올라가 있다.
- **남은 것:** 고1 15편(23번 주제 ~ 43~45번 장문)은 **생성만 끝났고 아직 어디에도 올리지 않았다.**
  - kkhlandbr은 임시저장이 100개(티스토리 최대치)라 임시저장할 수 없었다. 사용자는 "준비만 해 두기"를 골랐다.
  - 사용자가 요청하면 kkhlandbr에 발행하거나 임시저장한다.

## 2. 파일 위치 (GitHub KKHLAND/edu-hub, 브랜치 blog-assets)
- 생성기: `blog-assets/type/src/gen.py`, `blog-assets/type/src/types_data.py`
  - 썸네일 하단 문구는 환경변수 `BRAND`로 바꾼다. kkhlandbr용은 `BRAND='고등영어 모의고사 해설'`.
- 진행 기록: `blog-assets/type_queue.json`
  - 각 code에 done, url, published, prepared를 적는다.
  - status, target_blog_next, kkhlandbr_note도 이 파일에 있다.
- 남은 15편 생성물(커밋 f19230e):
  - `blog-assets/type/g1_d04/` P1~P8: 23, 24, 25, 26, 27·28, 29, 30, 31·32
  - `blog-assets/type/g1_d05/` P1~P7: 33·34, 35, 36·37, 38·39, 40, 41·42, 43~45
  - 폴더마다 P*_티스토리.html, meta.json(제목·슬러그·태그), thumb_P*.png, 문항 이미지가 있다.
- 회차 원본 모듈: `blog-assets/v2_<code>/src/m<code>.py` (ANS, PT3, R)
  - 0324g1과 0324g2는 게시된 글에서 복원한 것이다.
  - 0324g2의 R[42], R[44], R[45]는 문제지를 보고 고쳤다.
- 본문 불러오기 스크립트: `blog-assets/v2prep.js`
  - `__v2(BASE, 'Pn', 일, 시, 분)` 형식으로 부른다.

## 3. 발행 방법
스킬 `mock-exam-type-publish`에 단계별 절차가 있다. 핵심만 적으면 다음과 같다.
- 글쓰기 화면 `/manage/newpost/`에서 저장된 글 확인창이 뜨면 Escape를 눌러 새 글로 시작한다. 캡차를 다시 해야 할 때만 Return으로 복원한다.
- 본문을 v2prep.js로 넣은 뒤 순서대로 진행한다.
  1. 제목
  2. 카테고리
  3. 태그 6개
  4. 본문 넛지(End, space, BackSpace)
  5. 완료 → 공개 → 대표이미지(thumb_Pn.png) → 슬러그 → 예약 시간
  6. 공개 발행 → 캡차는 사용자가 입력하므로 SendUserMessage로 요청한다
- 확인: `/manage/posts.json?category=-3&page=1&searchKeyword=&searchType=title&visibility=all`에서 RESERVED_PUBLIC 상태와 퍼머링크가 맞는지 본다.
- 주의할 점:
  - 이전 글의 태그나 썸네일이 남아 있으면 지운다.
  - 캡차를 늦게 넣은 뒤 다시 누르면 '저장 중'에서 멈출 수 있다. 그때는 posts.json으로 저장되지 않았는지 확인하고, 새로 고친 뒤 처음부터 다시 한다.

## 4. 사용자가 정한 규칙
- 하루 2편, 12:00과 12:30에 예약한다. 13:00보다 늦지 않게 한다. 주말에도 발행한다.
- 티스토리 하루 글 수는 09:07 팩트체크 글을 포함해 5편 이하로 한다.
- 카카오 로그인과 캡차는 사용자가 한다.
- 브라우저는 그때 연결된 Chrome을 쓴다. 여러 개가 연결되어 있으면 select_browser로 고른다.
- 커밋 메시지 끝에 Co-Authored-By 줄을 붙인다.

## 5. kkhlandbr에서 처음 발행할 때 확인할 것
- **카테고리:** 이전 중인 글은 '유형별' 카테고리로 보인다. 사용자에게 확인한다.
- **임시저장 여유:** 현재 100개로 가득 차 있다.
- **링크:** 글 끝 '회차별 전체 해설' 링크는 아직 kkhland 주소다. 회차별 글도 옮겼다면 gen.py의 G1 목록 URL을 바꾸고 다시 생성한다.
- **하루 발행 편수:** 사용자에게 다시 확인한다.
