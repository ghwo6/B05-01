# B05-01 실행 체크리스트: 정보를 엄청 빠르게 찾아주는 작은 저장소 만들기 (Mini Redis)

> **미션 요약**: 내장 Key-Value 컬렉션(`dict`, `set`, `collections`) 없이 **이중 연결 리스트, 해시맵(체이닝), 최소 힙**을 밑바닥부터 직접 구현하고, 이를 조합해 **O(1) LRU 캐시 제거**와 **힙 기반 TTL 만료 관리**가 동작하는 CLI 기반 **Mini Redis**를 완성한다.

---

## 1. [사전 준비물]

- [ ] **Python 3.8 이상** 설치 및 버전 확인 (`python3 --version`)
- [ ] **표준 라이브러리 확인**
  - 시간 측정용 `time` 모듈 (`time.time()` 또는 `time.monotonic()`)
  - CLI 입출력/종료용 `sys` 모듈 (필요 시)
  - 단위 테스트용 `unittest` 모듈 (권장: 자료구조별 독립 검증용)
- [ ] **터미널(CLI) 실행 환경**: `mini-redis> ` 프롬프트에서 대화형 REPL 입출력을 테스트할 수 있는 셸 환경
- [ ] **Git 저장소 및 `.gitignore` 점검**: `pdf/`, `__pycache__/`, `.pytest_cache/`, `.DS_Store` 등이 불필요하게 커밋되지 않도록 설정 확인

---

## 2. [제약 사항 / 절대 금지 사항]

### 절대 금지 사항
- **`dict`, `set`, `collections` 모듈(`deque`, ` OrderedDict`, `defaultdict`, `Counter` 등) 절대 사용 금지**
  - 보너스 과제(레벨 순회 BFS 큐, Pub/Sub 채널 매핑 등)를 구현할 때도 무심코 `dict`나 `collections.deque`를 쓰지 않도록 주의한다.
  - `heapq` 등 핵심 자료구조(최소 힙)를 대체하는 내장 모듈 사용 금지 (`_heapify_up`, `_heapify_down` 직접 구현 필수).
- **내장 컬렉션으로 해시맵/캐시를 우회 대체하는 행위 금지**
  - 예: 내부에 `self._data = {}`를 숨겨두고 `put`/`get`만 감싸는 래퍼 구현 금지.
  - 단, `[None] * capacity`와 같이 **"고정 길이 배열 / 인덱스 접근"** 수준의 기초 저장소 용도로 리스트를 제한적으로 사용하는 것은 허용된다(보너스 1번 동적 배열로 대체 가능).
- **해시 함수를 파이썬 내장 `hash()` 호출 한 줄로 대체하지 말 것**
  - 요구사항에 **"해시 함수는 직접 설계해야 한다"**가 명시되어 있으므로 문자 코드(`ord`) 기반 해시 알고리즘(예: 다항 롤링 해시, djb2, FNV-1a 등)을 직접 작성한다.

### 구조 및 범위 제약
- **모듈 분리 필수**: 각 자료구조(**이중 연결 리스트 / 해시맵 / 최소 힙**)는 반드시 **독립된 모듈(파일)**로 분리해야 한다. (한 파일에 몰아넣기 금지)
- **문서화 필수**: 핵심 클래스와 메서드에는 역할·시간 복잡도·매개변수를 설명하는 **주석 또는 docstring**을 작성한다.
- **구현 제외 범위 (오버엔지니어링 주의)**:
  - 네트워크 소켓 통신 미구현 (오직 단일 프로세스 CLI REPL만 구현)
  - 데이터 영속성(RDB/AOF 등 파일 저장) 미구현
  - Redis 복잡 자료형(List, Set, Sorted Set) 미구현
  - 멀티스레딩 / 락(Lock) 동시성 처리 미구현

---

## 3. [제출물 파일 경로 규격]

> PDF 명세에는 **자료구조별 독립 파일 분리 원칙**과 보너스 2번의 **`STACK_QUEUE_DEQUE.md` 파일명**이 명시되어 있습니다. 나머지 파이썬 모듈명은 자유롭게 정할 수 있으나, 평가자가 한눈에 파악할 수 있도록 아래 표준 구조를 권장합니다.

```text
B05-01/
├── src/ (또는 루트 디렉토리에 배치)
│   ├── doubly_linked_list.py   # [필수 분리] 노드(prev, next, data) 및 O(1) 이중 연결 리스트
│   ├── hashmap.py              # [필수 분리] 직접 설계한 해시 함수 + 체이닝 + 0.75 리사이징 해시맵
│   ├── min_heap.py             # [필수 분리] (expire_at, key) 지원 최소 힙 (_heapify_up/down)
│   ├── storage.py (또는 engine.py) # [필수 기능] String 명령어 6종 + LRU + used_memory + TTL 통합 엔진
│   ├── cli.py (또는 main.py)    # [필수 기능] mini-redis> REPL 파서, 표준 에러 출력, 진입점
│   │
│   ├── dynamic_array.py        # [보너스 1] 직접 구현한 동적 배열 (capacity 2배 확장)
│   ├── binary_tree.py          # [보너스 3] 이진 트리 및 전위/중위/후위/레벨 순회
│   ├── bst.py                  # [보너스 4] 이진 탐색 트리 (삽입/탐색/삭제/중위 정렬 순회)
│   └── pubsub.py               # [보너스 5] PUBLISH / SUBSCRIBE 채널 메시징 모듈
│
├── STACK_QUEUE_DEQUE.md        # [보너스 2 - 파일명 명시 규격] 스택/큐/덱 개념 조사 및 활용 문서
└── tests/                      # [권장] 자료구조 및 시나리오 자동 검증 테스트
    └── test_mini_redis.py
```

---

## 4. [스크린샷 촬영 목록 (필수 / 권장 구분)]

> PDF 명세상 별도로 강제된 이미지 제출 파일명은 없으나, **평가 시 동작 증명 및 코드 리뷰/회고 검증**을 위해 아래 기준으로 캡처해 두는 것을 구분해 정리했습니다.

### 필수 검증 캡처 (PDF 8절 '결과 예시' 시나리오 100% 재현)
- [ ] **[캡처 1] 기본 SET/GET 및 LRU 자동 제거 흐름**
  - `CONFIG SET maxmemory 30` -> `SET user:1 "Alice"`, `SET user:2 "Bob"`, `SET user:3 "Charlie"` 실행 후 `GET user:1`이 `(nil)`이 되고 `INFO memory`(`used_memory:22`, `maxmemory:30`, `evicted_keys:1`)와 `KEYS`(`"user:2"`, `"user:3"`)가 출력되는 화면
- [ ] **[캡처 2] TTL 설정 및 시간 경과 후 자동 만료**
  - `EXPIRE user:2 3` -> `(integer) 1` -> 직후 `TTL user:2` 양수 확인 -> 3초 경과 후 `GET user:2`가 `(nil)`, `TTL user:2`가 `(integer) -2`로 출력되는 화면
