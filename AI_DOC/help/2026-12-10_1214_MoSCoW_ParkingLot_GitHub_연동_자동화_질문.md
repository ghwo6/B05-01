# MoSCoW + Parking Lot 실전 운영법 및 GitHub 연동·자동화 가이드

- **질문 일시**: 2026-12-10 12:14
- **질문 내용**:
  1. MoSCoW 우선순위 + 주차장(Parking Lot) 기법을 사용하려고 한다면 추천하는 방식이 있는지?
  2. GitHub 도구를 쓰려면 GitHub에서 수정해야 하고, `.md`로 관리하려면 `.md`와 GitHub 양쪽에서 수정해야 하는지? GitHub에서 제공하는 자동화 방법이 있는지?
  3. MoSCoW 방법론을 쓰면서도 GitHub에 연동할 수 있는지? 칸반에 해당하는 내용만 되는 건 아닌지? Issue로 만들어도 결국 Todo만 되는 건 아닌지?

---

## 답변

## 1. MoSCoW + Parking Lot 실전 운영 추천 방식

`B05-01`처럼 **필수 과제 + 보너스 과제 + 학습 메모**가 섞여 있는 1인 개발 환경에서는, **전체 체크리스트(`todolist/todolists.md`)와 별개로 실행용 보드 1개(`AI_DOC/moscow_board.md`)를 에디터 탭에 고정해 '2층 구조(실행층 + 주차장)'로 운영**하는 방식이 가장 빠르고 오래 갑니다.

### 추천 구조
- **상단 (`Doing`)**: 지금 당장 손대고 있는 작업 **최대 1~2개만** 배치
- **중단 (`MoSCoW` 4구간)**:
  - **Must**: 필수 과제 핵심 기능 (완료 전까지 `Could` 착수 금지)
  - **Should**: 필수 직후 챙길 품질·검증(단위 테스트, AST 금지 구문 감사, docstring)
  - **Could**: 여유 있을 때 진행할 보너스 과제 및 심화 리팩토링
  - **Won't**: 이번 범위에서 제외할 항목(욕심 방지선)
- **하단 (`Parking Lot`)**: 작업 중 떠오른 잡생각·궁금증·미루고 싶은 항목 임시 보관함

### 망하지 않는 운영 규칙 3가지
1. **작업 중에는 `Parking Lot`만 건드리기 (5초 컷)**: 분류 고민 없이 한 줄만 던져두고 즉시 원래 작업으로 복귀한다.
2. **하루 마무리(또는 한 단계 완료 후) 3분 정리**: `Parking Lot` 항목을 훑어보며 `Must` / `Should` / `Could`로 승격하거나 불필요하면 삭제·`Won't` 처리한다.
3. **철칙**: `Must`가 100% 끝나기 전에는 `Could`에 손대지 않는다.

---

## 2. `.md` 파일 vs GitHub 이중 관리 문제와 GitHub 공식 자동화

### 원칙: Single Source of Truth (단일 원본)
`.md` 파일과 GitHub Projects를 **둘 다 수동으로 고치면** 금방 싱크가 어긋나고 관리 피로도가 커집니다. 반드시 **한쪽만 원본으로 정하거나 단방향 자동화**를 써야 합니다.

### GitHub이 공식 제공하는 자동화 방법 3가지

#### ① 커밋 메시지 연동 + GitHub Projects 기본 워크플로 (가장 쉬움)
- GitHub Projects에는 기본 내장 자동화(**Built-in Workflows**)가 포함되어 있습니다.
- 이슈를 생성하면 보드에 자동 추가되고, 커밋 메시지에 **`Closes #3`** 또는 **`Fixes #3`**을 적어 `git push`하면 **이슈가 자동 종료되면서 보드 카드도 자동으로 `Done`으로 이동**합니다.

#### ② GitHub 공식 CLI (`gh`) — 브라우저 없이 터미널에서 관리
GitHub 공식 CLI 도구 `gh`를 사용하면 웹에 들어가지 않고 에디터 터미널에서 바로 이슈와 라벨을 조작할 수 있습니다.

