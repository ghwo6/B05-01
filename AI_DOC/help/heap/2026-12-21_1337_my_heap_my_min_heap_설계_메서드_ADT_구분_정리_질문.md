# `MyHeap` · `MyMinHeap` 설계 가이드: 추상 자료형(ADT) · 자료구조 · 구현체 · 자료형 구분 및 필요 메서드 정리

- **질문 일시**: 2026-12-21 13:37
- **질문 내용**: `my_min_heap`도 필요한 메서드 같은 거 뭐 있는지 알아보고 싶은데 뭐 있니? 전에 했던 추상자료형, 자료구조, 구현체 / 자료형 식으로 다시 부탁해. `my_heap`도 어떤 거 있으면 좋을지 알려주고 md로 만들자.

---

## 답변

직접 `MyHeap`과 `MyMinHeap`을 설계·구현할 때 **어떤 계층에 무엇이 속하는지**와 **각 클래스에 어떤 메서드를 넣으면 깔끔한지**를 정리한 설계 청사진입니다. *(직접 구현해 보실 수 있도록 완성 코드 대신 역할·메서드 명세·설계 포인트 중심으로 구성했습니다.)*

---

## 1. 4계층으로 나누어 보는 `MyHeap` & `MyMinHeap`

```text
[추상 자료형 (ADT)]       Priority Queue (우선순위 큐)
                            │  "무엇을(What): push, pop(최우선 추출), peek, size, is_empty"
                            ▼
[자료구조 (Data Structure)] Binary Heap (이진 힙: 완전 이진 트리 + 힙 불변성)
                            ├── Min-Heap (최소 힙: 부모 ≤ 자식)
                            └── Max-Heap (최대 힙: 부모 ≥ 자식)
                            ▼
[구현체 (Implementation)]  MyHeap (공통 힙 뼈대 클래스)
                            └── MyMinHeap (비교 기준을 '작은 값 우선'으로 고정한 클래스)
                            ▼
[자료형 (Data Type)]       컨테이너 재료: list (배열 기반, 권장) 또는 TreeNode(left, right, parent)
                           원소 재료: int, float, str, (expire_at: float, key: str) tuple
```

| 계층 | 핵심 질문 | `my_heap` / `my_min_heap`에서의 정확한 위치 |
| :--- | :--- | :--- |
| **추상 자료형 (ADT)** | **무엇을(What)** 할 수 있나? | **우선순위 큐 (Priority Queue)** — 넣기(`push`), 가장 우선순위 높은 것 꺼내기(`pop`), 엿보기(`peek`), 크기(`size`) |
| **자료구조 (Data Structure)** | **어떻게(How)** 저장·유지하나? | **이진 힙(Binary Heap)** / **최소 힙(Min-Heap)** — 완전 이진 트리 모양 + 부모·자식 대소 규칙(힙 불변성) |
| **구현체 (Implementation)** | 어떤 **코드·클래스**로 짰나? | 내가 직접 작성하는 **`MyHeap`** (공통 부모/범용 힙), **`MyMinHeap`** (최소 힙 구현체) |
| **자료형 (Data Type)** | 내부를 이루는 **재료 타입**은? | 저장소: `list` *(또는 보너스 1 `DynamicArray`)* / 원소: `<` 비교 가능한 `int`, `tuple[float, str]` 등 |

> **참고 (현재 [my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py) 초안 관련)**  
> 현재 초안에 `TreeNode(data, left, right)`와 `BinaryTree`로 시작하셨는데, **힙은 보통 배열(`list`)로 구현하는 것이 표준**입니다(`O(1)` 인덱스 이동 + 메모리 절약 + 과제 PDF의 `_heapify_up`/`_heapify_down`과 직결). 만약 포인터(`TreeNode`)로 도전하신다면 위로 올라갈 때 필요한 **`parent` 포인터**와 마지막 위치 탐색 로직이 추가로 필요합니다.

---

## 2. `MyHeap` (공통 기반 힙)에 있으면 좋은 메서드 명세

`MyHeap`은 **최소 힙과 최대 힙이 공통으로 쓰는 모든 뼈대**를 담당하는 기반 클래스입니다.

### ① 필수 공개 메서드 (ADT 계약 + `B05-01` 과제 요구)

| 메서드 | 역할 | 시간 복잡도 | 비고 |
| :--- | :--- | :---: | :--- |
| `push(item)` | 원소를 맨 끝에 추가하고 `_heapify_up`으로 위치 복구 | `O(log N)` | 과제 필수 |
| `pop()` | 루트(최우선 원소)를 꺼내고 끝 원소를 루트로 올린 뒤 `_heapify_down` | `O(log N)` | 과제 필수 |
| `peek()` | 루트 원소를 꺼내지 않고 조회만 함 | `O(1)` | 과제 필수 |
| `size()` | 현재 저장된 원소 개수 반환 | `O(1)` | 과제 필수 |
| `is_empty()` | 힙이 비어 있는지 `bool` 반환 | `O(1)` | 가독성·방어 코드에 유용 |

### ② 파이썬다운 매직 메서드 (권장 — 이전 `my_double_linked_list`와 통일)

| 메서드 | 역할 | 사용 예시 |
| :--- | :--- | :--- |
| `__len__(self)` | `len(heap)` 호출 지원 (`size()`와 동일) | `len(heap)` |
| `__bool__(self)` | 비어 있지 않으면 `True` 반환 | `while heap:` *(TTL 만료 정리 루프에 매우 깔끔!)* |
| `__repr__(self)` / `__str__(self)` | 디버깅 시 내부 배열 상태를 보기 좋게 출력 | `print(heap)` |

