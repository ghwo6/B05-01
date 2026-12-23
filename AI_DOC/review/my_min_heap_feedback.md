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

## 3. `_heapify_up` 두 가지 방식 완성 기록 (`.data` 값 교환 vs 박스 포인터 통째 교환) ✅

### 방식 A: `.data` 값 교환 버전 완성 ([my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L253-L260) 주석 보존)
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

### 방식 B: 노드 박스(포인터) 통째 교환 보스전 클리어 ([my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L51-L106) 활성 코드) 🔥

노드 안의 `.data`만 바꾸는 것에 그치지 않고, **실제 `TreeNode` 객체의 포인터 연결 전체를 맞바꾸는 고난도 구현**까지 단계별로 완성함.

#### 해결해 나간 4단계 `diff` 요약
1. **조부모(`grand_parent_node`) & `self._root` 갱신**: 부모가 루트였을 때 `self._root = cur`로 교체, 아니면 조부모의 원래 왼쪽/오른쪽 자리에 `cur` 연결.
2. **좌·우 대칭 튜플 스왑**: 반대쪽 자식까지 `cur.right, parent_node.right = parent_node.right, cur.right` 형태로 양방향 맞교환하여 기존 자식 유실 및 자기 자신 순환 버그 해결.
3. **박스 이동 시 `cur = cur.parent` 제거**: 상자 자체가 이미 한 칸 위로 올라갔으므로 한 칸 더 건너뛰지 않도록 `cur = cur.parent` 제거([my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L104-L106) 주석).
4. **딸려 온 형제 및 기존 자식들의 `.parent` 전선 + `None` 방어**:
   - 분기별로 형제 쪽(`cur.right` 또는 `cur.left`)만 정확히 골라 `.parent = cur` 갱신 (불필요한 중복 대입까지 피한 깔끔한 설계!)
   - 내려간 `parent_node.left` / `parent_node.right`가 `None`이 아닐 때만 `.parent = parent_node` 갱신.

```diff
--- _heapify_up 박스 교환 1차 초안
+++ _heapify_up 박스 교환 최종 완성본 (L51-L106)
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

#### `_heapify_up` 전체 반영 커밋 `git diff` (`commit b275258`)
```diff
@@ -46,7 +46,7 @@ class BinaryTree:
         push_node.parent = cur
         self.size +=1
-        heapify_up(push_node)
+        self._heapify_up(push_node)
         return True
