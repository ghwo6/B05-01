# `double_linked_list.py` — `delete()` 구현 채팅별 변경(`diff`) & 리뷰 기록

- **작성 일시**: 2026-12-19 21:28
- **대상 파일**: [double_linked_list.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py)
- **정리 기준**: `delete(self, data)` 구현 과정에서 주고받은 채팅 회차(1차~5차)별 변경 사항을 `diff` + 피드백으로 분리 기록

---

## 1차 채팅 (2026-12-19 21:13) — `delete()` 최초 구현

### 변경 내용 (`diff` — 기존 `insert()` 이후 `delete()` 신규 추가)
```diff
--- a/double_linked_list.py (기존)
+++ b/double_linked_list.py (1차)
@@ -91,3 +91,40 @@ class DoubleLinkedList:
         # 해당 인덱스만큼의 길이에 도달하지 못할때
         else:
             pass
+    def delete(self,data):
+        if self.head == None:
+            print("더블링크드 리스트안에 데이터가 하나도 없습니다.")
+            return False
+
+        cur = self.head
+
+        # 데이터가 1개 일때
+        if cur.next is None:
+            if cur.data == data:
+                self.head = None
+                self.tail = None
+                return True
+            return False
+
+        while cur.next is not None and cur.data != data:
+            cur = cur.next
+
+        if cur.data == data:
+            cur.prev.next = cur.next
+            cur.next.prev = cur.prev
+            return True
+
+        return False
```

### 피드백
- **잘된 점**: 빈 리스트, 노드 1개, 중간 노드 삭제, 없는 값 처리와 `True`/`False` 반환 일관성이 잘 잡힘.
- **발견된 문제 (노드 2개 이상 `[A] ◀─▶ [B]` 기준)**:
  1. `head` 삭제(`delete("A")`) 시 `cur.prev`가 `None`이라 `cur.prev.next`에서 `AttributeError` + `self.head` 미갱신.
  2. `tail` 삭제(`delete("B")`) 시 `cur.next`가 `None`이라 `cur.next.prev`에서 `AttributeError` + `self.tail` 미갱신.

---

## 2차 채팅 (2026-12-19 21:17) — `cur.next is not None` 방어 추가

### 변경 내용 (`diff` — 1차 대비)
```diff
--- a/double_linked_list.py (1차)
+++ b/double_linked_list.py (2차)
@@ -124,6 +124,7 @@ class DoubleLinkedList:
         if cur.data == data:
             cur.prev.next = cur.next
-            cur.next.prev = cur.prev
+            if cur.next is not None:
+                cur.next.prev = cur.prev
             return True
```

### 피드백
- **해결된 점**: `tail` 삭제 시 `None.prev` `AttributeError`가 발생하지 않도록 방어됨.
- **남은 문제**:
  1. `tail` 삭제 시 에러는 안 나지만 **`self.tail`이 여전히 삭제된 노드를 가리킴** (이후 `append()` 시 리스트가 꼬임).
  2. `head` 삭제 시 `cur.prev.next`에서 여전히 `AttributeError` + `self.head` 미갱신.

---

## 3차 채팅 (2026-12-19 21:19) — `tail` 삭제 시 `self.tail` 갱신 추가

### 변경 내용 (`diff` — 2차 대비)
```diff
--- a/double_linked_list.py (2차)
+++ b/double_linked_list.py (3차)
@@ -124,6 +124,10 @@ class DoubleLinkedList:
         if cur.data == data:
+            # 만약에 tail을 지울때
+            if cur == self.tail:
+                self.tail = cur.prev
+
             cur.prev.next = cur.next
             if cur.next is not None:
                 cur.next.prev = cur.prev
```

### 피드백
- **해결된 점**: **`tail` 삭제가 100% 해결됨** (`self.tail = cur.prev` + 이전 노드의 `.next = None`까지 정확).
- **남은 문제**: `head` 삭제 시 `cur.prev.next`에서 여전히 `AttributeError` + `self.head` 미갱신.

---

## 4차 채팅 (2026-12-19 21:23) — `head` 삭제 시 `self.head` 갱신 추가

### 변경 내용 (`diff` — 3차 대비)
```diff
--- a/double_linked_list.py (3차)
+++ b/double_linked_list.py (4차)
@@ -124,6 +124,11 @@ class DoubleLinkedList:
+        # 순회 이후 찾았을떄
         if cur.data == data:
+
+            # 만약에 head를 지울떄
+            if cur == self.head:
+                self.head = cur.next
+
             # 만약에 tail을 지울때
             if cur == self.tail:
                 self.tail = cur.prev
```

### 피드백
- **해결된 점**: `self.head = cur.next` 갱신 로직이 추가됨.
- **남은 문제 (딱 1줄)**: `cur == self.head`로 `self.head`를 옮긴 뒤에도 아래 `cur.prev.next = cur.next`가 조건 없이 무조건 실행되어, `cur.prev`가 `None`인 상태에서 여전히 `AttributeError` 발생.

---

## 5차 채팅 (2026-12-19 21:26) — `head` / `tail` Early Return 분리로 최종 완성 ✅

### 변경 내용 (`diff` — 4차 대비)
```diff
--- a/double_linked_list.py (4차)
+++ b/double_linked_list.py (5차 최종)
@@ -127,13 +127,16 @@ class DoubleLinkedList:
             # 만약에 head를 지울떄
             if cur == self.head:
                 self.head = cur.next
+                cur.next.prev = None
+                return True

             # 만약에 tail을 지울때
             if cur == self.tail:
                 self.tail = cur.prev
+                cur.prev.next =None
+                return True

             cur.prev.next = cur.next
-            if cur.next is not None:
-                cur.next.prev = cur.prev
+            cur.next.prev = cur.prev
             return True
```

### 최종 코드 라인 참조
- 빈 리스트 & 노드 1개 차단 (Guard Clause): [double_linked_list.py#L94-L119](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py#L94-L119)
- `head` / `tail` / 중간 노드 삭제 최종 완성부: [double_linked_list.py#L124-L143](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py#L124-L143)

### 최종 피드백
- **핵심 성장 포인트 🎉**:
  - `L112`에서 노드 1개 케이스를 먼저 처리해 **"이후에는 항상 노드가 2개 이상"**이라는 불변 조건을 확보한 뒤,
  - `head` 삭제(`return True`) → `tail` 삭제(`return True`) → 중간 노드 2줄 연결(`return True`)로 **Guard Clause + Early Return** 구조를 스스로 깔끔하게 완성함.
  - 빈 리스트 / 노드 1개 / `head` / `tail` / 중간 노드 / 없는 값 **6가지 모든 케이스 완벽 통과!**