- [ ] **[캡처 3] 표준 에러 처리 4종 출력**
  - 알 수 없는 명령어(`HELLO`), 인자 개수 오류(`GET`), 정수 파싱 오류(`CONFIG SET maxmemory abc`), 단일 엔트리 `maxmemory` 초과 시 `OOM` 에러 출력 화면

### 권장 촬영 목록 (엣지 케이스 & 보너스 증명)
- [ ] **[권장 1] 금지 자료형 미사용 정적 검증 화면**: 소스 코드 전체에서 `dict`, `set`, `collections`, `heapq` 검색 결과가 없음을 보여주는 터미널 출력
- [ ] **[권장 2] 엣지 케이스 복합 검증 화면**: `GET` 성공으로 LRU 순서가 뒤바뀐 뒤 다른 키가 제거되는 장면, `SET` 덮어쓰기 시 기존 TTL이 `-1`로 초기화되는 장면, `DEL` 이후 메모리/키 개수가 즉시 감소하는 장면
- [ ] **[권장 3] 단위 테스트 전체 통과 화면**: 자료구조(해시맵 리사이징, 힙 정렬, 연결 리스트 `O(1)` 이동) 및 보너스 과제(트리 순회, BST 삭제, Pub/Sub) 테스트 통과 로그

---

## 5. 단계별 실행 체크리스트 (필수 과제)

---

### Step 0. 프로젝트 골격 설계 및 금지 내장형 점검 기준 수립

> `cf)` **왜 이 작업을 먼저 해야 할까?**  
> 파이썬에서는 `{}`나 `set()`, `collections.deque`를 무의식적으로 쓰기 매우 쉽습니다. 처음부터 모듈 경계와 코드 규칙(고정 크기 배열 생성 헬퍼 등)을 정해두지 않으면, 나중에 엔진이나 보너스 기능을 다 짜고 나서 내부의 `{}`를 걷어내느라 전체 구조를 다시 짜야 하는 일이 발생합니다.

- [ ] 디렉토리 및 모듈 파일 생성 (`doubly_linked_list.py`, `hashmap.py`, `min_heap.py`, `engine.py`, `main.py` 등)
- [ ] 고정 길이 배열 생성 방식 통일 (예: `[None] * capacity`만 제한적으로 허용하거나, 보너스 1번의 `DynamicArray`를 먼저 만들어 기반 배열로 사용)
- [ ] 각 파일 상단 및 클래스에 docstring 템플릿 작성

- **완료 검증 방법**
  - 명령어:
    ```bash
    python3 -m py_compile doubly_linked_list.py hashmap.py min_heap.py
    ```
  - 기대 결과: 문법 에러 없이 종료 코드 `0` 반환
- **자주 막히는 실수**
  - 타입 힌트를 작성하면서 `from collections.abc import ...`를 임포트해 `collections` 키워드 금지 검사를 위반하는 실수 (파이썬 3.8 호환을 위해 `typing` 모듈을 쓰거나 docstring에 타입을 명시하는 편이 안전함).

---

### Step 1. 이중 연결 리스트 (Doubly Linked List) 직접 구현

> `cf)` **왜 단일 연결 리스트가 아니라 '이중 연결 리스트'가 필요할까?**  
> LRU 캐시에서는 이미 중간에 들어 있는 노드를 찾아 "가장 최근 위치(맨 앞)"로 옮기거나 삭제해야 합니다. 단일 연결 리스트는 특정 노드의 참조를 알고 있어도 **이전 노드(`prev`)를 찾으려면 처음부터 `O(N)` 탐색**을 해야 하지만, 이중 연결 리스트는 `node.prev`와 `node.next`만 이어 붙이면 **노드 참조만으로 `O(1)` 삭제 및 맨 앞 이동**이 가능해집니다. 더미(Sentinel) `head`/`tail` 노드를 두면 빈 리스트 처리가 어떻게 단순해지는지도 함께 고민해 보세요.

- [ ] `Node` 클래스 구현: `prev`, `next`, `data` 필드 포함
- [ ] `DoublyLinkedList` 클래스 및 필수 메서드 구현 (모든 연산 **`O(1)`** 보장)
  - [ ] `insert_front(data)` (생성된 `Node`를 반환하도록 설계하면 해시맵과 연동해 `O(1)` 접근하기 좋음)
  - [ ] `insert_back(data)`
  - [ ] `remove_front()`
  - [ ] `remove_back()`
  - [ ] `remove_node(node)`
  - [ ] `move_to_front(node)`
  - [ ] 현재 노드 개수 조회(`size` 또는 `__len__`) 및 순회 기능

- **완료 검증 방법**
  - 명령어:
    ```bash
    python3 -c "from doubly_linked_list import DoublyLinkedList; dll = DoublyLinkedList(); n1 = dll.insert_front('A'); n2 = dll.insert_front('B'); n3 = dll.insert_back('C'); dll.move_to_front(n3); dll.remove_node(n2); print(dll.remove_front(), dll.remove_back())"
    ```
  - 기대 결과: `C A` 출력 (중간 노드 `B` 삭제 및 `C`의 맨 앞 이동이 포인터 끊김 없이 동작, 빈 리스트가 될 때까지 삭제 후 재삽입해도 정상 동작)
- **자주 막히는 실수**
  - 노드가 **1개뿐일 때** `remove_front` / `remove_back` / `move_to_front` 호출 시 `head`나 `tail` 포인터 중 하나가 갱신되지 않고 남아 유령 노드를 가리키는 버그 (더미 `head`/`tail` 센티넬 노드를 사용하면 분기 실수를 크게 줄일 수 있음).
  - 이미 맨 앞에 있는 노드에 `move_to_front(node)`를 호출했을 때 자기 자신의 `prev`/`next`가 꼬여 무한 루프가 생기는 실수.
  - `remove_node(node)`에서 값을 찾기 위해 리스트를 처음부터 순회(`while cur:`)해버려 `O(1)` 요구사항을 `O(N)`으로 깨뜨리는 실수.

---

### Step 2. 해시맵 (체이닝 방식 HashMap) 직접 구현

> `cf)` **해시 함수와 로드 팩터(`0.75`) 확장은 왜 필요할까?**  
> 배열은 인덱스를 알면 `O(1)`로 접근할 수 있지만 문자열 키(`"user:1"`)는 배열 인덱스가 아닙니다. **해시 함수**는 임의의 키를 정수 인덱스로 바꿔주는 다리 역할을 합니다. 하지만 서로 다른 키가 같은 버킷 인덱스로 매핑되는 **해시 충돌(Collision)**은 필연적으로 발생합니다(비둘기집 원리). 체이닝으로 이를 연결 리스트에 매달아 해결하더라도, 키가 계속 늘어나 한 버킷에 노드가 길게 매달리면 탐색 속도가 `O(N)`으로 느려집니다. 왜 로드 팩터가 `0.75`를 넘을 때 버킷을 2배로 늘리고 **모든 키를 다시 해싱(Rehashing)**해야 평균 `O(1)`이 유지되는지 생각해 보세요.