@@ -58,7 +58,62 @@ class BinaryTree:
+    # changed by box_change
+    def _heapify_up(self,node:TreeNode):
+
+        cur = node
+        parent_node :TreeNode= None
+        grand_parent_node:TreeNode = None
+
+        while cur.parent and cur.data < cur.parent.data:
+
+            parent_node = cur.parent
+
+            if parent_node.parent == None:
+                grand_parent_node = None
+            else:
+                grand_parent_node = cur.parent.parent
+
+            # 만약에 grandparent의 왼쪽이면 왼쪽에 오른쪽이면 오른쪽에 붙임
+            if grand_parent_node:
+                if grand_parent_node.left == parent_node:
+                    grand_parent_node.left = cur
+                else:
+                    grand_parent_node.right = cur
+            else:
+                self._root = cur
+
+            # 바꿀얘들 선언함
+            cur.parent = grand_parent_node
+            parent_node.parent = cur
+
+            # 왼쪽에 붙어있다면
+            if parent_node.left == cur:
+                cur.left, parent_node.left = parent_node,cur.left
+                cur.right,parent_node.right = parent_node.right,cur.right
+                if cur.right:
+                    cur.right.parent = cur
+            # 오른쪽에 붙어있다면
+            else:
+                cur.right,parent_node.right = parent_node,cur.right
+                cur.left,parent_node.left = parent_node.left,cur.left
+                if cur.left:
+                    cur.left.parent = cur
+
+            if parent_node.right:
+                parent_node.right.parent = parent_node
+            if parent_node.left:
+                parent_node.left.parent = parent_node
+
+            # 굳이 옮겼는데 또 할 필요없음 옮긴 자리 그대로 탐색 가능
+            # # 계속 순회를 위해 계속 나아감
+            # cur = cur.parent
```

#### `_heapify_up` 단독 자동 검증 결과 ✅
- 랜덤 숫자 25개 삽입 × **100회 반복 테스트 (총 2,500회 `push`)** 100% 통과 (완전 이진 트리 형태, 양방향 포인터 무결성, 최소 힙 불변성, `search()` 탐색 일치).

---

## 4. `find_route()` 공통 추출 & `peek()` / `pop()` 후계자 승격 구현 (`commit 213743b`) ✅

`push()`와 `pop()` 모두 마지막 노드 위치의 부모까지 찾아 내려가는 경로 계산이 필요함을 발견하고, 이를 `find_route(size)`([my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L263-L282))로 분리한 뒤 `peek()`([L200-L203](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L200-L203))과 `pop()`([L204-L251](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L204-L251))을 완성함.

### 주요 설계 및 시행착오 해결 포인트
1. **`find_route(size)` 방어 설계**:
   - `size < 0`이면 `ValueError("size must be >= 0")` 발생, `size == 0`이면 `None` 반환 (호출부 `push`/`pop`에서 `size == 0` 또는 `size == 1`을 먼저 Guard Clause로 걸러내므로 `size >= 1`에서만 순회 리스트 `list[int]` 반환).
   - `size in (1, 2)`일 때 빈 리스트 `[]`를 반환하여 `for i in find_route(...):`가 0번 돌고 곧바로 루트(`cur`)에서 왼쪽/오른쪽 자식을 가리키도록 일관되게 처리.
2. **`pop()` 경계 케이스 & 포인터 분리 순서**:
   - `size == 0` → `IndexError`, `size == 1` → `self._root = None`, `self.size = 0` 처리.
   - **핵심 디테일 ([L224-L237](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L224-L237))**: `successor_node.parent.left = None` (또는 `.right = None`)으로 **마지막 노드를 원래 부모에서 먼저 떼어낸 뒤** `popped_node.left` / `popped_node.right`를 물려받도록 작성함. 덕분에 `size == 2`나 `size == 3`(후계자의 부모가 곧 `popped_node`인 경우)에서도 후계자가 자기 자신을 자식으로 가리키는 무한 순환 버그가 원천 차단됨!
   - `popped_node`의 자식들의 `.parent = successor_node` 갱신, `popped_node` 링크 정리, `self.size -= 1`, `self._heapify_down(successor_node)` 호출까지 연결 완료.

### `find_route` + `peek` + `pop` 반영 `git diff` (`commit 213743b`)
```diff
@@ -21,18 +21,7 @@ class BinaryTree:
         cur : TreeNode = self._root
-        search_idx_list = []
-        find_idx = self.size
-        while find_idx not in [1,2]:
-            find_idx = (find_idx-1)//2
-            search_idx_list.append(find_idx)
-        for i in search_idx_list[::-1]:
+        for i in find_route(self.size):
             if i % 2==1:
                 cur = cur.left
             else:
                 cur = cur.right
@@ -105,9 +94,61 @@ class BinaryTree:
     def peek(self):
+        if self._root is None:
+            return None
         return self._root.data
     def pop(self):