### ③ 내부 헬퍼 메서드 (알고리즘 핵심)

| 구분 | 메서드 | 역할 | 시간 복잡도 |
| :--- | :--- | :--- | :---: |
| **인덱스 계산** | `_parent(i)` | `(i - 1) // 2` | `O(1)` |
| **인덱스 계산** | `_left(i)`, `_right(i)` | `2 * i + 1`, `2 * i + 2` | `O(1)` |
| **경계·교환** | `_has_left(i)`, `_has_right(i)`, `_swap(i, j)` | 자식 존재 여부 확인 및 두 인덱스 값 교환 | `O(1)` |
| **불변성 복구** | `_heapify_up(i)` | 삽입 후 부모와 비교하며 위로 올림 | `O(log N)` |
| **불변성 복구** | `_heapify_down(i)` | 삭제 후 우선순위 높은 자식과 비교하며 아래로 내림 | `O(log N)` |
| **비교 정책 훅** | **`_is_higher_priority(a, b) -> bool`** | **★ `a`가 `b`보다 위로 가야 하면 `True`** | `O(1)` |

> **설계 포인트 (`_is_higher_priority`)**: `MyHeap`에서는 이 비교 메서드만 추상화(예: `raise NotImplementedError` 또는 생성자 비교 함수 주입)해 두면, `_heapify_up`과 `_heapify_down`을 한 번만 짜고도 최소 힙·최대 힙을 중복 없이 모두 만들 수 있습니다.

### ④ 확장/편의 메서드 (선택 — 여유 있을 때 추가)

| 메서드 | 역할 | 시간 복잡도 |
| :--- | :--- | :---: |
| `clear()` | 힙 내부 원소 전체 비우기 | `O(1)` |
| `heapify(items)` | 기존 리스트를 한 번에 힙으로 변환 (상향식 Floyd 알고리즘) | `O(N)` |
| `replace(item)` | 루트를 꺼내면서 동시에 새 원소를 루트에 넣고 `_heapify_down(0)` 1회로 처리 | `O(log N)` |

---

## 3. `MyMinHeap` (최소 힙 구체 구현체)에 필요한 메서드 & 역할

### 설계 선택지 2가지

#### 방식 A. `MyHeap`을 상속하는 구조 (`class MyMinHeap(MyHeap):`)
- `push`, `pop`, `peek`, `size`, `is_empty`, `_heapify_up`, `_heapify_down`은 **`MyHeap`에서 전부 그대로 상속**합니다.
- `MyMinHeap`이 직접 구현할 것은 사실상 **단 하나**:
  - **`_is_higher_priority(self, a, b) -> bool`**: *"작은 값이 더 높은 우선순위(`a < b`)"* 규칙 정의!
- *(보너스: 나중에 최대 힙이 필요하면 `class MyMaxHeap(MyHeap):`에 `a > b` 딱 한 줄만 쓰면 완성됩니다.)*

#### 방식 B. 과제 제출용 단독 클래스 (`class MyMinHeap:`)
- 상속 없이 파일 1개에 깔끔하게 구성하고 싶다면 아래 조합이 가장 실용적입니다:
  - **필수 공개**: `push(item)`, `pop()`, `peek()`, `size()`, `is_empty()`
  - **매직 메서드**: `__len__()`, `__bool__()`, `__repr__()`
  - **내부 헬퍼**: `_parent(i)`, `_left(i)`, `_right(i)`, `_swap(i, j)`, `_heapify_up(i)`, `_heapify_down(i)`

### Mini Redis TTL 연동 시 `MyMinHeap`의 특화 포인트
1. **원소 자료형**: `(expire_at, key)` 튜플을 그대로 `push`합니다. 파이썬 튜플 비교는 첫 번째 요소(`expire_at`)를 먼저 비교하고, 같을 때만 두 번째 요소(`key`)를 비교하므로 별도 코드 없이도 최소 힙과 완벽하게 호환됩니다.
2. **왜 `remove(key)`(임의 키 삭제) 메서드는 안 넣는가?**:
   - 힙 중간에 있는 특정 `key`를 찾으려면 `O(N)` 전체 탐색이 필요해 힙의 장점이 깨집니다.
   - 대신 `MyMinHeap`은 `push` / `pop` / `peek`에만 집중하고, `DEL`이나 `SET` 덮어쓰기로 무효화된 구버전 만료 엔트리는 상위 스토리지 엔진에서 **`peek`/`pop` 시점에 버리는 Lazy Deletion**으로 처리하는 것이 정석입니다.

---

## 4. 구현 전 스스로 결정·점검할 체크리스트 5가지

- [ ] **1. 빈 힙 정책 통일**: 비어 있을 때 `pop()` / `peek()`가 `None`을 반환할지, `IndexError`를 던질지 먼저 정하기 *(Mini Redis에서는 `None` 반환 또는 `if not heap.is_empty():` 패턴이 편리함)*
- [ ] **2. 원소가 딱 1개일 때 `pop()`**: 마지막 원소를 꺼낸 뒤 빈 배열의 `0`번 인덱스에 다시 덮어씌우는 실수 주의!
- [ ] **3. `_heapify_down` 자식 선택**: 왼쪽·오른쪽 자식이 둘 다 있을 때 **반드시 둘 중 더 작은 자식**과 부모를 비교해야 함
- [ ] **4. 배열(`list`) vs 포인터(`TreeNode`) 결정**: 과제 제출용은 배열 기반이 훨씬 간결하고 버그가 적음
- [ ] **5. 과제 제약 준수**: `heapq`, `dict`, `set`, `collections`를 절대 임포트하거나 사용하지 않기
