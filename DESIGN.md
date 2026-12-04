# Toolkit Dark 디자인 시스템

ops-tools의 모든 도구와 런처(`dltmddn09/launcher`)가 따르는 공통 디자인 규칙.
참고 원본: Refero Styles의 AuthKit(WorkOS) 스타일 — 남색 배경, 차가운 푸른 빛, 반투명 패널.
기준 구현: `heybox-calculator/index.html`(도구 페이지), 런처 `index.html`(허브 페이지).

새 도구를 만들거나 기존 도구를 바꿀 때는 **기준 구현에서 CSS를 그대로 가져와** 쓰고, 아래 규칙을 지킨다.

---

## 1. 색상 토큰

```css
:root {
  --canvas: #05060f;                    /* 페이지 배경. 섹션을 다른 색으로 칠하지 않는다 */
  --tile: rgba(186,214,247,0.025);      /* 패널 바탕 */
  --tile-hi: rgba(186,214,247,0.06);    /* 패널 hover/포커스 */
  --line: rgba(186,207,247,0.10);       /* 기본 테두리 */
  --line-hi: rgba(186,207,247,0.22);    /* 강조 테두리 */
  --rim: rgba(220,232,255,0.10);        /* 패널 위쪽 안쪽 빛 (inset 0 1px 0) */
  --frost: #98c0ef;                     /* 포인트 색 */
  --frost-hi: #d8ecf8;
  --ice: #d1e4fa;                       /* 강조 텍스트 */
  --glint: #c2ccff;                     /* 회전 테두리 빛, 포커스 */
  --text: #c7d3ea;                      /* 일반 텍스트 */
  --body: #b3bdd0;                      /* 설명 텍스트 (12-04 #9da7ba에서 밝힘) */
  --muted: #98a1b4;                     /* 보조 텍스트 (12-04 #81899b에서 밝힘) */
  --warn: #f0a8bd;                      /* 경고·에러 */
  color-scheme: dark;
}
```

구분(카테고리)별 색이 필요하면 런처의 `--c0`~`--c4`를 쓴다:
`#98c0ef`(서리 파랑) `#8fdcc8`(민트) `#e9c08f`(호박) `#c2b5ff`(라일락) `#f0a8bd`(장미).

## 2. 타이포그래피 (한글 기준)

- 폰트: Pretendard Variable 동적 서브셋
  ```html
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  ```
  ```css
  font-family: 'Pretendard Variable', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif;
  letter-spacing: -0.01em;
  word-break: keep-all;   /* 단어 중간 줄바꿈 금지 */
  ```
- 제목(h1): 700, 자간 -0.03em. 도구 페이지 34px, 런처 76px.
- 카드 제목: 600~650, 자간 -0.02em.
- 본문: 14~16px, 줄간격 1.6 이상. **기본 굵기 500**(body에 지정). 400은 어두운 배경에서 얇아 보여 가독성이 떨어진다(2026-12-04 사용자 지적).
- 라벨·항목명·보조 버튼 글자: 600. 라벨은 `--text` 색.
- 숫자: `font-variant-numeric: tabular-nums`.
- **하지 말 것**: AuthKit 원본처럼 제목을 500으로 얇게 쓰기, 영문용 큰 음수 자간(-1px 등), 라벨을 대문자+넓은 자간으로 쓰기. 한글에서 외국인이 만든 간판처럼 보인다.

## 3. 컴포넌트

| 이름 | 핵심 스타일 |
|---|---|
| 패널 `.card` | `--tile` 바탕, `--line` 테두리, radius 18px, `box-shadow: inset 0 1px 0 var(--rim)`. 바깥 그림자로 띄우지 않는다 |
| 라벨 `.label` | 13px `--muted`, 앞에 5px 빛나는 점 |
| 입력칸 | 바탕 `rgba(5,6,15,.55)`, radius 12px. `.field-box`로 감싸면 포커스 시 테두리를 빛이 돈다 |
| 보조 버튼 `.link-btn` | 캡슐(999px), 패널보다 밝은 바탕(위→아래 그라데이션)과 진한 테두리(0.34), 살짝 띄우는 그림자, 외부 링크 `↗`는 작은 원 안에. hover 시 1px 떠오름. 패널과 같은 재질로 두면 버튼으로 인지되지 않는다(2026-12-04 사용자 지적) |
| 주 버튼 `.btn` | 캡슐, `linear-gradient(180deg,#e3efff,#a9c8f0)`, 어두운 글자, hover 시 빛줄기가 지나감. 페이지당 하나만 |
| 결과 숫자 `.r-count` | 28px 600 흰색 + `text-shadow: 0 0 18px rgba(152,192,239,.45)` |
| 에러 `.error` | `--warn` 글자, 옅은 장미색 바탕 박스 |
| 뒤로가기 `.back` | 맨 위 "← Toolkit", 런처(https://dltmddn09.github.io/launcher/)로 연결 |

## 4. 모션

| 효과 | 쓰는 곳 | 구현 |
|---|---|---|
| 네온 점등 | 페이지 제목 | 글자를 span으로 나눠 가운데부터 바깥쪽으로 `ignite` 키프레임(깜빡임 2회 → 빛 번짐 → 안정). 끝나면 `::after`로 흰 빛줄기 `sweep` 반복 |
| 차례로 떠오르기 | 헤더·패널 | `.rise` + `style="--i:N"` (70ms 간격, blur 4px → 0) |
| 회전 테두리 빛 | 입력칸 포커스, 카드 hover | `@property --a` + conic-gradient + mask. 클래스 `.field-box` / `.spin-edge` |
| 숫자 카운트업 | 결과 수치 | `setCount(id, n)` — 0부터 550ms. 최종값은 `data-v`에 두고 복사는 `data-v`를 읽는다 |
| 배경 숨쉬기 | 페이지 상단 | `.sky::before` 푸른 빛 무리, 9s 왕복 + 점 격자 |

- **`prefers-reduced-motion`으로 애니메이션을 끄지 않는다.** 사용자 PC의 윈도우 "애니메이션 효과"가 꺼져 있어서, 이 처리를 넣으면 애니메이션이 전부 사라진다(2026-12-04 확인).
- 같은 요소에 `animation`을 두 번 지정하지 않는다. 나중 규칙이 앞의 것을 덮는다(제목에 `.rise`와 `sheen`을 같이 걸었다가 제목 애니메이션이 빠졌던 사례).
- 클래스 이름 충돌 주의: 런처의 `.go`(카드 버튼)와 제목용 클래스가 겹쳐서 깨진 적이 있다.

## 5. 기존 도구를 이 스타일로 바꿀 때 체크리스트

1. 로직·요소 id·함수 이름은 그대로 둔다. 스타일과 마크업 감싸기만 바꾼다.
2. 인라인 `style="..."`로 박힌 버튼은 클래스로 옮긴다.
3. 맨 위에 "← Toolkit" 뒤로가기 링크를 단다.
4. 페이지 제목은 런처 TOOLS 목록의 이름과 맞춘다.
5. 실제 데이터를 넣어 기능이 그대로 동작하는지 확인한다(결과 수치, 복사, 에러 메시지).
6. 커밋은 루트 `CLAUDE.md`의 2단계 규칙(ops-tools → claude-work 포인터)을 따른다.