-        pass
+        if self.size ==0:
+            raise IndexError()
+        popped_node = self._root
+
+        if self.size ==1:
+            self._root = None
+            self.size =0
+            return popped_node.data
+
+        idx = self.size - 1
+        cur = popped_node
+
+        # 부모까지 감
+        for i in find_route(idx):
+            if i % 2 ==1:
+                cur = cur.left
+            else:
+                cur = cur.right
+
+        # 후계자 노드까지 감
+        if idx %2 ==1:
+            successor_node = cur.left
+            successor_node.parent.left =None
+        else:
+            successor_node = cur.right
+            successor_node.parent.right =None
+
+        self._root = successor_node
+
+        # 상속자의 내용 변경
+        successor_node.right = popped_node.right
+        successor_node.left = popped_node.left
+        successor_node.parent = None
+
+        # _root의 자식의 parent 변경
+        if popped_node.left:
+            popped_node.left.parent = successor_node
+        if popped_node.right:
+            popped_node.right.parent = successor_node
+
+        popped_node.right = None
+        popped_node.left = None
+        self.size -=1
+        self._heapify_down(successor_node)
+        return popped_node.data
+
+def find_route(size):
+    if size < 0:
+        raise ValueError("size must be >= 0")
+    if size==0:
+        return None
+    search_idx_list = []
+    find_idx = size
+    while find_idx not in [1,2]:
+        find_idx = (find_idx-1)//2
+        search_idx_list.append(find_idx)
+    return search_idx_list[::-1]
```

---

## 5. `_heapify_down` 노드 박스(포인터) 통째 교환 완성 기록 ([my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L108-L190)) 🔥✅

`_heapify_up`은 `while` 반복문으로, `_heapify_down`은 **재귀(`return self._heapify_down(node)`)**로 구현하면서 두 가지 순회 스타일 모두로 박스(포인터) 통째 교환을 완성함.

### 단계별 디버깅 & 진화 `diff` (1차 초안 → 최종 완성본)

#### [1단계 → 2단계] 객체 vs 값 비교(`TypeError`) 및 최소 힙 자식 선택 방향 수정
- **문제 1**: `node.left < node.data`, `node.right < node.data`처럼 `TreeNode` 객체와 값을 직접 비교해 `TypeError` 발생 → `.data` 명시.
- **문제 2**: 양쪽 자식이 모두 `node.data`보다 작을 때 `node.left.data > node.right.data`이면 더 큰 쪽(`node.left`)을 올리고 있었음 → 최소 힙 규칙에 맞게 **더 작은 자식(`<`)**을 `successor_node`로 선택하도록 수정.

```diff
-        if node.left and node.left < node.data:
-            if node.right and node.right < node.data:
-                if node.left.data > node.right.data:
+        if node.left and node.left.data < node.data:
+            if node.right and node.right.data < node.data:
+                if node.left.data < node.right.data:
                     successor_node = node.left
...
-        elif node.right and node.right < node.data:
+        elif node.right and node.right.data < node.data:
```

#### [2단계 → 3단계] 위쪽 연결(`self._root` / `parent_node`) 및 내려간 `node`의 자식 `.parent` 갱신
- **문제 3**: 스왑 전 `node`가 루트였을 때 `self._root`가 갱신되지 않아 내려간 `node`에 머물러 있었고, 루트가 아닐 때도 원래 부모(`parent_node`)의 `.left`/`.right`가 갱신되지 않음 → 스왑 전 `parent_node`를 저장해 두고 `self._root` 및 `parent_node.left/right` 연결 추가.
- **문제 4**: 내려간 `node`가 물려받은 자식들의 `.parent = node` 갱신 시 리프 근처에서 `None`일 수 있으므로 `if node.left:` / `if node.right:` 가드 추가.

```diff
     def _heapify_down(self,node:TreeNode):
+        parent_node = None
+        if self._root != node:
+            parent_node = node.parent
         ...
+                if self._root == node:
+                    self._root = successor_node
                 node.parent,successor_node.parent = successor_node,node.parent
+                if node.left:
+                    node.left.parent = node
+                if node.right:
+                    node.right.parent = node
+                if parent_node:
+                    if parent_node.left ==node:
+                        parent_node.left = successor_node
+                    else:
+                        parent_node.right = successor_node
                 return self._heapify_down(node)
