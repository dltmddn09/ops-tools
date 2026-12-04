# HANDOVER — Toolkit Dark 디자인 적용 작업

claude.ai 세션(2026-12-04)에서 진행한 작업을 Claude Code로 이어받기 위한 문서.
디자인 규칙은 [DESIGN.md](DESIGN.md)에 있다.

## 현재 상태

| 대상 | 저장소 | 상태 |
|---|---|---|
| 런처 (Toolkit) | `dltmddn09/launcher` `main` | 완료·배포됨. 네온 점등 제목, 카드 hover 빛 |
| 헤이박스 판매량 계산기 | `dltmddn09/ops-tools` `main` | 완료·배포됨(12-04 Claude Code에서 좌우 2단·글자 굵기·보조 버튼 보강 후 반영) |
| 패치노트 변환기 | ops-tools `patchnote-converter/` | 미착수 |
| 공지 검색 | ops-tools `notice-search/` | 완료·배포됨(12-04) |
| 다국어 SRT 생성기 | ops-tools `srt-generator/` | 미착수 |
| 코드 발급 품의서 체크 | ops-tools `code-request-check/` | 미착수 |
| DLC 가격 조사 | ops-tools `dlc-pricing-research/` | 미착수 (런처에 없음) |

런처에 있지만 다른 계정 저장소라 이 작업 범위 밖: 공지/dm 툴, 판매량 추출기 (`mate8787.github.io`).

## 이어서 할 일

1. **브랜치 반영**: `design/toolkit-dark`를 확인한 뒤 `main`에 합치고 푸시.
   ```bash
   cd ops-tools
   git fetch origin
   git checkout main && git pull
   git merge --ff-only origin/design/toolkit-dark   # 안 되면 rebase 후 진행
   git push origin main
   ```
2. **상위 레포 포인터 갱신** (CLAUDE.md 2단계 규칙): `claude-work`에서 `ops-tools` 포인터만 커밋하고 `origin master`로 푸시.
   claude.ai 세션에서는 `claude-work` 접근 권한이 없어 이 단계를 하지 못했다.
3. 나머지 도구를 DESIGN.md 체크리스트대로 하나씩 변환. 도구마다 커밋을 나눈다.

## 작업하면서 확인된 사항

- 사용자 PC는 윈도우 "애니메이션 효과"가 꺼져 있다 → `prefers-reduced-motion` 처리 금지.
- 사용자는 디자인 경험이 없고 "예쁘다/별로다"로 판단한다. 변경 후에는 스크린샷이나 실제 페이지로 보여주고 의견을 받는다.
- 레퍼런스는 Refero Styles 페이지의 DESIGN.md(Copy .md)로 전달받는 방식을 쓰기로 했다.
- 영문 제목은 점(픽셀) 전광판 느낌을 원하지 않았다 → 매끈한 글자 + 네온 점등으로 결정.