- [ ] 직접 설계한 해시 함수 `_hash(key)` 구현 (예: 문자열 각 문자의 `ord(ch)`를 이용한 다항 롤링 해시 `h = h * 31 + ord(ch)` 또는 djb2/FNV-1a 후 `% capacity`)
- [ ] 각 버킷을 체이닝 구조로 구성 (**권장**: Step 1에서 구현한 `DoublyLinkedList` 재사용)
- [ ] 필수 메서드 구현
  - [ ] `put(key, value)`: 새 키면 삽입 후 `size += 1`, **이미 존재하는 키면 노드를 추가하지 않고 값만 덮어쓰기(Overwrite)**
  - [ ] `get(key)`: 키가 존재하면 값 반환, 없으면 미존재 신호(예: `None` 또는 센티넬 객체) 반환
  - [ ] `remove(key)`: 키 삭제 및 `size -= 1`, 성공 여부 반환
  - [ ] `contains(key)`: 키 존재 여부(`True`/`False`) 반환
  - [ ] `keys()`: 저장된 모든 키 목록 반환
  - [ ] `size()`: 전체 저장된 키 개수 반환
- [ ] 리사이징(`_resize`) 구현: `size / capacity > 0.75` 초과 시 버킷 배열 크기를 **2배 확장**하고 기존 엔트리를 새 `capacity` 기준으로 재해싱하여 재배치

- **완료 검증 방법**
  - 명령어:
    ```bash
    python3 -c "from hashmap import HashMap; hm = HashMap(); [hm.put(f'k{i}', i) for i in range(100)]; hm.put('k5', 999); hm.remove('k10'); print(hm.size(), hm.get('k5'), hm.contains('k10'))"
    ```
  - 기대 결과: `99 999 False` 출력 (초기 버킷 크기 예: 8 또는 16에서 100개 삽입 동안 여러 번 2배 리사이징이 발생해도 데이터 유실 없이 덮어쓰기·삭제·조회가 정확히 일치)
- **자주 막히는 실수**
  - 기존 키에 `put(key, new_value)`를 호출했을 때 기존 노드를 갱신하지 않고 버킷 리스트 뒤에 중복 노드를 하나 더 매달아 `size`가 부풀어 오르고 예전 값이 조회되는 실수.
  - 버킷을 2배 확장할 때 기존 버킷을 그대로 인덱스 복사만 하고 **새 `capacity`로 해시 인덱스를 다시 계산(Rehashing)하지 않아** 이후 `get(key)`에서 키를 못 찾는 치명적 실수.
  - `get(key)`에서 키가 없을 때 `None`을 반환하도록 짜놓고, 실제 값으로 `None`이나 빈 문자열 `""`, 숫자 `0`을 저장했을 때 `if not hm.get(k):`로 분기하여 "키 없음"으로 오판하는 실수 (`contains(key)`와 명확히 구분하거나 내부 `_MISSING` 센티넬 객체 활용 권장).

---

### Step 3. 최소 힙 (Min-Heap) 직접 구현

> `cf)` **TTL 만료 관리에 왜 정렬 배열이나 연결 리스트가 아니라 '최소 힙'을 쓸까?**  
> 수만 개의 키에 각각 다른 만료 시각(`expire_at`)이 걸려 있을 때, 매 명령어마다 우리가 가장 먼저 궁금한 것은 **"지금 당장 만료된 키(즉, 만료 시각이 가장 빠른 키)가 있는가?"**입니다. 연결 리스트나 해시맵 전체를 매번 뒤지면 `O(N)`이 걸리고, 배열을 항상 정렬 상태로 유지하면 삽입할 때 `O(N)`이 걸립니다. 반면 최소 힙은 전체를 완전 정렬하지 않고 부모-자식 대소 관계만 유지함으로써 **"가장 빠른 만료 시각 확인(`peek`)"을 `O(1)`**, 삽입(`push`)과 제거(`pop`)를 **`O(log N)`**에 끝낼 수 있습니다.

- [ ] 배열 기반 완전 이진 트리 인덱스 계산 구현 (`parent = (i - 1) // 2`, `left = 2 * i + 1`, `right = 2 * i + 2`)
- [ ] 필수 내부 헬퍼 메서드 직접 구현
  - [ ] `_heapify_up(index)`: 삽입된 요소를 부모와 비교하며 위로 올림
  - [ ] `_heapify_down(index)`: 루트로 내려온 요소를 두 자식 중 **더 작은 자식**과 비교하며 아래로 내림
- [ ] 필수 공개 메서드 구현 (`(expire_at, key)` 튜플 요소 비교 지원)
  - [ ] `push(item)`
  - [ ] `pop()`: 최솟값 제거 및 반환 (비어 있을 때 예외 또는 `None` 처리 일관성 유지)
  - [ ] `peek()`: 최솟값 제거 없이 조회
  - [ ] `size()`: 현재 힙 요소 개수 반환

- **완료 검증 방법**
  - 명령어:
    ```bash
    python3 -c "from min_heap import MinHeap; h = MinHeap(); [h.push(x) for x in [(30, 'c'), (10, 'a'), (20, 'b'), (10, 'a0')]]; print([h.pop() for _ in range(h.size())])"
    ```
  - 기대 결과: `[(10, 'a'), (10, 'a0'), (20, 'b'), (30, 'c')]` 오름차순 출력
- **자주 막히는 실수**
  - `_heapify_down`에서 왼쪽 자식과 오른쪽 자식 중 **더 작은 쪽**과 교환해야 하는데, 무조건 왼쪽 자식부터 비교해 교환해버려 힙 불변성(부모 <= 자식)이 깨지는 실수.
  - 힙에 요소가 **1개 남았을 때** `pop()`을 호출하면서 마지막 원소를 꺼낸 뒤 루트(`index 0`)에 다시 덮어씌워 원소가 삭제되지 않고 영원히 남는 실수.

---

### Step 4. 데이터 저장 엔진 & String 기본 명령어 6종 + `O(1)` LRU 연동

> `cf)` **해시맵과 이중 연결 리스트를 어떻게 엮어야 `O(1)` LRU가 될까?**  
> 해시맵만 있으면 키 조회는 `O(1)`이지만 "누가 가장 오래 전에 쓰였는지" 순서를 알 수 없습니다. 반대로 이중 연결 리스트만 있으면 순서는 알지만 특정 키의 노드가 어디 있는지 찾느라 `O(N)`이 걸립니다. **해시맵에 값과 함께(또는 별도 해시맵에) 이중 연결 리스트의 `Node` 참조를 저장**해 두면 어떨까요? 키로 노드를 찾는 데 `O(1)`(해시맵), 그 노드를 리스트 맨 앞으로 옮기는 데 `O(1)`(이중 연결 리스트), 메모리가 부족할 때 리스트 맨 뒤(가장 오래된 노드)를 뽑아 삭제하는 데 `O(1)`이 되어 모든 과정이 `O(1)`로 완성됩니다!