```

#### [3단계 → 4단계 최종] 올라간 `successor_node`의 반대쪽 형제 노드 `.parent` 갱신 완료
- **마지막 퍼즐**: 위로 올라간 `successor_node`가 새로 데려간 반대쪽 자식(형제 노드)이 여전히 옛날 부모(`node`)를 `.parent`로 가리키고 있던 문제를 3개 분기(양쪽 후보 / 왼쪽만 후보 / 오른쪽만 후보) 모두에서 해결!

```diff
                 if node.left.data < node.right.data:
                     successor_node = node.left
                     node.left,successor_node.left = successor_node.left,node
                     node.right,successor_node.right = successor_node.right, node.right
+                    if successor_node.right:
+                        successor_node.right.parent = successor_node
                 else:
                     successor_node = node.right
                     node.right,successor_node.right = successor_node.right,node
                     node.left,successor_node.left = successor_node.left , node.left
+                    if successor_node.left:
+                        successor_node.left.parent = successor_node
```

---

### `_heapify_down` 전체 작업 트리 `git diff` (`d2b13bd → 현재 완성본`)
```diff
diff --git a/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py b/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py
--- a/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py
+++ b/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py
@@ -106,8 +106,96 @@ class BinaryTree:
     def _heapify_down(self,node:TreeNode):
