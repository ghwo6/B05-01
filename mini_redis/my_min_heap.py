# 일단 알고있는 지식으로 짜보도로 함
from time import monotonic
class TreeNode:
    """최소 힙(완전 이진 트리)을 구성하는 노드 (키 data와 만료 시각 expire_at 보관)."""
    def __init__(self,data,expire_time:float):
        self.data = data
        self.expire_at = expire_time
        self.left : TreeNode | None = None
        self.right : TreeNode | None = None
        self.parent : TreeNode | None= None

class BinaryTree:
    """TTL 만료 시각(expire_at)이 가장 빠른 키를 루트에 유지하는 포인터 기반 최소 힙(Min-Heap)."""
    def __init__(self):
        self._root = None
        self._size = 0

    def push(self,data,expire_t):
        """완전 이진 트리의 마지막 위치에 새 노드를 추가하고 _heapify_up으로 정렬한다. (시간 복잡도: O(log N))"""
        push_node = TreeNode(data,expire_t)
        if self._root is None:
            self._root = push_node
            self._size =1
            return True
        
        cur : TreeNode = self._root

        for i in find_route(self._size):
            if i % 2==1:
                cur = cur.left
            else:
                cur = cur.right

        # % 2 했을때 1이면 왼쪽
        if self._size % 2 == 1:
            cur.left = push_node
        else:
            cur.right = push_node

        push_node.parent = cur
        self._size +=1
        self._heapify_up(push_node)
        return True
    
    # delete 안쓰기로함
    # def delete(self,key):
    #     # 노드가 하나도 없으면
    #     if not self._root:
    #         return False
        
    #     delete_node = search(key,self._root)

    #     # delete_node를 찾지 못했을떄
    #     if not delete_node:
    #         return False
        
    #     # 후계자 노드를 찾는다. (마지막 노드)
    #     successor_node = self.find_last_node()

    #     # 삭제할 노드가 마지막 노드라면
    #     if delete_node == successor_node:
    #         # 부모가 있다면
    #         if delete_node.parent:
    #             # 왼쪽에 붙은 자식이면
    #             if delete_node.parent.left == delete_node:
    #                 delete_node.parent.left = None
    #             # 오른쪽에 붙은 자식이면    
    #             if delete_node.parent.right == delete_node:
    #                 delete_node.parent.right = None
    #         # delete_node가 마지막 노드이고 self._root 이면
    #         else:
    #             self._root = None

    #         # 부모가 있든 없든
    #         delete_node.parent = None

    #     # 삭제할 노드가 마지막 노드가 아니면
    #     else:
    #         # 부모가 있었으면
    #         if successor_node.parent:
    #             if successor_node.parent.left == successor_node:
    #                 successor_node.parent.left = None
    #             else:
    #                 successor_node.parent.right = None

    #         if delete_node.parent:
    #             if delete_node.parent.left == delete_node:
    #                 delete_node.parent.left = successor_node
    #             else:
    #                 delete_node.parent.right = successor_node

    #             successor_node.parent = delete_node.parent
    #             delete_node.parent = None
                
    #         # delete_node가 self._root이면
    #         else:
    #             self._root = successor_node
    #             successor_node.parent = None

    #         if delete_node.left:
    #             delete_node.left.parent = successor_node
    #             successor_node.left = delete_node.left
    #             delete_node.left = None
            
    #         if delete_node.right:
    #             delete_node.right.parent = successor_node
    #             successor_node.right = delete_node.right
    #             delete_node.right = None

    #         if successor_node.parent and successor_node.expire_at < successor_node.parent.expire_at:
    #             self._heapify_up(successor_node)
    #         else:
    #             self._heapify_down(successor_node)

            
    #     self._size -=1

    #     return True
    
    # expire time 적용
    # changed by box_change
    def _heapify_up(self,node:TreeNode):
        """부모 노드보다 expire_at이 작으면 위로 교환하며 최소 힙 불변성을 복구한다. (시간 복잡도: O(log N))"""

        cur = node
        parent_node :TreeNode= None
        grand_parent_node:TreeNode = None

        while cur.parent and cur.expire_at < cur.parent.expire_at:

            parent_node = cur.parent

            if parent_node.parent == None:
                grand_parent_node = None
            else:
                grand_parent_node = cur.parent.parent

            # if parent가 self._root이면 grand_parent_node = None으로 해둠
            # parent_node, grand_parent_node 구함


            # 만약에 grandparent의 왼쪽이면 왼쪽에 오른쪽이면 오른쪽에 붙임
            if grand_parent_node:
                if grand_parent_node.left == parent_node:
                    grand_parent_node.left = cur
                else:
                    grand_parent_node.right = cur
            else:
                self._root = cur

            # 바꿀얘들 선언함
            cur.parent = grand_parent_node
            parent_node.parent = cur

            # 왼쪽에 붙어있다면
            if parent_node.left == cur:
                cur.left, parent_node.left = parent_node,cur.left
                cur.right,parent_node.right = parent_node.right,cur.right
                if cur.right:
                    cur.right.parent = cur
            # 오른쪽에 붙어있다면
            else:
                cur.right,parent_node.right = parent_node,cur.right
                cur.left,parent_node.left = parent_node.left,cur.left
                if cur.left:
                    cur.left.parent = cur


            if parent_node.right:
                parent_node.right.parent = parent_node
            if parent_node.left:
                parent_node.left.parent = parent_node


            # 굳이 옮겼는데 또 할 필요없음 옮긴 자리 그대로 탐색 가능
            # # 계속 순회를 위해 계속 나아감
            # cur = cur.parent
       
    def _heapify_down(self,node:TreeNode):
        """두 자식 중 더 작은 expire_at을 가진 자식과 아래로 교환하며 최소 힙 불변성을 복구한다. (시간 복잡도: O(log N))"""
        parent_node = None
        if self._root != node:
            parent_node = node.parent

        if node.left and node.left.expire_at < node.expire_at:

            # 양쪽 다 후보 일떄
            if node.right and node.right.expire_at < node.expire_at:

                # successor_node정의함 , 노드와의 관계도 정리함
                if node.left.expire_at < node.right.expire_at:
                    successor_node = node.left
                
                    node.left,successor_node.left = successor_node.left,node
                    node.right,successor_node.right = successor_node.right, node.right
                    if successor_node.right:
                        successor_node.right.parent = successor_node
                    
                else:
                    successor_node = node.right
                    node.right,successor_node.right = successor_node.right,node
                    node.left,successor_node.left = successor_node.left , node.left
                    if successor_node.left:
                        successor_node.left.parent = successor_node
                if self._root == node:
                    self._root = successor_node
                node.parent,successor_node.parent = successor_node,node.parent
                if node.left:
                    node.left.parent = node
                if node.right:
                    node.right.parent = node
                if parent_node:
                    if parent_node.left ==node:
                        parent_node.left = successor_node
                    else:
                        parent_node.right = successor_node
                return self._heapify_down(node)
        
            # 왼쪽만 후보 일때
            successor_node = node.left

            successor_node.left,node.left= node,successor_node.left
            successor_node.right,node.right = node.right,successor_node.right
            if successor_node.right:
                successor_node.right.parent = successor_node
            if self._root == node:
                self._root = successor_node
            successor_node.parent,node.parent = node.parent,successor_node
            if node.left:
                node.left.parent = node
            if node.right:
                node.right.parent = node
            if parent_node:
                if parent_node.left ==node:
                    parent_node.left = successor_node
                else:
                    parent_node.right = successor_node
            return self._heapify_down(node)
        elif node.right and node.right.expire_at < node.expire_at:
            successor_node = node.right

            successor_node.right,node.right = node,successor_node.right
            successor_node.left,node.left = node.left,successor_node.left

            if successor_node.left:
                successor_node.left.parent = successor_node
            if self._root== node:
                self._root = successor_node
            successor_node.parent,node.parent = node.parent,successor_node
            if node.left:
                node.left.parent = node
            if node.right:
                node.right.parent = node
            if parent_node:
                if parent_node.left ==node:
                    parent_node.left = successor_node
                else:
                    parent_node.right = successor_node
            return self._heapify_down(node)
        else:
            return
        
    def find_last_node(self):

        if self._size ==0:
            raise IndexError("아무노드도 들어있지 않습니다.")
        elif self._size==1:
            return self._root

        node = self._root
        for i in find_route(self._size-1):
            if i % 2 == 1:
                node = node.left
            else:
                node = node.right

        if (self._size-1)%2 == 1:
            node = node.left
        else:
            node = node.right
            
        return node
        
    def peek(self):
        """가장 빨리 만료되는 루트 항목 (expire_at, key)를 제거 없이 조회한다. (시간 복잡도: O(1))"""
        if self._root is None:
            return None
        return (self._root.expire_at,self._root.data)
    
    def pop(self):
        """가장 빨리 만료되는 루트 항목을 제거해 반환하고 _heapify_down으로 재정렬한다. (시간 복잡도: O(log N))"""
        if self._size ==0:
            raise IndexError()
        popped_node = self._root

        if self._size ==1:
            self._root = None
            self._size =0

            return (popped_node.expire_at,popped_node.data)

        idx = self._size - 1
        cur = popped_node

        # 부모까지 감
        for i in find_route(idx):
            if i % 2 ==1:
                cur = cur.left
            else:
                cur = cur.right

        # 후계자 노드까지 감
        if idx %2 ==1:
            successor_node = cur.left
            successor_node.parent.left =None
        else:
            successor_node = cur.right
            successor_node.parent.right =None


        self._root = successor_node

        # 상속자의 내용 변경
        successor_node.right = popped_node.right
        successor_node.left = popped_node.left
        successor_node.parent = None

        # _root의 자식의 parent 변경
        if popped_node.left:
            popped_node.left.parent = successor_node
        if popped_node.right:
            popped_node.right.parent = successor_node


        popped_node.right = None
        popped_node.left = None
        self._size -=1
        self._heapify_down(successor_node)
        return (popped_node.expire_at,popped_node.data)
    def size(self):
        """현재 힙에 들어 있는 노드 개수를 반환한다. (시간 복잡도: O(1))"""
        return self._size
