# `double_linked_list.py` 구현 & 피드백 기록 로그

- **대상 파일**: [double_linked_list.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py)
- **기록 방식**: 잦은 Git 커밋 없이, 회차별 핵심 변경 사항을 **`diff` 블록 + 라인 참조 링크 + 피드백** 형태로 누적 기록

---

## 1회차 리뷰 (2026-12-17 10:26 ~ 13:08) — `append()` 완성 및 `insert()` 포인터 순서 점검

### 검토 대상 코드 참조
- `append()` 구현: `self.tail` 포인터를 활용한 `O(1)` 맨 끝 삽입 구현 완료.
- `insert()` 초안의 핵심 이슈 4가지:
  1. **포인터 덮어쓰기 순서 함정**: `cur.prev = new_node` 이후에 `cur.prev.next`를 참조하면 원래 앞 노드가 아니라 `new_node` 자신을 가리키게 됨.
  2. **대입 대상 오지정**: `prev_node.next = cur` / `new_node.prev.next = cur`처럼 `new_node`가 아닌 `cur`를 대입해 새 노드가 건너뛰어짐.
  3. **`cur` 변수 미초기화**: `cur : Node | None`만 적어두고 `= self.head` 대입이 빠져 `UnboundLocalError` 발생 위험.
  4. **양끝 경계 케이스 누락**: `index == 0`(맨 앞 삽입 시 `cur.prev is None` + `self.head` 갱신) 및 `index == ind + 1`(맨 끝 삽입 시 `self.tail` 갱신) 처리 누락.

### 관련 학습 문서
- 메모리 참조 원리 & `id()` 검증 정리: [2026-12-17_1318_파이썬_노드_메모리_참조_원리_및_id_확인_질문.md](file:///Users/ghwo61351/tasks_ghwo6/B05-01/AI_DOC/help/2026-12-17_1318_파이썬_노드_메모리_참조_원리_및_id_확인_질문.md)

---

## 2회차 리뷰 (2026-12-17 13:24) — `insert()` 7가지 전체 케이스 완성 ✅

### 변경 내용 (`diff` — 1회차 대비)
```diff
--- a/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py (1회차)
+++ b/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py (2회차)
@@ -49,18 +49,36 @@ class DoubleLinkedList:
         # 자료가 1개 이상 있을떄 self.head != None

-        cur : Node | None
+        cur : Node | None = self.head
         ind = 0

-        prev_node = self.head
-
+        # 탐색 과정
         while cur.next is not None and index > ind:
-            prev_node = cur
             cur = cur.next
             ind +=1

+        # index까지 도달했을떄
         if index == ind:
-            new_node.prev = cur.prev
-            new_node.next = cur
-            cur.prev= new_node
-            # cur.prev.next = cur
-            prev_node.next = cur
+
+            # index ==0일떄
+            if cur == self.head:
+                new_node.next = cur
+                cur.prev = new_node
+                self.head = new_node
+
+            # index != 0 일때
+            else:
+                new_node.prev = cur.prev
+                new_node.next = cur
+
+                new_node.prev.next = new_node
+                cur.prev = new_node
+
+        # 마지막에 insert할 경우
+        elif index == ind +1:
+            cur.next = new_node
+            new_node.prev = cur
+            self.tail = new_node
+        # 해당 인덱스만큼의 길이에 도달하지 못할때
+        else:
+            pass
```

### 현재 코드 라인 참조
- `append()` `O(1)` 구현부: [double_linked_list.py#L18-L30](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py#L18-L30)
- `cur` 초기화 및 탐색: [double_linked_list.py#L51-L57](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py#L51-L57)
- `index == 0` / 중간 삽입 분기 (`new_node.prev.next = new_node` 활용): [double_linked_list.py#L60-L75](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py#L60-L75)
- 맨 끝 바로 뒤 삽입 + `self.tail` 갱신: [double_linked_list.py#L78-L81](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py#L78-L81)

### 피드백
- **잘된 점 (모든 케이스 통과 🎉)**:
  - 불필요한 `prev_node` 임시 변수를 없애고, 이중 연결 리스트의 `prev` 포인터(`new_node.prev.next = new_node`)를 메모리 참조 원리에 맞게 정확히 활용함.
  - `head` 삽입, 중간 삽입, `tail` 삽입, 빈 리스트, 음수 인덱스, 범위 초과까지 7가지 경계 조건이 모두 누락 없이 처리됨.
- **아주 작은 스타일 팁 (선택)**:
  - [L64](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/01_EXAMPLE/02_data_structure/linked_list/double_linked_list.py#L64)의 `cur == self.head`는 객체 주소(동일성) 비교이므로 `cur is self.head`로 쓰면 더 파이썬다운 표현이 됩니다.

### 다음 단계 체크리스트
- [ ] 앞→뒤(`head → tail`) / 뒤→앞(`tail → head`) 양방향 출력 메서드로 `prev`·`next` 대칭 연결 검증
- [ ] 삭제(`remove`) 및 조회(`find`) 구현 연습
- [ ] 과제 필수 `O(1)` 메서드 6종 구현 (`insert_front`, `insert_back`, `remove_front`, `remove_back`, `remove_node`, `move_to_front`)