- [ ] 저장소 상태 설계:
  - 데이터 해시맵 (`key -> Entry(value, lru_node, expire_at)` 또는 역할별 해시맵 분리)
  - LRU 추적용 이중 연결 리스트 (`front` = MRU 가장 최근 사용, `back` = LRU 가장 오래된 키)
- [ ] **공통 선행 규칙**: 모든 키 기반 명령어 실행 전 만료 여부 먼저 확인(Step 6의 만료 정리 훅 호출 가능하도록 구조화)
- [ ] String 기본 명령어 6종 및 Redis 스타일 포맷 구현
  - [ ] `SET key value`: 저장 성공 시 `"OK"`, LRU 최신 위치로 갱신. **기존 키 덮어쓰기 시 기존 TTL 반드시 초기화(삭제)**
  - [ ] `GET key`: 존재 시 `f'"{value}"'` 반환 및 **성공한 경우에만 LRU 갱신**. 없거나 만료 시 `"(nil)"` (만료로 삭제된 경우 LRU 갱신 안 함)
  - [ ] `DEL key`: 삭제 성공 시 `"(integer) 1"`, 없으면 `"(integer) 0"`. 데이터 해시맵 + LRU 리스트 + TTL 정보에서 모두 제거
  - [ ] `EXISTS key`: 존재하면 `"(integer) 1"`, 없으면 `"(integer) 0"`
  - [ ] `DBSIZE`: 현재 유효한 전체 키 개수를 `f"(integer) {n}"`으로 반환
  - [ ] `KEYS`: 전체 유효 키 목록을 `1. "key1"` 형태 배열로 반환 (비어 있으면 `"(empty array)"`)

- **완료 검증 방법**
  - 명령어: 엔진 단위 스크립트로 `SET a "1"` -> `SET b "2"` -> `GET a` -> `EXISTS b` -> `DBSIZE` -> `DEL a` -> `GET a` -> `KEYS` 순서 호출
  - 기대 결과: `OK`, `OK`, `"1"`, `(integer) 1`, `(integer) 2`, `(integer) 1`, `(nil)`, `1. "b"` 정확히 출력
- **자주 막히는 실수**
  - `GET`에서 없는 키나 만료된 키를 조회했을 때도 LRU를 건드리거나 에러를 내는 실수.
  - `DEL`로 키를 삭제할 때 해시맵에서만 지우고 **LRU 연결 리스트 노드를 지우지 않아**, 나중에 LRU 제거 시 이미 삭제된 유령 키가 튀어나오며 `evicted_keys`와 `used_memory`가 꼬이는 실수.
  - `SET`으로 이미 있는 키에 새 값을 덮어쓸 때 LRU 리스트에 **새 노드를 중복 삽입**해 같은 키 노드가 리스트에 2개 생기는 실수 (기존 노드를 `move_to_front` 해야 함).

---

### Step 5. 메모리 사용량(`used_memory`) 산정 및 `maxmemory` LRU 자동 제거

> `cf)` **왜 `used_memory` 계산과 단일 엔트리 OOM 검사를 분리해 생각해야 할까?**  
> 실제 인메모리 캐시 서버는 물리 RAM 한계를 넘기면 OS에 의해 프로세스가 강제 종료(OOM Kill)될 수 있기 때문에 스스로 `maxmemory` 상한을 지킵니다. 이때 새로 들어올 키+값 하나가 `maxmemory` 전체보다 크다면(예: `maxmemory=30`인데 50바이트짜리 데이터를 `SET`), 기존 캐시 데이터를 전부 날려버려도 어차피 저장할 수 없습니다. 그래서 **단일 엔트리 초과 여부를 먼저 검사해 OOM 에러로 거부**하고, 저장 가능한 크기일 때만 공간이 확보될 때까지 가장 오래된 키(LRU)부터 필요한 만큼만 비워내는 것입니다.

- [ ] 바이트 길이 계산 공식 적용:
  - `entry_bytes(key, value) = len(key.encode('utf-8')) + len(value.encode('utf-8'))`
  - 전체 합계 `used_memory = Σ entry_bytes(key, value)` (자료구조 오버헤드 제외)
- [ ] `CONFIG SET maxmemory <bytes>` 구현
  - `bytes`는 `0` 이상의 정수 (`0`은 무제한)
  - 성공 시 `"OK"`, 음수이거나 정수가 아니면 `"(error) ERR value is not an integer or out of range"`
- [ ] `INFO memory` 구현
  - 최소 포함 항목: `used_memory:<number>`, `maxmemory:<number>`, `evicted_keys:<number>`
- [ ] `SET` 시 메모리 제한 & LRU 제거 흐름 구현
  - [ ] `maxmemory > 0`이고 **단일 엔트리(`key + value` 바이트 합) 자체가 `maxmemory`를 초과**하면: 저장하지 않고(기존 데이터 보존) `"(error) OOM command not allowed when used_memory > 'maxmemory'"` 반환
  - [ ] 기존 키 덮어쓰기 시: 기존 값의 바이트를 빼고 새 값의 바이트를 더하도록 정확히 갱신 (덮어쓰기 도중 자기 자신이 LRU 제거 대상이 되지 않도록 순서 주의!)
  - [ ] `maxmemory > 0`이고 `SET` 반영 시 `used_memory > maxmemory`이면: `used_memory <= maxmemory`가 될 때까지 LRU 리스트 맨 뒤(가장 오래 사용되지 않은 키)부터 반복 제거하고, 제거할 때마다 `evicted_keys += 1` 및 해시맵/TTL/메모리 동기화

- **완료 검증 방법**
  - 명령어 (PDF 8절 수치 검증):
    1. `CONFIG SET maxmemory 30` -> `OK`
    2. `SET user:1 "Alice"` (`6 + 5 = 11` bytes, 누적 `11`) -> `OK`
    3. `SET user:2 "Bob"` (`6 + 3 = 9` bytes, 누적 `20`) -> `OK`
    4. `SET user:3 "Charlie"` (`6 + 7 = 13` bytes, 합계 `33 > 30` -> `user:1` `11` bytes 제거 -> `33 - 11 = 22`) -> `OK`
    5. `GET user:1` -> `(nil)`
    6. `INFO memory` -> `used_memory:22`, `maxmemory:30`, `evicted_keys:1`
  - 기대 결과: 위 수치가 **1바이트의 오차도 없이** `used_memory:22`, `evicted_keys:1`로 일치해야 함
- **자주 막히는 실수**
  - 한글 등 유니코드 문자열이 들어왔을 때 `len(key) + len(value)`(글자 수)로 계산해 `utf-8` 바이트 길이 공식을 어기는 실수 (`"가"`는 글자 수 `1`이지만 `len("가".encode("utf-8"))`은 `3`바이트!).
  - 값 파싱 시 `"Alice"`의 **양끝 큰따옴표(`"`)까지 값에 포함**시켜 `"Alice"`를 5바이트가 아닌 7바이트로 계산하는 실수 (그렇게 하면 PDF 예시에서 `22`가 아니라 `26`이 나오거나 `user:2`까지 연쇄 삭제됨!).
  - 기존 키를 더 큰 값으로 덮어쓸 때 기존 키의 메모리를 차감하지 않고 새 크기를 이중으로 더하거나, 새 키를 먼저 LRU 맨 앞에 넣은 뒤 단일 엔트리 초과가 나자 롤백하지 못하는 실수.

