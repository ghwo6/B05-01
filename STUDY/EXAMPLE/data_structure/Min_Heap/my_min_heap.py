# 일단 알고있는 지식으로 짜보도로 함

class TreeNode:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
        self.parent = None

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
        heapify_up(push_node)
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
        

# change by_node.data
# def heapify_up(node:TreeNode):

#     cur = node
#     while cur.parent and cur.data < cur.parent.data:

#         cur.data , cur.parent.data = cur.parent.data , cur.data
#         cur = cur.parent
    
# changed by box_change
def heapify_up(node:TreeNode):

    cur = node
    while cur.parent and cur.data < cur.parent.data:

        pass
    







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