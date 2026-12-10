# GitHub Projects × MoSCoW + Parking Lot 연동 따라하기 가이드

- **질문 일시**: 2026-12-10 12:16
- **질문 내용**: 해당 연동 방법 알려줘 내가 따라해보게 md파일로 만들어주고

---

## 답변

GitHub 저장소(`https://github.com/ghwo6/B05-01`)를 기준으로 **처음부터 끝까지 그대로 따라 할 수 있는 단계별 연동 가이드**입니다. 1~5단계는 웹 브라우저만으로 약 5~10분이면 세팅이 끝나며, 6단계는 터미널에서 더 편하게 쓰고 싶을 때 선택적으로 진행하시면 됩니다.

---

## Step 1. 저장소에 MoSCoW 라벨(Label) 5개 만들기

이슈를 만들 때 우선순위를 바로 붙일 수 있도록 라벨을 먼저 만들어 둡니다.

1. 브라우저에서 `https://github.com/ghwo6/B05-01` 접속
2. 상단 탭 **Issues** → 우측 **Labels** 버튼 클릭
3. **New label** 버튼을 눌러 아래 5개 라벨을 생성합니다.

| 라벨 이름 | 설명 (Description) | 추천 색상 코드 |
| :--- | :--- | :---: |
| `Must` | 필수 과제 핵심 기능 (최우선) | `#D73A4A` (빨강) |
| `Should` | 필수 완료 직후 챙길 테스트·품질 항목 | `#FBCA04` (노랑) |
| `Could` | 여유 있을 때 진행할 보너스·심화 | `#0E8A16` (초록) |
| `Won't` | 이번 과제 범위 제외 항목 | `#CFD3D7` (회색) |
| `Parking Lot` | 작업 중 떠오른 보류 메모·질문 | `#1D76DB` (파랑) |

---

## Step 2. GitHub Projects 보드 만들고 `MoSCoW` 필드 추가하기

1. `B05-01` 저장소 상단 탭 **Projects** 클릭
2. **Link a project** 버튼 옆 드롭다운(`▾`) → **New project** 클릭
3. 템플릿 선택 창에서 **Board** 선택 후 프로젝트 이름 입력 (예: `B05-01 Mini Redis`) → **Create project** 클릭

### ① 기본 `Status` 열에 `Parking Lot` 추가하기
1. 보드 맨 오른쪽의 **`+` (Add column)** 또는 우측 상단 **`...` → Settings → Status** 클릭
2. 아래 4개 옵션이 되도록 추가/정렬합니다.
   - `Parking Lot` (임시 보류·메모)
   - `Todo` (할 일)
   - `In Progress` (지금 집중 중 — 최대 1~2개)
   - `Done` (완료)

### ② `MoSCoW` 커스텀 필드 만들기
1. 우측 상단 **`...` → Settings** 이동
2. 좌측 메뉴 **Custom fields** 아래 **`+ New field`** 클릭
3. 아래처럼 입력 후 **Save**:
   - **Field name**: `MoSCoW`
   - **Field type**: **`Single select`**
   - **Options**:
     - `Must` (빨강)
     - `Should` (주황/노랑)
     - `Could` (초록)
     - `Won't` (회색)

---

## Step 3. 뷰(View) 2개 만들기 (MoSCoW 보드 + Must 집중 칸반)

같은 이슈 데이터를 **두 가지 시점(탭)**으로 번갈아 볼 수 있게 세팅합니다.

### 탭 1: `MoSCoW Board` (전체 우선순위 분류용)
1. 상단 첫 번째 탭 이름(`View 1`) 옆 `▾` 클릭 → **Rename** → `MoSCoW Board`
2. 탭 설정에서 **Layout: Board** 확인 후, **Column by** (또는 **Group by**)를 `Status`에서 **`MoSCoW`**로 변경
   - 이제 보드 열이 **`Must` | `Should` | `Could` | `Won't` | `No MoSCoW`**로 바뀝니다!
3. **(중요!)** 탭 오른쪽에 뜬 초록색 **Save changes** 버튼을 반드시 클릭하세요.

### 탭 2: `Must Kanban` (필수 과제만 집중 실행용)
1. 탭 줄 오른쪽의 **`+ New view`** 클릭 → 이름을 `Must Kanban`으로 변경
2. **Layout: Board** 선택, **Column by: `Status`** 유지 (`Parking Lot / Todo / In Progress / Done`)
3. 상단 검색/필터 바에 아래 조건 입력 후 Enter:
   ```text
   moscow:Must
   ```
   *(이제 이 탭에서는 `Must` 항목만 보이고 `Could`나 `Won't`는 화면에서 사라집니다!)*
4. 탭 오른쪽의 **Save changes** 버튼 클릭!

---

## Step 4. GitHub 내장 자동화(Workflows) 2개 켜기

이 설정을 켜두면 이슈를 만들거나 커밋으로 닫을 때 보드가 자동으로 움직입니다.