---

### Step 6. 최소 힙 기반 TTL 관리 (`EXPIRE`, `TTL`) 및 Lazy Deletion

> `cf)` **힙에서 중간 원소를 즉시 지우기 어려운데, `DEL`이나 `SET` 덮어쓰기 시 TTL을 어떻게 지울까?**  
> 최소 힙은 최솟값(`peek`/`pop`)을 꺼내는 데는 `O(log N)`이지만, 힙 중간 어딘가에 박혀 있는 특정 키를 찾아 지우려면 `O(N)`이 듭니다. 만약 해시맵의 엔트리에 **"현재 이 키에 유효한 진짜 만료 시각(`expire_at`, 없으면 `None`)"**을 함께 적어두면 어떻게 될까요? `SET`으로 TTL이 초기화되거나 `EXPIRE`로 만료 시각이 갱신되거나 `DEL`/LRU로 키가 삭제될 때 해시맵의 `expire_at`만 즉시 갱신/삭제해 두고, 힙에 남아 있는 예전 `(old_expire_at, key)` 튜플은 나중에 힙 꼭대기(`peek`)로 올라왔을 때 **"해시맵의 현재 `expire_at`과 다르면 버리고 `pop`만 한다(Lazy Deletion)"** 전략을 쓰면 모든 연산을 빠르게 유지하면서 정합성을 완벽히 맞출 수 있습니다!

- [ ] `EXPIRE key seconds` 구현
  - 먼저 해당 `key`의 만료 여부 확인 후, `key`가 존재하지 않으면 `"(integer) 0"`
  - `seconds` 정수 파싱 실패 시 `"(error) ERR value is not an integer or out of range"`
  - `seconds <= 0`이면 **즉시 만료** 처리: 해당 키를 모든 구조(데이터, LRU, TTL, `used_memory`)에서 삭제하고 `"(integer) 1"` 반환 (`evicted_keys`는 LRU 메모리 초과 제거 카운트이므로 증가시키지 않음!)
  - `seconds > 0`이면 `expire_at = now + seconds` 저장 및 최소 힙에 `(expire_at, key)` `push` 후 `"(integer) 1"` 반환
- [ ] `TTL key` 구현
  - 먼저 만료 확인 후, `key`가 없으면 `"(integer) -2"`
  - `key`가 존재하지만 만료 시간이 설정되지 않았으면 `"(integer) -1"`
  - 만료 시간이 남아 있으면 남은 초를 정수로 계산해 `f"(integer) {remaining}"` 반환 (예: `int(expire_at - now)` 또는 올림/내림 기준을 일관되게 적용하되 만료 전에는 양수 유지, `expire_at <= now`면 즉시 만료 삭제 후 `-2` 반환)
- [ ] 만료 자동 정리 로직 통합
  - 힙 기반 만료 스윕(`_purge_expired()`): `heap.peek()`의 `expire_at <= now`인 동안 `pop()`하여 유효한 만료 엔트리면 키를 삭제(데이터 + LRU + `used_memory` 차감), 이미 삭제/갱신된 구버전(stale) 엔트리면 무시
  - 개별 키 접근 시에도 해당 키의 `expire_at <= now`인지 확인해 즉시 삭제
- [ ] **PDF 명시 엣지 케이스 4종 전수 확인**
  - [ ] 만료된 키는 `GET` 시 먼저 삭제 후 `(nil)`을 반환하며, **LRU 갱신은 하지 않는다**
  - [ ] `SET`이 기존 키를 덮어쓸 때 **기존 TTL은 초기화(삭제)**한다 (`SET` 후 `TTL key` -> `(integer) -1`)
  - [ ] `EXPIRE`를 없는 키에 호출하면 `(integer) 0`이다
  - [ ] `DEL`은 데이터 / TTL / LRU 모든 구조에서 엔트리를 함께 제거한다

- **완료 검증 방법**
  - 명령어: `SET k "v"` -> `TTL k` (`-1`) -> `EXPIRE k 2` (`1`) -> `TTL k` (`1` 또는 `2`) -> 2.1초 대기 -> `GET k` (`(nil)`) -> `TTL k` (`-2`) -> `DBSIZE` (`0`) -> `INFO memory` (`used_memory:0`)
  - 기대 결과: 만료 후 `GET`/`TTL`뿐 아니라 `DBSIZE`, `KEYS`, `INFO memory`의 `used_memory`까지 모두 `0` / 빈 상태로 정합성이 맞아야 함
- **자주 막히는 실수**
  - `GET key`나 `TTL key`에서는 해당 키 만료를 검사하지만, **`DBSIZE`, `KEYS`, `INFO memory`, 혹은 `SET` 시 LRU 제거 직전**에 힙 기반 만료 정리(`_purge_expired()`)를 호출하지 않아 이미 만료된 죽은 키가 `DBSIZE` 개수와 `used_memory`를 차지하고 살아 있는 다른 키를 억울하게 LRU로 밀어내는 실수!
  - 만료로 삭제된 키까지 `evicted_keys`에 카운트하는 실수 (`evicted_keys`는 `maxmemory` 초과로 인한 LRU 제거 키 개수임).
  - 같은 키에 `EXPIRE k 100` 후 `SET k "new"`(TTL 해제)를 했는데, 100초 뒤에 힙에 남아 있던 예전 `(expire_at, "k")`가 터지면서 새로 덮어쓴 `"k"`를 지워버리는 Lazy Deletion 누락 버그.

---

### Step 7. 명령어 파서, 표준 에러 처리 및 CLI REPL 완성

> `cf)` **왜 파서와 에러 형식을 엄격하게 표준화해야 할까?**  
> Redis 같은 스토리지 서버는 사람뿐만 아니라 클라이언트 프로그램이나 자동 채점 스크립트가 텍스트 프로토콜을 파싱해 결과를 읽습니다. 출력 형식(`(nil)`, `(integer) 1`, `(error) ERR ...`)이나 따옴표 파싱 규칙이 조금만 어긋나도 내부 자료구조가 완벽하게 동작하더라도 인터페이스 계층에서 오답 처리될 수 있습니다.

