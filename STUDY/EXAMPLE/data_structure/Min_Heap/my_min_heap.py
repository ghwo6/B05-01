# 일단 알고있는 지식으로 짜보도로 함

class TreeNode:
    def __init__(self,data):
        self.data = data
        self.left : TreeNode | None = None
        self.right : TreeNode | None = None
        self.parent : TreeNode | None= None

class BinaryTree:
    def __init__(self):
        self._root = None
        self.size = 0

    def push(self,data):
        push_node = TreeNode(data)
        if self._root is None:
            self._root = push_node
            self.size =1
            return True
        
        cur : TreeNode = self._root

        search_idx_list = []
        find_idx = self.size

        # (10) -> 4, 1
        while find_idx not in [1,2]:
            find_idx = (find_idx-1)//2
            search_idx_list.append(find_idx)

        # 이제 부모를 순서대로 조회가 가능하다. root인 0은 제외한다.
        # 사실 cur = self._root 한 시점에서 0에 위치했다.

        for i in search_idx_list[::-1]:
            if i % 2==1:
                cur = cur.left
            else:
                cur = cur.right

        # % 2 했을때 1이면 왼쪽
        if self.size % 2 == 1:
            cur.left = push_node
        else:
            cur.right = push_node

        push_node.parent = cur
        self.size +=1
        self._heapify_up(push_node)
        return True

    def delete(self,data):
        if not self._root:
            return False
        cur = self._root
        delete_node = search(data,cur)
        if not delete_node:
            return False
        else:
            return True

    # changed by box_change
    def _heapify_up(self,node:TreeNode):

        cur = node
        parent_node :TreeNode= None
        grand_parent_node:TreeNode = None

        while cur.parent and cur.data < cur.parent.data:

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
    def peek(self):
        return self._root.data
    def pop(self):
        pass

# change by_node.data
# def heapify_up(node:TreeNode):

#     cur = node
#     while cur.parent and cur.data < cur.parent.data:

#         cur.data , cur.parent.data = cur.parent.data , cur.data
#         cur = cur.parent
    
    







def search(data,node:TreeNode):
    if node is None:
        return None
    if node.data == data:
        return node
    if node.data < data:
        return search(data,node.left) or search(data,node.right)
    return None


if __name__ =="__main__":
    pass