1. 프로젝트 보드 우측 상단 **`...`** → **Workflows** 클릭
2. 좌측 목록에서 **`Auto-add to project`** 클릭 → 우측 상단 **Edit** 클릭:
   - **Repository**: `ghwo6/B05-01` 선택
   - **Filter**: `is:issue is:open` 입력
   - **Save and turn on workflow** 클릭!
   - *(효과: 앞으로 `B05-01`에 새 이슈를 만들기만 하면 5초 안에 자동으로 프로젝트 보드에 카드가 추가됩니다.)*
3. 좌측 목록에서 **`Item closed`** 클릭:
   - **When**: `Issue` / `Pull request` is `closed`
   - **Set**: `Status` to `Done`
   - 토글이 **ON(초록색)** 상태인지 확인합니다.

---

## Step 5. 실제로 연동·자동화 테스트해보기

### 테스트 A: `Parking Lot`에 가벼운 메모 남기기 (Draft Item)
1. `Status` 기준 보드의 **`Parking Lot`** 열 맨 아래 **`+ Add item`** 클릭
2. 이슈를 정식으로 만들 필요 없이 한 줄 입력 후 Enter (예: `shlex 이스케이프 예외 동작 나중에 확인`)
3. 나중에 진짜 구현하기로 결정하면 카드 우측 `...` → **Convert to issue** → `ghwo6/B05-01` 선택하면 정식 이슈 번호(`#1`, `#2`...)가 붙습니다.

### 테스트 B: 커밋 메시지로 이슈 & 보드 자동 완료 (`Closes #번호`)
1. `B05-01` 저장소 **Issues** 탭 → **New issue** 클릭
   - 제목: `이중 연결 리스트 기본 구조 구현`
   - 우측 **Labels**: `Must` 선택
   - **Create** 클릭 → 생성된 이슈 번호 확인 (예: `#1`)
2. **Projects** 탭으로 이동해 `#1` 카드가 자동 등록되었는지 확인하고, 카드의 **`MoSCoW`** 필드를 **`Must`**로 지정합니다.
3. 이제 로컬 맥 터미널에서 평소처럼 작업 후, 커밋 메시지에 **`Closes #1`**을 넣어 푸시합니다:
   ```bash
   git add .
   git commit -m "이중 연결 리스트 기본 구조 구현 (Closes #1)"
   git push origin main
   ```
4. 브라우저에서 `B05-01` **Projects** 보드를 새로고침하면:
   - `#1` 이슈가 **자동으로 Closed** 되고,
   - 보드 카드도 **`Done` 열로 자동 이동**한 것을 확인할 수 있습니다!

---

## Step 6. (선택) 터미널에서 바로 이슈 등록하기 — GitHub CLI (`gh`)

현재 Mac에는 `gh`가 설치되어 있지 않으므로, 웹 브라우저를 열지 않고 터미널에서 이슈를 만들고 싶을 때 아래 순서대로 설치해 쓰면 매우 편합니다.

### ① 설치 및 로그인 (최초 1회)
```bash
# Homebrew로 GitHub 공식 CLI 설치
brew install gh

# GitHub 계정 로그인 (안내에 따라 GitHub.com -> SSH -> 브라우저 로그인 선택)
gh auth login
```

### ② 작업 중 자주 쓰는 명령어 모음
```bash
# 1. Must 할 일 이슈 바로 생성
gh issue create --title "해시맵 체이닝 구현" --label "Must" --body "로드 팩터 0.75 초과 시 2배 확장 포함"

# 2. 공부 중 떠오른 Parking Lot 메모 3초 만에 던져두기
gh issue create --title "time.monotonic vs monotonic_ns 차이 확인" --label "Parking Lot" --body ""

# 3. 현재 남은 Must 목록만 터미널에서 확인
gh issue list --label "Must"

# 4. 이슈 번호로 완료 처리 (보드에서도 자동 Done 이동)
gh issue close 1
```

---

## 자주 막히는 실수 체크리스트

- **뷰(View) 필터나 그룹을 바꿨는데 새로고침하면 원래대로 돌아가요!**
  - 탭 이름 옆에 점(`•`)이 떠 있을 때 **Save changes** 버튼을 누르지 않으면 임시 변경으로만 남습니다. 반드시 **Save changes**를 눌러주세요.
- **커밋에 `Closes #1`을 적었는데 이슈가 안 닫혀요!**
  - `Closes #1`(또는 `Fixes #1`, `Resolves #1`) 자동 종료는 **저장소의 기본 브랜치(`main`)에 푸시(또는 PR 머지)**될 때만 동작합니다. 또한 `#`과 숫자 사이에 공백이 없어야 합니다 (`Closes #1` O / `Closes # 1` X).
- **이슈에 `Must` 라벨을 붙였는데 `MoSCoW` 필드가 비어 있어요!**
  - GitHub의 `Label`과 Projects의 `Custom Field(MoSCoW)`는 별개 속성입니다.
  - 만약 매번 둘 다 지정하기 귀찮다면, **커스텀 필드 없이 `Label`만 쓰고** View 필터에서 `label:Must`로 필터링하는 더 단순한 방식으로 운영하셔도 충분합니다!
