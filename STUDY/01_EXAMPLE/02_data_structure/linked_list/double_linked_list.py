

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None

# 삽입 append, insert
# 삭제
# 조회

# print_list()
# remove
# insert_front
# insert_back
# remove_front
# remove_back
# remove_node
# move_to_front

class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self,data):

        new_node = Node(data)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
            return
        
        # if self.tail is not None
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def insert(self,index,data):
        if index < 0:
            return
        new_node = Node(data)

        if self.tail ==None:

            if index ==0:
                self.head = new_node
                self.tail = new_node
                return
            
            # insert할 자리에 data가 없으면
            # 사실 Error
            else:
                return

        # 자료가 1개 이상 있을떄 self.head != None
        
        cur : Node | None = self.head
        ind = 0

        # 탐색 과정
        while cur.next is not None and index > ind:
            cur = cur.next
            ind +=1

        # index까지 도달했을떄
        if index == ind:

            # index ==0일떄

            if cur == self.head:
                new_node.next = cur
                cur.prev = new_node
                self.head = new_node

            # index != 0 일때
            else:
                new_node.prev = cur.prev
                new_node.next = cur

                new_node.prev.next = new_node
                cur.prev = new_node

        # 마지막에 insert할 경우
        elif index == ind +1:
            cur.next = new_node
            new_node.prev = cur
            self.tail = new_node
        # 해당 인덱스만큼의 길이에 도달하지 못할때
        else:
            pass
