# MiniRedis TTL: 힙 search 대신 lazy deletion 사용하기

- **질문 일시**: 2026-12-28 14:17
- **질문 내용**:
  1. 프로그램을 짤 때 TTL과 관련하여 search를 어떻게 구현하는 게 맞을까?
  2. 애초에 lazy deletion으로 하여 pop만 하라는 것인가? 제일 작은 값 기준으로?

---

## 답변

맞다. 힙에서는 **`expire_at`이 가장 작은 루트만 pop**한다. 힙에 `search`와 `delete`는 필요 없다. 단, 조건이 두 가지 있다.

1. **루트가 이미 만료됐을 때만** pop한다. (`expire_at <= now`)
2. pop한 기록이 **지금도 유효한지 해시맵과 비교**한 뒤에 실제 키를 지운다.

## 1. 힙에서 search를 하지 않는 이유

- 힙은 `expire_at` 순서만 보장한다. 키로 찾으려면 전체를 훑어야 해서 O(n)이다.
- 현재 `my_min_heap.py`의 `search()`는 `node.data < data`로 탐색을 멈춘다. 힙은 키 순으로 정렬되어 있지 않으므로, 있는 키도 못 찾을 수 있다.
  - 예: 루트가 `"b"`, 자식이 `"a"`일 때 `"a"`를 찾으면 `None`이 나온다.
- 키 검색은 해시맵이 평균 O(1)로 할 수 있다.

## 2. 역할 나누기

| 구조 | 저장 내용 | 역할 |
|---|---|---|
| 해시맵 | `key → Entry(value, expire_at, lru_node)` | 키 검색, **현재 유효한 만료 시각** |
| 최소 힙 | `(expire_at, key)` | 가장 빨리 만료되는 기록 찾기 |

## 3. lazy deletion이란

`DEL`, `SET` 덮어쓰기, `EXPIRE` 재설정 때 힙의 옛 기록을 바로 지우지 않는다. 그 기록이 만료 시각이 되어 루트에서 pop될 때 버린다.

### 예시: EXPIRE를 두 번 한 경우

| 시각 | 동작 | 해시맵의 `a.expire_at` | 힙 |
|---|---|---|---|
| 0초 | `EXPIRE a 10` | 10 | `(10, a)` |
| 1초 | `EXPIRE a 100` | 101 | `(10, a)`, `(101, a)` |
| 10초 | `(10, a)` pop | 101 | `(101, a)` |
| 101초 | `(101, a)` pop | 101 → 키 삭제 | 비어 있음 |

10초에는 `10 != 101`이므로 옛 기록만 버리고 `a`는 유지한다. 비교 없이 지우면 아직 살아 있어야 할 `a`가 삭제된다.

## 4. 구현 예시

```python
def _purge_expired(self):
    """만료된 키를 힙의 루트부터 정리한다."""
    now = monotonic()
    while self.ttl.peek() is not None and self.ttl.peek()[0] <= now:
        expire_at, key = self.ttl.pop()
        entry = self.hashmap.get(key)

        # 키가 없거나 만료 시각이 다르면 옛 기록이므로 버린다
        if entry is not None and entry.expire_at == expire_at:
            self._remove(key)   # 해시맵 + LRU + used_memory 정리
```

모든 명령을 시작할 때 한 번 호출한다. 그러면 `DBSIZE`, `KEYS`, `INFO`에서도 만료된 키가 빠진다.

### 호출 이후 명령별 동작

| 명령 | 동작 |
|---|---|
| `GET` | 없으면 `(nil)`, 있으면 LRU 갱신 후 값 반환 |
| `SET` | 값을 저장하고 `expire_at = None` (TTL 초기화) |
| `EXPIRE` | 없으면 0. 있으면 `entry.expire_at` 갱신 + 힙에 push 후 1. 0초 이하는 즉시 삭제 후 1 |
| `TTL` | 없으면 -2, `expire_at`이 `None`이면 -1, 아니면 `int(expire_at - now)` |
| `DEL` | 없으면 0, 있으면 `_remove(key)` 후 1 |

## 5. 현재 코드에서 먼저 고칠 부분

1. **만료 시각은 `EXPIRE`에서 한 번만 계산한다.** 지금은 `TreeNode` 안에서 `monotonic()`을 더한다. 해시맵용으로 따로 계산하면 두 값이 달라져 `==` 비교가 실패한다. 계산한 값 하나를 양쪽에 넣는다.

   ```python
   expire_at = monotonic() + seconds
   entry.expire_at = expire_at
   self.ttl.push(key, expire_at)   # TreeNode는 받은 값을 그대로 저장
   ```

2. **`HashMap.set()`의 인자를 맞춘다.** `insert_front((key, value))`와 `node.set((key, value))`는 튜플 하나를 넘기지만, 메서드는 인자 두 개를 받으므로 `TypeError`가 난다.
3. **`HashMap.get()`은 출력하지 않고 `None`을 반환한다.** 안에서 `(nil)`을 출력하면 만료 정리나 `TTL` 중에도 찍힌다.

## 6. 단점

같은 키에 `EXPIRE`를 반복하면 옛 기록이 각자의 만료 시각까지 힙에 남아 메모리를 쓴다. 이번 과제 규모에서는 괜찮다. PDF도 lazy deletion을 구현 선택으로 허용한다.