- [ ] REPL 루프 구현: `mini-redis> ` 프롬프트 출력 -> 입력 읽기 -> 파싱/실행 -> 결과 출력 반복
- [ ] 종료 처리: `exit` 또는 `quit` 입력 시 정상 종료 (`EOFError`, `KeyboardInterrupt` 발생 시에도 트레이스백 대신 깔끔하게 종료)
- [ ] 빈 입력(엔터만 입력) 시 에러 없이 다음 `mini-redis> ` 프롬프트 출력
- [ ] 토큰/따옴표 파싱 구현
  - 공백 없는 값(`SET user:1 Alice`)과 큰따옴표로 감싼 값(`SET user:1 "Alice"`, 공백 포함 `"Hello World"` 등) 지원, 저장 시 바깥 큰따옴표 제거
  - 명령어 대소문자 처리 점검 (예: `get`, `GET`, `Config Set` 모두 허용하되, 에러 메시지 `<cmd>` 표기 일관성 유지)
- [ ] **표준 에러 출력 4종 형식 일치 확인**
  - [ ] 알 수 없는 명령어: `(error) ERR unknown command '<cmd>'`
  - [ ] 인자 개수 오류: `(error) ERR wrong number of arguments for '<cmd>' command`
  - [ ] 정수 파싱 실패: `(error) ERR value is not an integer or out of range`
  - [ ] 메모리 초과(OOM): `(error) OOM command not allowed when used_memory > 'maxmemory'`

- **완료 검증 방법**
  - 명령어 (파이프 입력으로 PDF 8절 에러 예시 일괄 검증):
    ```bash
    printf 'CONFIG SET maxmemory abc\nGET\nHELLO\nquit\n' | python3 main.py
    ```
  - 기대 결과:
    - `(error) ERR value is not an integer or out of range`
    - `(error) ERR wrong number of arguments for 'GET' command`
    - `(error) ERR unknown command 'HELLO'`
- **자주 막히는 실수**
  - `CONFIG SET maxmemory 30`처럼 **2단어 서브커맨드(`CONFIG SET`)**를 첫 단어(`CONFIG`)만 보고 파싱하다가 인자 개수 검증이나 에러 메시지 처리가 꼬이는 실수 (`CONFIG` 뒤에 `SET`이 아니거나 인자가 부족할 때 크래시(`IndexError`)가 나지 않도록 방어!).
  - 닫히지 않은 큰따옴표(`SET k "hello`) 입력 시 `ValueError`가 잡히지 않고 REPL 전체가 죽어버리는 실수 (REPL은 어떤 잘못된 입력에도 절대 비정상 종료되면 안 됨).

---

### Step 8. 필수 과제 통합 시나리오 & 제약 사항 최종 감사

> `cf)` **단위 테스트가 통과했는데도 왜 통합 감사를 따로 해야 할까?**  
> 개별 자료구조는 잘 돌아가더라도 `SET -> EXPIRE -> GET(LRU 이동) -> maxmemory 초과 SET -> DEL`이 한 세션에서 섞여 실행될 때 두 자료구조 사이의 상태 불일치(메모리 누수, 유령 노드)가 비로소 드러나기 때문입니다.

- [ ] PDF 8절 '실행 예시' 처음부터 끝까지 수동 REPL 및 자동 테스트로 재현
- [ ] 금지 키워드(`dict`, `set`, `collections`, `{}` 리터럴) 코드 전체 전수 검사
- [ ] 모든 자료구조 파일 분리 여부 및 핵심 클래스/함수 docstring·주석 누락 여부 확인

- **완료 검증 방법**
  - 명령어 (AST 기반 금지 구문 정밀 검사 스크립트):
    ```bash
    python3 -c "
    import ast, glob
    for path in glob.glob('**/*.py', recursive=True):
        tree = ast.parse(open(path, encoding='utf-8').read(), path)
        for node in ast.walk(tree):
            if isinstance(node, (ast.Dict, ast.Set, ast.DictComp, ast.SetComp)):
                print('FORBIDDEN LITERAL:', path, node.lineno, type(node).__name__)
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                names = [a.name for a in node.names] + ([node.module] if getattr(node, 'module', None) else [])
                for n in names:
                    if n and ('collections' in n or 'heapq' in n):
                        print('FORBIDDEN IMPORT:', path, node.lineno, n)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ('dict', 'set'):
                print('FORBIDDEN CALL:', path, node.lineno, node.func.id)
    print('AST audit finished.')
    "
    ```
  - 기대 결과: 아무런 `FORBIDDEN` 경고 없이 `AST audit finished.`만 출력
- **자주 막히는 실수**
  - 테스트 코드나 CLI 명령어 디스패치 테이블(`commands = {"SET": self.cmd_set, ...}`)에 습관적으로 파이썬 `dict` 리터럴 `{}`을 써서 제약 사항 위반 오해를 사는 실수 (`if/elif` 분기나 직접 구현한 `HashMap`으로 명령어 라우터를 구성하면 100% 깔끔하게 제약 사항을 준수할 수 있음!).

---

## 6. 단계별 실행 체크리스트 (보너스 과제 1 ~ 5)

---

### Bonus 1. 동적 배열 (Dynamic Array) 직접 구현 및 적용

> `cf)` **고정 크기 배열의 크기를 매번 `+1`씩 늘리지 않고 왜 '2배씩(`capacity * 2`)' 확장할까?**  
> 배열이 꽉 찰 때마다 크기를 1칸씩 늘리고 기존 원소를 복사하면, `N`개를 `append`할 때 `1 + 2 + ... + N = O(N^2)`번 복사가 일어납니다. 반면 용량을 **2배씩 확장**하면 복사는 `1, 2, 4, 8, ...` 시점에 드물게만 일어나 총 복사 횟수가 `2N` 이하로 묶이므로, 평균(분할 상환, Amortized) `append` 비용이 **`O(1)`**이 됩니다!

- [ ] `dynamic_array.py`에 `DynamicArray` 클래스 구현
  - 고정 크기 내부 버퍼(`[None] * capacity`), 현재 원소 수(`size`), 용량(`capacity`) 관리
  - 필수 메서드: `append(value)`, `get(index)`, `set(index, value)`, `remove(index)`, `size()`, `capacity()`
  - `size == capacity` 도달 시 내부 버퍼를 **`capacity * 2`**로 재할당하고 원소 복사
- [ ] (선택 심화) `MinHeap` 내부 배열 또는 `HashMap` 버킷 테이블을 `DynamicArray` 기반으로 교체 연동

- **완료 검증 방법**
  - 명령어:
    ```bash
    python3 -c "from dynamic_array import DynamicArray; arr = DynamicArray(2); [arr.append(i) for i in range(5)]; arr.set(1, 99); arr.remove(0); print(arr.size(), arr.capacity(), [arr.get(i) for i in range(arr.size())])"
    ```
  - 기대 결과: `4 8 [99, 2, 3, 4]` 출력 (`capacity`가 `2 -> 4 -> 8`로 2배 확장되고 인덱스 시프트 및 범위 체크 동작)
- **자주 막히는 실수**
  - `remove(index)` 후 마지막 슬롯(`size - 1`)에 남아 있는 참조를 `None`으로 비우지 않거나 `size -= 1`을 빠뜨리는 실수, 또는 음수/`>= size` 인덱스에 대한 `IndexError` 방어를 누락하는 실수.

---

