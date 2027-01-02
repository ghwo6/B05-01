# Mini Redis (B05-01)

파이썬 내장 컬렉션(`dict`, `set`, `collections`, `heapq`)을 일절 사용하지 않고, **이중 연결 리스트(Doubly Linked List)**, **체이닝 해시맵(Chaining HashMap)**, **최소 힙(Min-Heap)**을 밑바닥부터 직접 구현하여 완성한 CLI 기반 인메모리 Key-Value 저장소입니다.

---

## 1. 주요 특징 및 제약 준수

- **내장 Key-Value / 힙 컬렉션 미사용**: `dict` (`{}`), `set`, `collections`, `heapq` 사용 **0건**
- **자료구조 독립 모듈 분리**:
  - `my_dll.py`: 양방향 포인터(`prev`, `next`) 기반 `O(1)` 이중 연결 리스트
  - `my_hash_map.py`: UTF-8 다항 롤링 해시(승수 31) + 이중 연결 리스트 체이닝 + 적재율 `0.75` 초과 시 2배 확장 및 재해싱(Rehashing)
  - `my_min_heap.py`: 만료 시각(`expire_at`) 기준 완전 이진 트리 최소 힙 (`_heapify_up`, `_heapify_down`)
- **`O(1)` LRU 메모리 관리**: `HashMap`(`lru_map`)과 `DoubleLinkedList`(`lru`)를 결합해 조회·순서 갱신·퇴거를 모두 평균 `O(1)`에 처리하며, UTF-8 바이트 길이 합(`used_memory`) 기준으로 `maxmemory` 상한을 유지합니다.
- **최소 힙 기반 TTL 만료 & Lazy Deletion**: 매 명령 실행 전 만료 시각이 가장 빠른 루트 노드를 `O(1)`로 확인해 선제 정리하고, 덮어쓰기/삭제 시 기존 TTL 노드를 무효화(Lazy Deletion)합니다.
- **대화형 CLI REPL**: `shlex` 기반 큰따옴표 파싱, 닫히지 않은 따옴표 복구, `Ctrl+C` / `Ctrl+D` 안전 종료 및 Redis 표준 출력·에러 포맷을 지원합니다.

---

## 2. 실행 방법

외부 라이브러리 설치 없이 Python 표준 라이브러리만으로 동작합니다. (**Python 3.10 이상**, Python 3.12 권장)

프로젝트 루트 디렉토리(`B05-01/`)에서 아래 명령어로 실행합니다:

```bash
python3.12 -m mini_redis
```
*(환경에 따라 `python3 -m mini_redis`로 실행 가능)*

종료하려면 프롬프트에서 `exit` 또는 `quit`를 입력하거나 `Ctrl+C` / `Ctrl+D`를 누릅니다.

---

## 3. 프로젝트 구조 및 아키텍처

```text
B05-01/
├── README.md
└── mini_redis/
    ├── __init__.py       # 패키지 초기화 모듈
    ├── __main__.py       # 패키지 실행 진입점 (python -m mini_redis)
    ├── cli.py            # REPL 루프, shlex 입력 파싱, 명령어 라우팅
    ├── service.py        # 인자 검증, MiniRedis 호출, Redis 표준 응답 포맷 출력
    ├── erorr_print.py    # Redis 표준 에러 메시지 4종 출력 모듈
    ├── storage.py        # MiniRedis 핵심 엔진 (데이터 + O(1) LRU + 메모리 제한 + TTL 조율)
    ├── my_dll.py         # 직접 구현한 이중 연결 리스트 (Node, DoubleLinkedList)
    ├── my_hash_map.py    # 직접 구현한 체이닝 해시맵 (HashMap)
    └── my_min_heap.py    # 직접 구현한 포인터 기반 최소 힙 (TreeNode, BinaryTree)
```

### 계층별 의존성 다이어그램

```mermaid
flowchart TD
    Main["__main__.py (진입점)"] --> CLI["cli.py (REPL / shlex 파싱)"]
    CLI --> Service["service.py (인자 검증 / 출력 포맷)"]
    Service --> Err["erorr_print.py (표준 에러 4종)"]
    Service --> Storage["storage.py (MiniRedis 통합 엔진)"]
    Storage --> HM["my_hash_map.py (체이닝 해시맵 / lru_map)"]
    Storage --> DLL["my_dll.py (LRU 이중 연결 리스트)"]
    Storage --> Heap["my_min_heap.py (TTL 최소 힙)"]
    HM --> DLL
```

---

## 4. 핵심 자료구조 및 시간 복잡도