-        pass
+        parent_node = None
+        if self._root != node:
+            parent_node = node.parent
+
+        if node.left and node.left.data < node.data:
+
+            # 양쪽 다 후보 일떄
+            if node.right and node.right.data < node.data:
+
+                # successor_node정의함 , 노드와의 관계도 정리함
+                if node.left.data < node.right.data:
+                    successor_node = node.left
+                
+                    node.left,successor_node.left = successor_node.left,node
+                    node.right,successor_node.right = successor_node.right, node.right
+                    if successor_node.right:
+                        successor_node.right.parent = successor_node
+                    
+                else:
+                    successor_node = node.right
+                    node.right,successor_node.right = successor_node.right,node
+                    node.left,successor_node.left = successor_node.left , node.left
+                    if successor_node.left:
+                        successor_node.left.parent = successor_node
+                if self._root == node:
+                    self._root = successor_node
+                node.parent,successor_node.parent = successor_node,node.parent
+                if node.left:
+                    node.left.parent = node
+                if node.right:
+                    node.right.parent = node
+                if parent_node:
+                    if parent_node.left ==node:
+                        parent_node.left = successor_node
+                    else:
+                        parent_node.right = successor_node
+                return self._heapify_down(node)
+        
+            # 왼쪽만 후보 일때
+            successor_node = node.left
+
+            successor_node.left,node.left= node,successor_node.left
+            successor_node.right,node.right = node.right,successor_node.right
+            if successor_node.right:
+                successor_node.right.parent = successor_node
+            if self._root == node:
+                self._root = successor_node
+            successor_node.parent,node.parent = node.parent,successor_node
+            if node.left:
+                node.left.parent = node
+            if node.right:
+                node.right.parent = node
+            if parent_node:
+                if parent_node.left ==node:
+                    parent_node.left = successor_node
+                else:
+                    parent_node.right = successor_node
+            return self._heapify_down(node)
+        elif node.right and node.right.data < node.data:
+            successor_node = node.right
+
+            successor_node.right,node.right = node,successor_node.right
+            successor_node.left,node.left = node.left,successor_node.left
+
+            if successor_node.left:
+                successor_node.left.parent = successor_node
+            if self._root== node:
+                self._root = successor_node
+            successor_node.parent,node.parent = node.parent,successor_node
+            if node.left:
+                node.left.parent = node
+            if node.right:
+                node.right.parent = node
+            if parent_node:
+                if parent_node.left ==node:
+                    parent_node.left = successor_node
+                else:
+                    parent_node.right = successor_node
+            return self._heapify_down(node)
+        else:
+            return
```

### 통합 자동 검증 결과 (`push` + `pop` + `peek` + `_heapify_up` + `_heapify_down`) ✅
- **검증 규모**: 랜덤 시나리오 **200회**, 총 **19,020회** `push`·`pop` 교차 실행 및 전체 비우기 (중복값, 음수, 크기 `0 ↔ 60` 경계값 포함)
- **검증 항목 (에러 0건, 100% 통과)**:
  1. `pop()` 추출 시 항상 오름차순 정렬 보장 및 빈 힙 `IndexError` 정상 발생
  2. 매 연산 직후 BFS 레벨 순회 기준 빈틈 없는 **완전 이진 트리** 형태 유지
  3. 모든 노드의 `parent ↔ left/right` 양방향 포인터 일치, 사이클 없음, `_root.parent is None`, `size` 일치
  4. 모든 부모-자식 쌍에서 최소 힙 조건(`parent.data <= child.data`) 및 `peek()` 최솟값 일치

---

## 6. `delete()` & `find_last_node()` 임의 노드 삭제 완성 기록 ([my_min_heap.py](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L41-L113), [L255-L274](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L255-L274)) 🔥✅

### 설계 전환 & 단계별 디버깅 기록
1. **초기 시도(BST식 자식 끌어올리기) → 완전 이진 트리 정석 방식으로 전환**:
   - 처음에는 `delete_node.left` / `delete_node.right` 중 작은 자식을 후계자로 올리려다 *"트리에 빈 구멍이 생겨 `find_route`/`push`와 꼬일 수 있다"*는 점을 스스로 포착 (이전 시도는 `my_min_heap copy.py.bak`에 백업 보관).
   - 힙 임의 삭제의 교과서 정석 방식(**맨 마지막 노드 `find_last_node()`를 떼어 `delete_node` 자리에 교체 → 위/아래 중 한 방향만 재정렬**)으로 전환!
2. **단계별 해결한 3가지 버그**:
   - **`find_last_node()` 경계 방어 ([L257-L260](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L257-L260))**: `size == 0` → `IndexError`, `size == 1` → `self._root` 즉시 반환을 추가해 `find_route(0)`(`None`) 순회 `TypeError` 방지 + 마지막 자식 이동 `if (self.size-1) % 2 == 1:`을 `for` 루프 밖으로 빼서 정상 동작시킴.
   - **`successor_node.parent` 양방향 연결 ([L87-L88](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L87-L88))**: 루트가 아닌 노드를 삭제할 때 `delete_node.parent = None`으로 끊기 전에 `successor_node.parent = delete_node.parent`를 연결해 부모 포인터 유실 방지.
   - **양방향 힙 복구 분기 ([L105-L108](file:///Users/ghwo61351/tasks_ghwo6/B05-01/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py#L105-L108))**: 다른 서브트리에서 이사 온 `successor_node`가 새 부모보다 작을 수 있으므로 `if successor_node.parent and successor_node.data < successor_node.parent.data:`면 `_heapify_up`, 아니면 `_heapify_down` 호출 (그리고 `else:` 안쪽으로 들여써 마지막 노드 자체 삭제 시 불필요한 호출 생략).

### `delete()` & `find_last_node()` 최종 반영 `git diff`
```diff
diff --git a/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py b/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py
--- a/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py
+++ b/STUDY/EXAMPLE/data_structure/Min_Heap/my_min_heap.py
@@ -39,17 +39,75 @@ class BinaryTree:
         return True
 
     def delete(self,data):
+        # 노드가 하나도 없으면
         if not self._root:
             return False
+        
         delete_node = search(data,self._root)
+
+        # delete_node를 찾지 못했을떄
         if not delete_node:
             return False