### Bonus 2. 스택 / 큐 / 덱 이해와 활용 문서화 (`STACK_QUEUE_DEQUE.md`)

> `cf)` **같은 선형 자료구조인데 왜 스택, 큐, 덱을 구분해서 써야 할까?**  
> 데이터를 넣는 순서와 꺼내는 정책(LIFO vs FIFO vs 양방향) 하나만 달라져도 문제 해결 방식이 완전히 달라집니다. 실행 취소(Undo)나 재귀 호출 스택에는 LIFO(스택)가, 들어온 순서대로 메시지를 전달하는 Pub/Sub이나 BFS 레벨 순회에는 FIFO(큐)가, 슬라이딩 윈도우나 양끝 삽입·삭제가 필요한 작업 스케줄러에는 덱(Deque)이 왜 필수인지 우리가 구현한 이중 연결 리스트와 연결해 정리해 보세요.

- [ ] 루트 디렉토리에 **`STACK_QUEUE_DEQUE.md`** 작성 (파일명 대소문자 정확히 일치!)
  - 스택(Stack), 큐(Queue), 덱(Deque) 각각의 개념 및 입출력 원리(LIFO / FIFO / 양방향)
  - 배열 기반 구현 vs 연결 리스트 기반 구현의 주요 연산별 시간 복잡도 비교표 (예: 배열 큐에서 `pop(0)`이 왜 `O(N)`이고 원형 버퍼나 이중 연결 리스트를 쓰면 왜 `O(1)`인지)
  - Mini Redis 및 실무 활용 사례 (커맨드 히스토리, 트리 레벨 순회 BFS 큐, 보너스 5번 Pub/Sub 메시지 큐, LRU에서의 양끝 접근 등)

- **완료 검증 방법**
  - 명령어: `ls -la STACK_QUEUE_DEQUE.md` 및 마크다운 내용 검토
  - 기대 결과: `STACK_QUEUE_DEQUE.md` 파일이 존재하고 개념·시간 복잡도·활용 사례가 본인 언어로 체계적으로 기술됨
- **자주 막히는 실수**
  - 파일명을 `stack_queue_deque.md`나 다른 폴더 안에 잘못 만들어 제출 규격 파일명(`STACK_QUEUE_DEQUE.md`)과 어긋나는 실수.

---

### Bonus 3. 이진 트리 (Binary Tree)와 4가지 순회 알고리즘 구현

> `cf)` **전위·중위·후위 순회와 레벨 순회는 각각 트리를 어떤 관점으로 바라보는 걸까?**  
> 전위/중위/후위 순회는 한 가지를 끝까지 파고드는 **깊이 우선 탐색(DFS, 스택/재귀 기반)**이고, 레벨 순회는 루트부터 층별로 넓게 퍼져나가는 **너비 우선 탐색(BFS, 큐 기반)**입니다. 특히 완전 이진 트리를 레벨 순회 순서대로 번호를 매기면 우리가 Step 3에서 만든 **최소 힙의 배열 인덱스(`0, 1, 2, ...`)**와 정확히 일치한다는 점을 직접 눈으로 확인해 보세요!

- [ ] `binary_tree.py`에 `TreeNode(value, left, right)` 및 `BinaryTree` 구현
- [ ] 4가지 순회 구현
  - [ ] 전위 순회 (Pre-order: `Root -> Left -> Right`)
  - [ ] 중위 순회 (In-order: `Left -> Root -> Right`)
  - [ ] 후위 순회 (Post-order: `Left -> Right -> Root`)
  - [ ] 레벨 순회 (Level-order: 층별 좌->우 탐색 — **직접 구현한 `DoublyLinkedList`를 큐로 활용!**)

- **완료 검증 방법**
  - 명령어: 루트 `1`, 왼쪽 `2`(자식 `4, 5`), 오른쪽 `3`인 트리를 구성해 4종 순회 결과 출력
  - 기대 결과:
    - 전위: `[1, 2, 4, 5, 3]`
    - 중위: `[4, 2, 5, 1, 3]`
    - 후위: `[4, 5, 2, 3, 1]`
    - 레벨: `[1, 2, 3, 4, 5]`
- **자주 막히는 실수**
  - 레벨 순회(BFS)를 구현할 때 습관적으로 `from collections import deque`를 임포트하여 **제약 사항(`collections` 사용 금지)을 위반**하는 실수! (반드시 Step 1의 `DoublyLinkedList`의 `insert_back` + `remove_front`로 `O(1)` 큐를 만들어 사용할 것).

---

### Bonus 4. 이진 탐색 트리 (BST) 구현

> `cf)` **해시맵이 평균 `O(1)`인데도 왜 이진 탐색 트리(BST) 같은 트리 구조가 또 필요할까?**  
> 해시맵은 키를 해시 함수로 뒤섞어 버킷에 흩뿌리기 때문에 `"user:100"부터 "user:200"까지 순서대로 조회`하거나 `가장 작은/큰 키 찾기`를 하려면 전체 키를 다 꺼내 별도로 정렬(`O(N log N)`)해야 합니다. 반면 BST는 `왼쪽 서브트리 < 현재 노드 < 오른쪽 서브트리` 규칙을 유지하므로, **중위 순회(In-order)만 돌면 별도 정렬 없이 곧바로 오름차순 정렬된 결과**를 얻을 수 있어 범위 조회와 정렬 인덱스의 기반이 됩니다.

- [ ] `bst.py`에 `BinarySearchTree` 구현
  - [ ] `insert(key)`: 대소 비교를 통한 노드 삽입 (중복 키 처리 정책 명시)
  - [ ] `search(key)`: 존재 여부(`True`/`False` 또는 노드) 탐색
  - [ ] `delete(key)`: 3가지 삭제 케이스 모두 구현
    1. 리프 노드(자식 0개) 삭제
    2. 자식이 1개인 노드 삭제 (자식을 부모와 직접 연결)
    3. 자식이 2개인 노드 삭제 (**오른쪽 서브트리의 최솟값(In-order Successor)** 또는 왼쪽 서브트리의 최댓값으로 대체 후 해당 노드 삭제)
  - [ ] `inorder()`: 중위 순회를 통해 오름차순 정렬된 결과 반환

- **완료 검증 방법**
  - 명령어:
    ```bash
    python3 -c "from bst import BinarySearchTree; t = BinarySearchTree(); [t.insert(x) for x in [50, 30, 70, 20, 40, 60, 80]]; t.delete(20); t.delete(30); t.delete(50); print(t.inorder(), t.search(60), t.search(50))"
    ```
  - 기대 결과: `[40, 60, 70, 80] True False` 출력 (리프 노드 `20`, 단일 자식 상태가 된 `30`, 두 자식을 가진 루트 `50` 삭제 후에도 정렬 불변성 유지)
- **자주 막히는 실수**
  - 자식이 2개인 **루트 노드**를 삭제할 때 부모 포인터가 없는 예외 케이스를 놓치거나, 후계자(In-order Successor)의 값만 복사해 놓고 원래 후계자 노드를 오른쪽 서브트리에서 삭제하지 않아 중복 노드가 남는 실수.

