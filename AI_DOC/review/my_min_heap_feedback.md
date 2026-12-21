# `my_min_heap.py` 구현 & 시행착오(`diff` + 주석 아카이브) 전체 기록 로그

- **대상 파일**: [my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py)
- **기록 목적**: 파일 안에 주석으로 남겨둔 초기 사고 실험(`L51-L69`, `L100-L108` 등)부터 현재 동작 코드까지의 **전체 진화 과정을 하나도 빠짐없이 보존·분석**

---

## 1. `push()` 구현 및 주석 메모 정리 ([L15-L49](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L15-L49))

### 코드 속 본인 주석 메모와 의미
- `# 일단 알고있는 지식으로 짜보도로 함` ([L1](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L1))
- `# (10) -> 4, 1` ([L27](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L27)): `10`번 자리 삽입 시 `(idx - 1) // 2`로 거슬러 올라가면 `4 → 1`이 나온다는 손계산 흔적.
- `# 이제 부모를 순서대로 조회가 가능하다. root인 0은 제외한다. / # 사실 cur = self._root 한 시점에서 0에 위치했다.` ([L32-L33](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L32-L33)): `while find_idx not in [1, 2]:` 조건 덕분에 `0`을 리스트에 넣지 않아도 이미 `cur`가 `0`(루트)에서 출발하므로 `search_idx_list[::-1]`만 따라가면 정확히 부모 노드에 도착한다는 핵심 원리 메모.
- `# % 2 했을때 1이면 왼쪽` ([L41](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L41)): 0-based 완전 이진 트리에서 홀수 인덱스는 항상 왼쪽 자식, 짝수 인덱스는 항상 오른쪽 자식이라는 규칙.

### `push()` 초안 → 현재 보완 `diff`
```diff
@@ -40,6 +40,8 @@ class BinaryTree:
         # % 2 했을때 1이면 왼쪽
         if self.size % 2 == 1:
             cur.left = push_node
         else:
             cur.right = push_node
-        return
+
+        push_node.parent = cur
+        self.size += 1
+        return True
```

---

## 2. `search()` 진화 전 과정 (주석 처리된 3개 버전 완벽 복원 & `diff`)

파일 안에 주석으로 남아 있는 코드들은 단순 오답이 아니라 **비재귀의 한계 체감 → 재귀 전환 → 논리 연산 해결 → 단락 평가 최적화**로 이어지는 정석적인 사고 발전 단계입니다.

---

### [버전 1 — 주석 보존] 단일 포인터(`cur`) 비재귀 탐색 시도 ([L51-L58](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L51-L58))

```python
def search(self, data):
    cur = self._root
    if data == cur.data:
        return cur
    if data < cur.data:
        return
    else:
        if cur.left.data < data:
            ...  # ← 여기서 멈추고 주석 처리!
```
- **잘 잡은 점**: `if data < cur.data: return`으로 **"최소 힙의 루트보다 더 작은 값은 트리에 절대 없다"**는 가지치기(Pruning) 아이디어를 처음부터 정확히 포착함!
- **멈춘 이유(핵심 깨달음)**: `cur` 변수 하나만 들고 왼쪽(`cur.left`)으로 내려가면, 거기서 못 찾았을 때 **다시 위로 돌아와 오른쪽(`cur.right`) 가지를 탐색할 방법(되돌아올 길)이 없음**을 깨닫고 아래 주석([L60](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L60))을 남김:
  > `# search를 할때는 재귀형으로 코드를 짜야한다고 한다.`

---

### [버전 2 — 주석 보존] 클래스 내부 재귀 메서드 첫 시도 ([L62-L69](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L62-L69))

```diff
--- 버전 1: 단일 포인터 비재귀 시도 (L51-L58)
+++ 버전 2: 클래스 내부 재귀 첫 시도 (L62-L69 주석)
@@ -1,8 +1,8 @@
-def search(self, data):
-    cur = self._root
-    if data == cur.data:
-        return cur
-    if data < cur.data:
-        return
-    else:
-        if cur.left.data < data:
+def search(self, data, node: TreeNode):
+    if node.data == data:
+        return node
+    elif node.data < data:
+        if node.left:
+            return self.search(self, data, node.left)
+        if node.right:
+            return self.search(self, data, node.right)
```
- **꼬였던 지점 3가지**:
  1. **`self` 이중 전달**: `self.search(self, data, node.left)`처럼 호출하면 파이썬이 자동으로 넘기는 `self`까지 합쳐 인자가 4개가 되어 `TypeError` 발생 (`self.search(data, node.left)` 또는 클래스 밖 함수로 분리 필요).
  2. **왼쪽 조기 `return` 버그**: 왼쪽 자식(`node.left`)이 존재하기만 하면 찾든 못 찾든 `return`해 버려서, 왼쪽에서 `None`이 나와도 `if node.right:`가 절대 실행되지 않음.
  3. **`node is None` 입구 방어 부재**.

