
class TreeNode:
    def __init__(self,data):
        self.data = data
        self.leftchild = None
        self.rightchild = None

class BinaryTree:
    def __init__(self):
        self.root = None

        # AI와 대화하면서 size로할지 depth로 할지 고민해봤음
        self.size = 0

    # 성공하면 True
    # 실패하면 False
    def append(self,data):
        # root가 없을때
        if self.root is None:
            self.root = TreeNode(data)

            self.size = 1

            return True
        # 루트가 있을때
        cur = self.root
        
        self.size // 2
        # leftchild & rightchild가 None이 아니면
        cur = cur.leftchild




if __name__ =="__main__":
    bt = BinaryTree()

    for i in range(0,11):
        bt.append(i)

# 참고하면서 하자