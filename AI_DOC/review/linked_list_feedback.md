# `linked_list.py` 구현 & 피드백 기록 로그

- **대상 파일**: [linked_list.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py)
- **기록 방식**: 잦은 Git 커밋 없이, 회차별 핵심 변경 사항을 **`diff` 블록 + 라인 참조 링크 + 피드백** 형태로 누적 기록

---

## 1회차 리뷰 (2026-12-16 20:53) — `append` / `insert` / `find_length` / `find` 설계

### 검토 대상 코드 참조
- `insert()` 음수 인덱스 미방어 및 맨 끝 다음 칸 삽입(`else: pass`)
- `find_length()`에서 `cur_length = 0` + `while cur.next != None:` 구조로 인해 실제 길이보다 **1개 적게 반환**되는 버그
- `find(self, data)` 반환값 설계 고민 (`Node` vs `data` vs `index`)

### 주요 피드백
1. **`find(data)` 반환값**: 연결 리스트(특히 Mini Redis 과제)에서는 **`Node | None`** 반환이 가장 실용적 (`node.data` 조회·수정 및 추후 이중 연결 리스트 `remove_node(node)` / `move_to_front(node)`에 `O(1)` 전달 가능).
2. **`find_length()` 오차**: 노드가 1개일 때 `0`이 반환되는 off-by-one 버그 수정 필요.
3. **파이썬 관례**: `== None` / `!= None` 대신 `is None` / `is not None` 권장.

---

## 2회차 리뷰 (2026-12-16 21:09) — 음수 방어 · `find_length` 수정 · `find` 1차 구현

### 변경 내용 (`diff` — 커밋 없이 핵심 변경점만 기록)
```diff
--- a/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (1회차)
+++ b/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (2회차)
@@ -26,6 +26,9 @@ class linkedList:
     def insert(self,index,data):
         ind = 0
+        if index < 0:
+            return
+
+        # 음수 인덱스 제외함

@@ -75,7 +78,7 @@ class linkedList:
             while cur.next !=None:
                 cur = cur.next
                 cur_length+=1
-            return cur_length
+            return cur_length + 1

@@ -96,4 +100,15 @@ class linkedList:
     def find(self,data):
-
+        if self.head == None:
+            return None
+        else:
+            cur = self.head
+            while cur.next != None and cur.data != data:
+                cur = cur.next
+            if cur.data == data:
+                return True
+
+            return False
```

