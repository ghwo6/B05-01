# 파이썬 `__iter__`(`yield`) · `__str__`(`join`) · `isinstance` 구현 중 배운 핵심 정리

- **질문 일시**: 2026-12-21 13:10
- **질문 내용**: 이중 연결 리스트에서 `__iter__`와 `__str__`을 구현하며 `yield`, `StopIteration`, `join()` 타입 오류, `isinstance` 등을 고민한 내용을 정리해줘.

---

## 답변

## 1. `__str__`과 `__iter__`(`yield`)를 분리하면 좋은 이유
- `DoubleLinkedList` 클래스 안에 `def __iter__(self):`를 구현해 `yield cur.data`로 값을 내보내면, **"어떻게 순회할지(`__iter__`)"**와 **"어떻게 문자열로 꾸밀지(`__str__`)"**의 책임이 분리된다.
- `__iter__`를 한 번 만들어 두면 `for x in dll:`, `list(dll)`, `" -> ".join(...)`은 물론이고, `Queue` 등 다른 자료구조에서도 그대로 재사용할 수 있다.
- 문자열을 반복문에서 `+=`로 합치면 `O(N²)`가 되므로, 파이썬에서는 항상 **`join()`(`O(N)`)**을 사용한다.

---

## 2. 제너레이터(`yield`)에서 `IndexError` / `StopIteration` 오해 바로잡기
- **`IndexError`**: `__iter__`가 없이 옛날 방식(`__getitem__`)으로 `for`문을 돌 때만 종료 신호로 쓰인다. `__iter__` 안에서 `raise IndexError`를 던지면 `for`문이 끝나지 않고 진짜 에러가 터진다.
- **`StopIteration` (PEP 479)**: `yield`를 쓰는 제너레이터 함수에서는 **`StopIteration`을 직접 `raise`하면 안 된다** (`RuntimeError` 발생).
- 함수가 자연스럽게 끝에 도달하거나 `return`을 만나면 파이썬이 내부에서 자동으로 `StopIteration`을 처리해 `for`문을 정상 종료시킨다.
- `while cur is not None:` 패턴을 쓰면 `yield`를 1번만 쓰고도 빈 리스트·1개·N개 노드를 모두 깔끔하게 처리할 수 있다.

---

## 3. `__str__` 구현 중 마주친 에러 2가지와 책임의 분리
1. **`UnboundLocalError`**:
   - 값을 대입(`=`)하기 전에 변수 이름(`result`)만 단독으로 적으면 파이썬이 "아직 값이 없는 변수를 읽으려 한다"고 판단해 에러가 난다.
2. **`join()`의 `TypeError`와 책임의 분리**:
   - `" -> ".join(...)`은 모든 요소가 `str`이어야 한다.
   - 호출하는 쪽에서 `dd.append(str(i))`처럼 억지로 문자열로 바꿔 넣으면, 자료구조가 정수를 저장하지 못하게 된다.
   - **원칙**: 자료구조에는 원본 타입(`int`, `str`, `None` 등) 그대로 저장하고, **문자열 변환 책임은 출력 담당인 `__str__` 내부(`str(n)`)**가 진다.

---

## 4. `isinstance(n, str)` vs `str(n)`
- 파이썬에서 타입을 확인하는 공식 내장 함수는 **`isinstance(값, str)`**이다 (`type(n) != string`처럼 변수명과 비교하지 않도록 주의).
- 단, **`str(n)`은 이미 문자열이 들어와도 에러 없이 그대로 돌려주므로**, 문자열 변환이 목적일 때는 굳이 `if isinstance(n, str):`로 분기하지 않고 `str(n)`만 써도 안전하고 간결하다.