# change by_node.data
# def heapify_up(node:TreeNode):

#     cur = node
#     while cur.parent and cur.data < cur.parent.data:

#         cur.data , cur.parent.data = cur.parent.data , cur.data
#         cur = cur.parent
    def find(self, key) -> TreeNode | None:
        """힙 전체를 순회해 특정 key를 가진 노드를 반환한다. (시간 복잡도: O(N))"""
        if self._root is None:
            return None

        stack = [self._root]
        while stack:
            cur = stack.pop()
            if cur.data == key:
                return cur
            if cur.left:
                stack.append(cur.left)
            if cur.right:
                stack.append(cur.right)
        return None
    
def find_route(_size):
    # AI가 이러면 for i in find_route(): 에서 오류가 발생할수 있다고함
    # if _size <0:
    #     return 
    # if _size ==0:
    #     return
    if _size < 0:
        raise ValueError("_size must be >= 0")
    # 에러나도 무시하기로 함 (잘 방어 하자(?))
    if _size==0:
        return None
    
    search_idx_list = []
    find_idx = _size

    # (10) -> 4, 1
    while find_idx not in [1,2]:
        find_idx = (find_idx-1)//2
        search_idx_list.append(find_idx)
    return search_idx_list[::-1]


# def search(data,node:TreeNode):
#     if node is None:
#         return None
#     if node.data == data:
#         return node
#     if node.data < data:
#         return search(data,node.left) or search(data,node.right)
#     return None