```bash
# 새 할 일 / Parking Lot 이슈 등록 (라벨로 MoSCoW 구분)
gh issue create --title "이중 연결 리스트 O(1) 구현" --label "Must"

# 현재 열려 있는 이슈 목록 확인
gh issue list

# 특정 라벨(예: Must)만 필터링해 조회
gh issue list --label "Must"

# 이슈 완료 처리
gh issue close 3
```

#### ③ GitHub Actions (`.github/workflows/`) — `.md` 푸시 시 단방향 자동 동기화
- 에디터에서 `.md` 파일만 수정하고 싶다면, `git push` 시 GitHub Actions가 변경된 체크박스(`- [ ]` / `- [x]`)나 코드 주석(`TODO:`)을 읽어 GitHub Issue를 자동 생성·종료하도록 구성할 수 있습니다.
- **주의**: `.md` ↔ GitHub **양방향** 동기화는 충돌(merge conflict)이 잦으므로 **단방향(`.md` → GitHub 또는 GitHub → `.md`)**으로만 설계하는 것이 정석입니다.

---

## 3. MoSCoW 방법론도 GitHub에 연동할 수 있을까? (`Todo`만 되는 게 아닌 이유)

결론부터 말하면 **GitHub Projects는 단순 칸반(`Todo / In Progress / Done`) 전용 도구가 아니라 커스텀 필드와 다중 뷰(View)를 지원하는 데이터베이스**이므로, **MoSCoW + Parking Lot을 그대로 구현**할 수 있습니다.

### ① 이슈 하나에 '2개의 축'을 동시에 부여
GitHub Projects에서는 기본 `Status` 외에 **커스텀 Single Select 필드**를 마음대로 추가할 수 있습니다.
- **축 1 — `Status` (진행 상태)**: `Parking Lot` / `Todo` / `Doing` / `Done` *(열 이름 자유 편집 가능)*
- **축 2 — `MoSCoW` (우선순위 커스텀 필드 또는 라벨)**: `Must` / `Should` / `Could` / `Won't`

### ② 이슈가 `Todo`에만 쌓이지 않게 쓰는 3가지 기능
1. **Group by 기준 변경 (`MoSCoW` 전용 보드)**:
   - Board View에서 그룹 기준을 `Status` 대신 **`MoSCoW` 필드**로 바꾸면 열 자체가 바로 아래와 같이 구성됩니다.
     ```text
     | 🔴 Must | 🟠 Should | 🟡 Could | ⚪ Won't | 🅿️ Parking Lot |
     ```
2. **같은 데이터로 여러 탭(View) 동시 운영**:
   - **탭 1 (`MoSCoW 전체 분류`)**: `Group by: MoSCoW`로 우선순위 배치
   - **탭 2 (`Must 집중 칸반`)**: 필터 `moscow:Must` + `Group by: Status`(`Todo / Doing / Done`) → `Could`나 `Parking Lot`을 화면에서 가리고 필수 작업만 집중
   - **탭 3 (`Table View`)**: 표 형태로 한눈에 정렬·필터링
3. **`Draft Item`으로 `Parking Lot` 가볍게 메모**:
   - 정식 Issue를 만들지 않고도 보드의 `Parking Lot` 열에 **임시 메모 카드(Draft)**를 한 줄로 바로 적어둘 수 있습니다. 나중에 진짜 구현하기로 결정했을 때만 클릭 한 번으로 `Convert to issue`로 전환하면 됩니다.

### ③ 커밋 자동화와의 결합
- `MoSCoW = Must`가 붙은 이슈 `#3`을 구현하고 `git commit -m "Implement DLL (Closes #3)"` 후 푸시하면, **`MoSCoW` 우선순위 기록은 유지된 채 `Status`만 자동으로 `Done`으로 이동**합니다.

---

## 4. 나에게 맞는 선택 요약

| 원하는 스타일 | 추천 원본(Single Source of Truth) | 운영 조합 |
| :--- | :--- | :--- |
| **세팅 없이 지금 당장 코딩에 집중** | 로컬 마크다운 (`AI_DOC/moscow_board.md`) | 에디터 탭 고정 + `git push`로 백업 |
| **현업 GitHub 보드·자동화 체험** | GitHub Issues + GitHub Projects | 커스텀 필드(`MoSCoW`) + `gh` CLI + 커밋 `Closes #번호` |