---

### Bonus 5. Pub/Sub 기능 구현 (`PUBLISH`, `SUBSCRIBE`)

> `cf)` **네트워크 없는 단일 CLI 환경에서 `PUBLISH`와 `SUBSCRIBE`는 어떻게 동작하도록 설계해야 할까?**  
> 실제 Redis는 여러 네트워크 클라이언트 소켓이 동시에 붙어 한쪽이 `SUBSCRIBE news`로 대기하는 동안 다른 클라이언트가 `PUBLISH news "breaking"`을 쏩니다. 하지만 이번 과제는 **네트워크와 멀티스레딩이 없는 단일 CLI REPL**입니다! 따라서 단일 CLI 세션 안에서 채널 구독과 메시지 발행·수신 흐름을 명확히 검증할 수 있도록 채널별 구독자/메시지 버퍼(직접 만든 `HashMap` + `DoublyLinkedList` 큐 활용) 모델을 설계하고 CLI 명령어로 깔끔히 시연할 수 있게 만드는 것이 핵심입니다.

- [ ] `pubsub.py` 구현 및 CLI(`SUBSCRIBE`, `PUBLISH`, 필요 시 메시지 확인/구독 해제 보조 명령 또는 즉시 전달 출력) 연동
  - **절대 주의**: 채널 매핑은 직접 구현한 `HashMap`을, 구독자 목록이나 채널/구독자별 메시지 큐(버퍼)는 직접 구현한 `DoublyLinkedList`를 재활용한다 (`dict`, `set`, `collections.deque` 사용 금지!).
  - `SUBSCRIBE channel [channel ...]`: 채널 구독 등록 및 Redis 스타일 응답(구독 채널 및 현재 구독 수 등) 출력
  - `PUBLISH channel message`: 해당 채널 구독자들에게 메시지 전달(큐 적재 및/또는 수신 메시지 출력) 후 **메시지를 전달받은 구독자 수 `(integer) N`** 반환 (구독자가 없으면 `(integer) 0`)

- **완료 검증 방법**
  - 명령어:
    ```bash
    printf 'PUBLISH news "hello"\nSUBSCRIBE news\nPUBLISH news "breaking"\nquit\n' | python3 main.py
    ```
  - 기대 결과:
    - 구독 전 `PUBLISH news "hello"` -> `(integer) 0`
    - `SUBSCRIBE news` -> 구독 등록 성공 출력
    - 구독 후 `PUBLISH news "breaking"` -> 메시지 전달(또는 구독자 큐 적재 확인) 및 `(integer) 1` 반환
- **자주 막히는 실수**
  - 실제 Redis의 블로킹 구독 모드를 그대로 흉내 내어 `SUBSCRIBE news`를 치자마자 CLI 입력이 영원히 잠겨버려 단일 프로세스에서 `PUBLISH`를 테스트조차 할 수 없게 만드는 실수! (단일 CLI REPL 제약을 고려해 비블로킹 구독 등록 + `PUBLISH` 시 전달 출력 및 구독자별 메시지 큐 조회 방식 등으로 설계하고 docstring/출력으로 동작 방식을 명확히 안내할 것).
  - 같은 채널을 중복 `SUBSCRIBE` 했을 때 구독자가 2명으로 중복 등록되어 `PUBLISH` 반환값이 부풀려지는 실수.

---

## 7. 과제 목표 내 말로 설명하기 (최종 셀프 체크)

> 코드를 다 짰더라도 아래 질문에 **코드를 보지 않고 자신의 말로 막힘없이 대답**할 수 있어야 과제의 진짜 목표를 달성한 것입니다. 하나씩 소리 내어 설명해 보고 체크해 보세요!

### 필수 학습 목표 점검 (PDF 3절 명시 항목)
- [ ] **1. 해시 함수와 체이닝 충돌 해결**
  - 내가 직접 설계한 해시 함수는 문자열 키를 어떤 연산 과정을 거쳐 버킷 인덱스로 변환하는가?
  - 서로 다른 두 키가 같은 버킷 인덱스로 해싱되었을 때 `put`, `get`, `remove`는 내부 연결 리스트에서 어떻게 동작하는가?
  - 로드 팩터가 `0.75`를 초과했을 때 버킷을 2배로 늘리면서 **왜 기존 키들의 해시 인덱스를 전부 다시 계산(Rehashing)**해야 하는가?
- [ ] **2. 이중 연결 리스트 + 해시맵 조합을 통한 `O(1)` LRU 추적**
  - 해시맵만 쓰거나 이중 연결 리스트만 썼을 때 각각 어느 연산이 `O(N)`으로 느려지는가?
  - 두 자료구조를 어떻게 연결했기에 `GET`/`SET` 시 최근 사용 위치 갱신(`move_to_front`)과 메모리 초과 시 가장 오래된 항목 제거(`remove_back`)가 모두 `O(1)`에 끝나는가?
- [ ] **3. 최소 힙이 TTL 만료 시간 관리에 적합한 이유**
  - 수천 개의 키 중 만료 시간이 걸린 키들을 해시맵 전수 조사나 정렬 배열 대신 **최소 힙**에 `(expire_at, key)`로 넣었을 때 얻는 시간 복잡도 이점은 무엇인가?
  - `SET` 덮어쓰기나 `DEL`로 기존 TTL이 무효화되었을 때, 힙 중간에 남아 있는 구버전 엔트리를 어떻게 `O(N)` 탐색 없이 안전하게 처리(Lazy Deletion 등)했는가?
- [ ] **4. 메모리 제한 환경에서의 LRU 제거 전체 흐름 (`used_memory` 갱신 포함)**
  - `SET key value` 명령어가 들어왔을 때, ① 만료 정리 -> ② 단일 엔트리 `maxmemory` 초과(OOM) 검사 -> ③ 기존 키 덮어쓰기 여부 판단 및 `used_memory` 증감 계산 -> ④ `used_memory > maxmemory`일 때 LRU 노드 반복 축출(`evicted_keys` 증가 및 해시맵·TTL 동시 정리)까지의 전체 데이터 흐름을 순서대로 그려서 설명할 수 있는가?

### 보너스 확장 목표 점검
- [ ] **5. 배열 확장과 트리/큐의 연결 고리**
  - 동적 배열과 해시맵이 용량을 `+1`이 아닌 **`2배`**로 늘리는 이유(분할 상환 `O(1)`)를 설명할 수 있는가?
  - 최소 힙(배열 기반 완전 이진 트리)과 일반 이진 트리 / BST의 목적 차이(최솟값 `O(1)` 조회 vs 정렬된 범위 탐색)를 구분해 설명할 수 있는가?
  - 내가 만든 이중 연결 리스트가 LRU 캐시, 해시맵 체이닝, 트리 레벨 순회 큐, Pub/Sub 메시지 버퍼에서 각각 어떻게 재사용되었는지 설명할 수 있는가?
