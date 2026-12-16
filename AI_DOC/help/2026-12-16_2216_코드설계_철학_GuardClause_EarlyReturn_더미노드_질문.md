# 좋은 코드를 만드는 설계 철학: Guard Clause · Early Return · 불변 조건 · 더미 노드

- **질문 일시**: 2026-12-16 22:16
- **질문 내용**: `head is None -> head.data == data -> while 탐색` 순서로 로직을 짜는 이유와 그 배경에 있는 설계 방법론·철학을 md 파일로 정리해줘.

---

## 답변

코드를 짤 때 **"동작만 하면 되지"**를 넘어 **"버그가 원천적으로 들어올 틈이 없는 구조"**를 만드는 대표적인 소프트웨어 설계 철학 3가지를 정리했습니다.

---

## 1. Guard Clause (보호 구문) & Early Return (조기 반환)

### 왜 `if / else`를 깊게 중첩하면 안 될까? (Arrow Anti-Pattern)
예외 조건을 `if / else`로 계속 감싸면 코드가 오른쪽으로 화살표(`>`)처럼 꺾여 들어갑니다.

```python
# ❌ 나쁜 예: Arrow Anti-Pattern (읽기 어렵고 상태 추적이 힘듦)
def remove_bad(self, data):
    if self.head is not None:
        if self.head.data == data:
            self.head = self.head.next
        else:
            prev = self.head
            cur = self.head.next
            while cur is not None:
                if cur.data == data:
                    prev.next = cur.next
                    break
                prev = cur
                cur = cur.next
```

### 해결: 예외를 입구에서 먼저 돌려보내기 (Guard Clause)
마치 건물 입구의 경비원(Guard)처럼, **비정상·특수 케이스를 함수 맨 위에서 먼저 처리하고 `return`**해 버립니다.

```python
# ✅ 좋은 예: Guard Clause + Early Return (들여쓰기가 평평하고 핵심 로직이 선명함)
def remove_good(self, data):
    # [경비원 1] 빈 리스트 차단
    if self.head is None:
        return

    # [경비원 2] 유일한 특수 케이스(앞 노드가 없는 head) 먼저 처리
    if self.head.data == data:
        self.head = self.head.next
        return

    # [핵심 로직] 여기까지 내려왔다면 "head는 None이 아니고, head는 지울 대상도 아니다!"
    prev = self.head
    cur = self.head.next
    while cur is not None and cur.data != data:
        prev = cur
        cur = cur.next

    if cur is not None:
        prev.next = cur.next
```

---

## 2. 불변 조건(Invariant)을 좁혀 나가는 사고방식

위 코드가 단순히 "보기 예뻐서" 좋은 게 아닙니다. 더 깊은 설계 원리는 **불변 조건(Invariant: 특정 지점에서 항상 참임이 보장되는 성질)**입니다.

| 통과한 단계 | 그 아래 코드에서 **100% 보장되는 사실(불변 조건)** | 사라지는 버그 |
| :--- | :--- | :--- |
| 1단계 (`head is None` 통과) | `self.head`는 절대 `None`이 아니다 (노드가 1개 이상 존재) | `self.head.data` 접근 시 `AttributeError` 원천 차단 |
| 2단계 (`head.data == data` 통과) | 앞으로 검사할 모든 노드(`cur`)는 **반드시 앞 노드(`prev`)를 가진다** | `prev`가 `None`이거나 미초기화되는 `UnboundLocalError` 원천 차단 |
| 3단계 (`while` 종료 후) | `cur is None`(못 찾음)이거나 `cur.data == data`(찾음) 둘 중 하나뿐 | 불필요한 조건 중복 검사 제거 |

> **핵심 교훈**: 좋은 코드는 아래로 내려갈수록 **"내가 신경 써야 할 예외 경우의 수가 줄어드는 코드"**입니다.

---

## 3. 한 단계 더 깊은 설계 철학: "예외를 `if`문으로 막지 말고, 자료구조로 아예 없애라"

리눅스 창시자 **리누스 토르발스(Linus Torvalds)**는 TED 강연에서 **"좋은 취향의 코드(Good Taste)"** 예시로 바로 **연결 리스트 삭제**를 들었습니다.

- 일반 단일 연결 리스트에서는 `head`만 앞 노드가 없어서 어쩔 수 없이 `if self.head.data == data:`라는 **특수 분기**를 넣어야 합니다.
- 하지만 맨 앞에 빈 **더미(Dummy / Sentinel) `head` 노드**를 하나 세워두면 어떻게 될까요?

```text
[Dummy Head] ──▶ [강아지] ──▶ [고양이] ──▶ None
                   ↑
           이제 첫 번째 데이터도
           앞 노드(Dummy)가 존재한다!
```

- 이제 `"강아지"`(첫 번째 데이터)를 지우든 `"고양이"`(중간/끝 데이터)를 지우든 **전부 똑같이 `prev.next = cur.next` 한 줄로 처리**됩니다!
- **`head` 특수 케이스 `if`문 자체가 코드에서 영구히 사라집니다!**

### `B05-01` (Mini Redis) 과제와의 연결
이번 과제의 **이중 연결 리스트(Doubly Linked List)**를 구현할 때 양 끝에 **`Dummy Head`와 `Dummy Tail`** 2개를 세워두면:
- 리스트가 비어 있을 때의 특수 분기 X
- 노드가 1개뿐일 때의 특수 분기 X
- `insert_front`, `insert_back`, `remove_front`, `remove_back`, `remove_node`, `move_to_front` 6개 메서드가 모두 **단 3~4줄의 동일한 포인터 연결**로 깔끔하게 끝납니다!

---

## 4. 요약: 코드를 짤 때 스스로 던져볼 질문 3가지
1. *"함수 맨 위에서 미리 걸러내고 `return`할 수 있는 예외 조건(Guard Clause)이 있는가?"*
2. *"지금 이 줄에서 내가 100% 확신할 수 있는 불변 조건(Invariant)은 무엇인가?"*
3. *"이 지저분한 `if` 특수 분기를 자료구조 설계(예: 더미 노드)로 아예 없앨 수는 없는가?"*