---

### [버전 3 — 중간 실험] 외부 함수 분리 & `return left | right` 실험

```diff
--- 버전 2: 클래스 내부 재귀 첫 시도 (L62-L69 주석)
+++ 버전 3: 외부 함수 분리 & 비트 연산자 실험
@@ -1,8 +1,10 @@
-def search(self, data, node: TreeNode):
+def search(data, node: TreeNode):
     if node.data == data:
         return node
-    elif node.data < data:
+    elif node != None and node.data < data:
         if node.left:
-            return self.search(self, data, node.left)
+            left = search(data, node.left)
         if node.right:
-            return self.search(self, data, node.right)
+            right = search(data, node.right)
+
+        return left | right
```
- **발전한 점**: `self` 문제를 해결하고, 왼쪽·오른쪽 결과를 각각 받아서 둘 중 찾은 노드를 반환하려는 구조로 진화!
- **꼬였던 지점 3가지**:
  1. 값 계산식의 `|`는 비트 연산자(Bitwise OR)라 `TreeNode`/`None` 연산 시 `TypeError`.
  2. 자식이 없는 리프 노드에서 `left`, `right` 미선언으로 `UnboundLocalError`.
  3. `node != None`이 두 번째 줄 `elif`에 있어 첫 줄 `node.data`를 지켜주지 못함.

---

### [버전 4 — 주석 보존] 3대 버그를 모두 해결한 첫 정답 버전 ([L100-L108](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L100-L108))

```diff
--- 버전 3: 비트 연산자 실험
+++ 버전 4: Guard Clause + 초기화 + or 논리 연산 (L94-L108 주석 포함)
@@ -1,10 +1,14 @@
 def search(data, node: TreeNode):
+    if node is None:
+        return None
     if node.data == data:
         return node
-    elif node != None and node.data < data:
+    elif node.data < data:
+        left = None
+        right = None
         if node.left:
             left = search(data, node.left)
         if node.right:
             right = search(data, node.right)
-        return left | right
+        return left or right
```
- **의미**: **기능적으로 완전히 정상 동작하는 첫 정답 코드!**
- **아쉬웠던 단 1가지**: `left`에서 이미 원하는 노드를 찾았더라도, `if node.right:`를 무조건 실행해 오른쪽 서브트리까지 다 훑고 나서야 `return left or right`를 수행함.

---

### [버전 5 — 현재 활성 코드] 단락 평가(조기 반환) 최적화 완성본 ([L93-L113](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L93-L113)) ✅

```diff
--- 버전 4: left, right 모두 탐색 후 left or right (L100-L108 주석)
+++ 버전 5: 왼쪽 발견 시 즉시 반환 & 중복 if 제거 (현재 활성 코드)
@@ -4,11 +4,8 @@ def search(data, node: TreeNode):
     if node.data == data:
         return node
     elif node.data < data:
-        left = None
-        right = None
-        if node.left:
-            left = search(data, node.left)
-        if node.right:
-            right = search(data, node.right)
-        return left or right
+        left = search(data, node.left)
+        if left is not None:
+            return left
+        return search(data, node.right)
+    return None
```
- **완성 포인트**:
  - 왼쪽에서 찾으면 오른쪽은 아예 호출하지 않고 즉시 종료!
  - 최상단 `if node is None: return None` 경비원이 자식이 `None`인 경우도 자동으로 처리해 주어 `if node.left:` / `if node.right:` 분기까지 깔끔히 사라짐.

---

## 3. 남은 미완성 영역 현재 상태 메모

- **`delete(self, data)` ([L72-L80](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L72-L80))**: 현재 `search(data, cur)`로 존재 여부(`True`/`False`)만 확인하는 뼈대 상태 → 힙 표준 연산인 **`pop(self)`(루트 최솟값 추출)**부터 먼저 구현하는 것을 권장.
- **`_heapify_up` ([L84-L89](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L84-L89))**: `self` 매개변수 추가 + `node.data`와 `node.parent.data` 값 교환 반복 로직 작성 예정.