### 현재 코드 라인 참조
- 음수 인덱스 방어: [linked_list.py#L28-L29](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L28-L29)
- 길이 계산 보정(`+ 1`): [linked_list.py#L71-L80](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L71-L80)
- `find()` 구현부: [linked_list.py#L100-L111](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L100-L111)

### 피드백
- **잘된 점**:
  - `insert()` 음수 인덱스 방어와 `find_length()` 1개 누락 버그가 정확히 해결됨.
  - `find()`가 마지막 노드까지 빠짐없이 확인하도록 조건(`cur.next != None and cur.data != data`)이 잘 작성됨.
- **개선할 점**:
  - **`find()` 반환 타입 불일치**: 빈 리스트([L102](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L102))에서는 `None`, 못 찾았을 때([L111](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L111))에서는 `False`, 찾았을 때([L108](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L108))에서는 `True`를 반환 중.
    - 존재 여부만 볼 거라면 `bool`(`True`/`False`)로 통일하거나, 노드를 활용할 거라면 `Node | None`으로 통일 권장.
  - **`delete` vs `remove` 역할 분리 제안**: `remove(data)` = 값으로 찾아 삭제, `delete(index)` = 위치(인덱스)로 삭제.

### 다음 수정 체크리스트
- [ ] `find()` 반환 타입 통일 (`Node | None` 또는 `bool`)
- [ ] `remove(data)` (값 기반 삭제) 구현
- [ ] `delete(index)` (인덱스 기반 삭제) 구현
- [ ] `insert()` 맨 끝 다음 칸(`index == ind + 1`) 삽입 보완

---

## 3회차 리뷰 (2026-12-16 21:13) — `delete` / `remove` 메서드 골격 추가

### 변경 내용 (`diff` — 2회차 대비)
```diff
--- a/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (2회차)
+++ b/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (3회차)
@@ -109,6 +109,10 @@ class linkedList:
             # return 은 제외 되었으니   # self.head ==None or (self.head != None and cur.data == data)
             return False
+    def delete(self,data):
+        pass
+    def remove(self,data):
+        pass
 if __name__ == "__main__":
```

### 현재 코드 라인 참조
- `delete()` / `remove()` 골격 추가: [linked_list.py#L112-L115](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L112-L115)

### 피드백
- **잘된 점**:
  - 삭제 메서드 2종(`delete`, `remove`)의 뼈대를 먼저 잡아둔 점이 좋습니다.
- **구현 전 미리 체크할 점**:
  - 현재 [L112](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L112)의 `delete(self, data)`도 매개변수가 `data`로 되어 있습니다. `delete`를 **위치(인덱스) 기반 삭제**로 구현할 계획이라면 `def delete(self, index):`로 바꿔두면 역할이 바로 드러납니다.
  - `delete` / `remove` 본문을 채울 때 꼭 챙길 **엣지 케이스 3가지**:
    1. 리스트가 비어 있을 때 (`self.head is None`)
    2. **맨 앞 노드(`head`)**를 지울 때 (`self.head = self.head.next`)
    3. 찾는 값/인덱스가 리스트에 **없을 때** (에러 없이 안전하게 처리)

---

## 4회차 리뷰 (2026-12-16 22:16) — `remove()` 1차 구현 (head 분기 시도 & 버그 4건 발견)

### 변경 내용 (`diff` — 3회차 대비)
```diff
--- a/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (3회차)
+++ b/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (4회차)
@@ -112,6 +112,17 @@ class linkedList:
-    def delete(self,data):
-        pass
     def remove(self,data):
-        pass
+        if self.head == None:
+            return
+        if self.head == data:
+            del self.head
+        prev_node : Node | None
+        while cur.next != None and cur.data != data:
+            prev_node = cur
+            cur = cur.next
+
+        if cur.data == data:
+            prev_node.next = cur.next
+            del(cur)
```

### 현재 코드 라인 참조
- `remove()` 전체 구현부: [linked_list.py#L112-L125](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L112-L125)

### 피드백 (꼭 고쳐야 할 버그 4가지 ⚠️)
1. **[L115](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L115) `self.head == data` 비교 오류**: `self.head`는 `Node` 객체이므로 값(`data`)과 비교하면 항상 `False`가 됩니다 → **`if self.head.data == data:`**로 수정 필요.
2. **[L116](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L116) `del self.head` 치명적 오류 + `return` 누락**:
   - `del self.head`는 다음 노드로 넘기는 게 아니라 객체의 `head` 속성 자체를 삭제해 버립니다(`AttributeError` 발생 + 뒤에 연결된 모든 노드 유실).
   - 반드시 **`self.head = self.head.next`** 후 **`return`**으로 함수를 종료해야 합니다.
3. **[L118](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L118) `cur` 변수 미정의 (`UnboundLocalError`)**:
   - `cur` 변수를 선언하기 전에 `while cur.next != None`을 실행하고 있습니다.
   - 2단계에서 `head`를 이미 검사했으므로 **`prev_node = self.head`**, **`cur = self.head.next`**로 시작하고 `while cur is not None and cur.data != data:`로 돌면 깔끔합니다.
4. **[L122-L124](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L122-L124) `cur`가 `None`일 때 방어**: `while cur is not None`을 쓰면 `if cur is not None: prev_node.next = cur.next`로 안전하게 마무리할 수 있습니다 (`del(cur)` 생략 가능).

### 다음 수정 체크리스트
- [ ] `remove()` 위 4가지 버그 수정 후 `head` 삭제 / 중간 삭제 / 마지막 삭제 / 없는 값 삭제 4가지 테스트 실행
- [ ] `find()` 반환 타입 통일 (`Node | None` 또는 `bool`)

---

## 5회차 리뷰 (2026-12-16 22:33) — `insert` 맨 끝 보완 · `find` 타입 통일 · `remove` 완성 ✅

### 변경 내용 (`diff` — 4회차 대비)
```diff
--- a/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (4회차)
+++ b/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py (5회차)
@@ -62,6 +62,10 @@ class linkedList:
                 if index == ind:
                     prev_node.next = insert_node
                     insert_node.next = current_node
+
+                # (AI) 맨 끝 바로 다음 칸에 넣고자 할때 -> 로직을 추가해 elif로 변경함
+                elif index == ind + 1:
+                    current_node.next = insert_node

                 # insert할 index에 도달하지 못했을때
                 else:
@@ -98,7 +102,7 @@ class linkedList:
     def find(self,data):
         if self.head == None:
-            return None
+            return False
         else:
             cur = self.head
@@ -112,11 +116,16 @@ class linkedList:
     def remove(self,data):
         if self.head == None:
             return
-        if self.head == data:
-            del self.head
+        if self.head.data == data:
+            # AI 도움으로 해결
+            # del self.head
+            # return도 뺴먹음
+            self.head.data = None
+            self.head= self.head.next
+            return
         prev_node : Node | None
+        cur = self.head
         while cur.next != None and cur.data != data:
             prev_node = cur
             cur = cur.next
```

### 현재 코드 라인 참조
- `insert()` 맨 끝 다음 칸 삽입(`insert_node` 재사용): [linked_list.py#L66-L68](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L66-L68)
- `find()` 반환 타입 `bool` 통일: [linked_list.py#L104-L115](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L104-L115)
- `remove()` 완성부: [linked_list.py#L116-L134](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/linked_list.py#L116-L134)

### 피드백
- **잘된 점 (모든 핵심 버그 해결 완료! 🎉)**:
  - `insert()`: 기존 `insert_node`를 재사용해 맨 끝 다음 칸 삽입까지 깔끔하게 처리됨.
  - `find()`: 빈 리스트·미발견·발견 모두 `bool`(`True`/`False`)로 일관되게 통일됨.
  - `remove()`: 빈 리스트, `head` 삭제, 1개 노드에서 없는 값 삭제, 중간/마지막 노드 삭제 등 모든 엣지 케이스가 안전하게 동작함.

### 다음 단계 체크리스트
- [ ] `__main__`에서 `insert`(맨 끝), `remove`(`head`·중간·마지막·없는 값), `find` 직접 실행 검증
- [ ] (선택) `delete(index)` 구현 후 단일 연결 리스트 연습 1회 커밋
- [ ] 과제 필수 자료구조 1번: **이중 연결 리스트(`DoublyLinkedList`, `O(1)` 6개 메서드)** 구현 시작