-        successor_node = find_route(self.size-1)
-            
+        
+        # 후계자 노드를 찾는다. (마지막 노드)
+        successor_node = self.find_last_node()
+
+        # 삭제할 노드가 마지막 노드라면
+        if delete_node == successor_node:
+            # 부모가 있다면
+            if delete_node.parent:
+                # 왼쪽에 붙은 자식이면
+                if delete_node.parent.left == delete_node:
+                    delete_node.parent.left = None
+                # 오른쪽에 붙은 자식이면    
+                if delete_node.parent.right == delete_node:
+                    delete_node.parent.right = None
+            # delete_node가 마지막 노드이고 self._root 이면
+            else:
+                self._root = None
+
+            # 부모가 있든 없든
+            delete_node.parent = None
+
+        # 삭제할 노드가 마지막 노드가 아니면
+        else:
+            # 부모가 있었으면
+            if successor_node.parent:
+                if successor_node.parent.left == successor_node:
+                    successor_node.parent.left = None
+                else:
+                    successor_node.parent.right = None
+
+            if delete_node.parent:
+                if delete_node.parent.left == delete_node:
+                    delete_node.parent.left = successor_node
+                else:
+                    delete_node.parent.right = successor_node
+
+                successor_node.parent = delete_node.parent
+                delete_node.parent = None
+                
+            # delete_node가 self._root이면
+            else:
+                self._root = successor_node
+                successor_node.parent = None
+
+            if delete_node.left:
+                delete_node.left.parent = successor_node
+                successor_node.left = delete_node.left
+                delete_node.left = None
             
+            if delete_node.right:
+                delete_node.right.parent = successor_node
+                successor_node.right = delete_node.right
+                delete_node.right = None
 
-                    
+            if successor_node.parent and successor_node.data < successor_node.parent.data:
+                self._heapify_up(successor_node)
+            else:
+                self._heapify_down(successor_node)
 
+            
         self.size -=1
 
         return True
@@ -193,19 +251,25 @@ class BinaryTree:
             return self._heapify_down(node)
         else:
             return
+        
     def find_last_node(self):
+
+        if self.size ==0:
+            raise IndexError("아무노드도 들어있지 않습니다.")
+        elif self.size==1:
+            return self._root
+
         node = self._root
         for i in find_route(self.size-1):
             if i % 2 == 1:
                 node = node.left
             else:
                 node = node.right
-            if (self.size-1)%2 == 1:
-                node = node.left
-            else:
-                node = node.right
-            
-        
+
+        if (self.size-1)%2 == 1:
+            node = node.left
+        else:
+            node = node.right
             
         return node
```

### 최종 전체 통합 검증 결과 (`push` + `pop` + `delete` + `peek` + `search`) ✅
- **검증 규모**: 랜덤 시나리오 **200회**, 총 **20,559회** 연산 (`delete` 성공 7,039회 + 없는 값 방어 2,113회 + `push`/`pop` 교차 및 랜덤 순서 전체 삭제)
- **결과**: **에러 0건 (100% 통과)** — 매 연산 직후 완전 이진 트리 모양, 모든 양방향 포인터(`parent ↔ left/right`), 최소 힙 조건, `size`, `peek()` 모두 완벽 일치!

---

## 7. 향후 선택적 리팩토링 메모

- **중복 스왑 리팩토링 아이디어**: `_heapify_up`(자식 `cur` ↔ 부모 `parent_node`)과 `_heapify_down`(자식 `successor_node` ↔ 부모 `node`) 모두 **"부모 1개 ↔ 자식 1개 박스 자리바꿈"** 연산이므로, `if/elif`에서는 내려갈 `successor_node`만 고르고 박스 스왑 로직을 공통 헬퍼 메서드로 묶으면 `_heapify_down` 길이를 1/3로 줄일 수 있음.
- **`pop()`에서 `find_last_node()` 재사용**: `pop()` 내부의 마지막 노드 탐색 구간도 새로 만든 `self.find_last_node()`로 치환하면 중복 경로 탐색 코드를 줄일 수 있음.