---

## 4. `_heapify_up` 두 가지 방식 완성 기록 (`.data` 값 교환 vs 박스 포인터 통째 교환) ✅

### 방식 A: `.data` 값 교환 버전 완성 ([L122-L129 주석 보존](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L122-L129))
- **초기 시행착오**: `cur = cur.parent`로 먼저 올라간 뒤 처음 고정된 `node.data`와 비교·교환하여 2칸 이상 올라가야 할 때 중간에서 멈추는 버그 발견.
- **해결 (`diff`)**: 먼저 `cur.data`와 `cur.parent.data`를 교환한 뒤 `cur = cur.parent`로 이동하도록 수정하여 4줄로 완성!

```diff
 def heapify_up(node: TreeNode):
     cur = node
-    while cur.parent and node.data < cur.parent.data:
-        cur = cur.parent
-        cur.data, node.data = node.data, cur.data
+    while cur.parent and cur.data < cur.parent.data:
+        cur.data, cur.parent.data = cur.parent.data, cur.data
+        cur = cur.parent
```

---

### 방식 B: 노드 박스(포인터) 통째 교환 보스전 클리어 ([L63-L119 활성 코드](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L63-L119)) 🔥

노드 안의 `.data`만 바꾸는 것에 그치지 않고, **실제 `TreeNode` 객체의 포인터 연결 전체를 맞바꾸는 고난도 구현**까지 단계별로 완성함.

#### 해결해 나간 4단계 `diff` 요약
1. **조부모(`grand_parent_node`) & `self._root` 갱신**: 부모가 루트였을 때 `self._root = cur`로 교체, 아니면 조부모의 원래 왼쪽/오른쪽 자리에 `cur` 연결.
2. **좌·우 대칭 튜플 스왑**: 반대쪽 자식까지 `cur.right, parent_node.right = parent_node.right, cur.right` 형태로 양방향 맞교환하여 기존 자식 유실 및 자기 자신 순환 버그 해결.
3. **박스 이동 시 `cur = cur.parent` 제거**: 상자 자체가 이미 한 칸 위로 올라갔으므로 한 칸 더 건너뛰지 않도록 `cur = cur.parent` 제거([L117-L119 주석](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L117-L119)).
4. **딸려 온 형제 및 기존 자식들의 `.parent` 전선 + `None` 방어**:
   - 분기별로 형제 쪽(`cur.right` 또는 `cur.left`)만 정확히 골라 `.parent = cur` 갱신 (불필요한 중복 대입까지 피한 깔끔한 설계!)
   - 내려간 `parent_node.left` / `parent_node.right`가 `None`이 아닐 때만 `.parent = parent_node` 갱신.

```diff
--- _heapify_up 박스 교환 1차 초안
+++ _heapify_up 박스 교환 최종 완성본 (L63-L119)
@@ -1,22 +1,33 @@
-    def heapify_up(self, node: TreeNode):
+    def _heapify_up(self, node: TreeNode):
         cur = node
         ...
             if parent_node.left == cur:
                 cur.left, parent_node.left = parent_node, cur.left
-                cur.right = parent_node.right
+                cur.right, parent_node.right = parent_node.right, cur.right
+                if cur.right:
+                    cur.right.parent = cur
             else:
                 cur.right, parent_node.right = parent_node, cur.right
-                cur.left = parent_node.left
+                cur.left, parent_node.left = parent_node.left, cur.left
+                if cur.left:
+                    cur.left.parent = cur
 
-            # 계속 순회를 위해 계속 나아감
-            cur = cur.parent
+            if parent_node.right:
+                parent_node.right.parent = parent_node
+            if parent_node.left:
+                parent_node.left.parent = parent_node
+
+            # 굳이 옮겼는데 또 할 필요없음 옮긴 자리 그대로 탐색 가능
+            # cur = cur.parent
```

#### 자동 검증 결과 ✅
- 랜덤 숫자 25개 삽입 × **100회 반복 테스트 (총 2,500회 `push`)** 실행 결과:
  - 완전 이진 트리 빈틈 없는 모양 유지: **100% 통과**
  - 모든 노드의 양방향 `parent` / `left` / `right` 포인터 무결성: **100% 통과**
  - 최소 힙 불변성(`parent.data <= child.data`) 및 루트 최솟값 보장: **100% 통과**
  - `search()` 전 원소 탐색 일치: **100% 통과**