| 모듈 / 클래스 | 핵심 설계 | 주요 연산 시간 복잡도 |
| :--- | :--- | :--- |
| **`DoubleLinkedList`** (`my_dll.py`) | `head`, `tail` 및 각 노드의 `prev`, `next` 포인터 유지. 노드 참조를 직접 받아 탐색 없이 연결 변경 | `insert_front`, `insert_back`, `remove_front`, `remove_back`, `remove_node`, `move_to_front`: **`O(1)`** |
| **`HashMap`** (`my_hash_map.py`) | UTF-8 바이트 다항 롤링 해시 `S = (S * 31 + byte) % capacity`, 버킷별 `DoubleLinkedList` 체이닝, `_size / capacity > 0.75` 시 2배 리사이징 | `put`, `get`, `remove`, `contains`: **평균 `O(1)`** / `size_up`(재해싱): **`O(N)`** (분할 상환 `O(1)`) |
| **`BinaryTree`** (`my_min_heap.py`) | `expire_at` 기준 완전 이진 트리 최소 힙. 비트/경로 역추적(`find_route`)으로 삽입·마지막 노드 위치 탐색 후 포인터 스왑 정렬 | `peek`: **`O(1)`** / `push`, `pop`: **`O(log M)`** / `find`: **`O(M)`** (`M` = 힙 노드 수) |
| **`MiniRedis`** (`storage.py`) | 데이터 `hashmap` + 순서 `lru`(`DLL`) + 위치 매핑 `lru_map`(`HashMap`) + 만료 `ttl`(`Min-Heap`) 통합 조율 | `SET`, `GET`, `DEL`, `EXISTS`, LRU 퇴거: **평균 `O(1)`** (명령 전 만료 키 정리 제외) |

### 메모리 산정 공식 (`used_memory`)
자료구조 메타데이터 오버헤드를 제외하고, 현재 유효한 모든 키와 값의 **UTF-8 인코딩 바이트 합**으로 계산합니다.
- 단일 엔트리 크기: `len(key.encode("utf-8")) + len(value.encode("utf-8"))`
- 단일 엔트리 크기가 `maxmemory`(`> 0`)를 초과하면 기존 데이터를 보존한 채 `OOM` 에러를 반환합니다.
- 누적 `used_memory > maxmemory`가 되면 `used_memory <= maxmemory`가 될 때까지 `lru.remove_back()`으로 가장 오래 사용되지 않은 키를 반복 퇴거시키고 `evicted_keys`를 1씩 증가시킵니다.

---

## 5. 지원 명령어 및 에러 규격

### 지원 명령어 (대소문자 무관)

| 카테고리 | 명령어 | 설명 | 반환 형식 예시 |
| :--- | :--- | :--- | :--- |
| **String** | `SET key value` | 키-값 저장 (기존 키 덮어쓰기 시 TTL 초기화, LRU 최신화) | `OK` |
| **String** | `GET key` | 키의 값 조회 (성공 시에만 LRU 최신화) | `"Alice"` 또는 `(nil)` |
| **String** | `DEL key` | 데이터·LRU·TTL에서 키 삭제 및 메모리 회수 | `(integer) 1` 또는 `(integer) 0` |
| **String** | `EXISTS key` | 키 존재 여부 확인 (LRU 미갱신) | `(integer) 1` 또는 `(integer) 0` |
| **String** | `DBSIZE` | 현재 유효한 전체 키 개수 반환 | `(integer) 2` |
| **String** | `KEYS` | 현재 유효한 전체 키 목록 출력 | `1) "k1"` ... 또는 `(empty array)` |
| **Memory** | `CONFIG SET maxmemory <bytes>` | 최대 메모리 바이트 상한 설정 (`0` = 무제한) | `OK` |
| **Memory** | `INFO memory` | 현재 메모리 사용량, 상한, 퇴거된 키 수 조회 | `used_memory` / `maxmemory` / `evicted_keys` |
| **TTL** | `EXPIRE key seconds` | 초 단위 만료 시간 설정 (`<= 0` 입력 시 즉시 삭제) | `(integer) 1` 또는 `(integer) 0` |
| **TTL** | `TTL key` | 남은 만료 시간(초) 조회 (없음 `-2`, 미설정 `-1`) | `(integer) 10`, `(integer) -1`, `(integer) -2` |
| **CLI** | `exit` / `quit` | 프로그램 종료 | - |

### 표준 에러 출력 4종

1. **알 수 없는 명령어**: `(error) ERR unknown command '<cmd>'`
2. **인자 개수 오류**: `(error) ERR wrong number of arguments for '<cmd>' command`
3. **정수 파싱 / 범위 오류**: `(error) ERR value is not an integer or out of range`
4. **단일 항목 메모리 상한 초과**: `(error) OOM command not allowed when used_memory > 'maxmemory'`

---

## 6. 실행 예시

```text
$ python3.12 -m mini_redis
mini-redis> CONFIG SET maxmemory 30
OK
mini-redis> SET user:1 "Alice"
OK
mini-redis> SET user:2 "Bob"
OK
mini-redis> SET user:3 "Charlie"
OK
mini-redis> GET user:1
(nil)
mini-redis> INFO memory
used_memory:22
maxmemory:30
evicted_keys:1
mini-redis> KEYS
1) "user:2"
2) "user:3"
mini-redis> EXPIRE user:2 3
(integer) 1
mini-redis> TTL user:2
(integer) 3
# (3초 경과 후)
mini-redis> GET user:2
(nil)
mini-redis> TTL user:2
(integer) -2
mini-redis> INFO memory
used_memory:13
maxmemory:30
evicted_keys:1
mini-redis> HELLO
(error) ERR unknown command 'HELLO'
mini-redis> quit
```
