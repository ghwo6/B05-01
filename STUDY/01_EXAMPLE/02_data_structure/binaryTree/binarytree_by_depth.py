
class TreeNode:
    def __init__(self,data):
        self.data = data
        self.leftchild = None
        self.rightchild = None

class BinaryTree:
    def __init__(self):
        self.root = None

        # AI와 대화하면서 size로할지 depth로 할지 고민해봤음

        # self.size = 0
        # self.depth = 0

    # 성공하면 True
    # 실패하면 False
    def append(self,data):
        # root가 없을때
        if self.root is None:
            self.root = TreeNode(data)

            # self.size = 1
            # self.depth = 1

            return True
        # 루트가 있을때
        cur = self.root
        cur.depth = 1
        # 왼쪽 오른쪽 없으면 왼쪽
        # 왼쪽 있으면 오른쪽
        # 왼쪽 오른쪽 있으면 왼쪽 노드 순회 -> 오른쪽 노드 순회

        if cur.leftchild is None:
            cur.leftchild = TreeNode(data)
            return True
        
        if cur.rightchild is None:
            cur.rightchild = TreeNode(data)
            return True

        # leftchild & rightchild가 None이 아니면
        cur = cur.leftchild




if __name__ =="__main__":
    bt = BinaryTree()

    for i in range(0,11):
        bt.append(i)