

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
    def delete(self,data):
        if self.head == None:
            print("더블링크드 리스트안에 데이터가 하나도 없습니다.")
            return False
        
        # 로직을 바꾸기전
        #     # 데이터가 하나 있을때
        # if self.head == self.tail:

        #     # head의 데이터가 지워야할 데이터일때
        #     if self.head.data == data:
        #         self.head = None
        #         self.tail = None
        #         return
            
        cur = self.head

        # 데이터가 1개 일때
        if cur.next is None:
            if cur.data == data:
                self.head = None
                self.tail = None
                # 찾으면 True 하고 연결리스트상에서 없앤다.
                return True
            # 없으면 False
            return False

        while cur.next is not None and cur.data != data:
            cur = cur.next

        # 순회 이후 찾았을떄
        if cur.data == data:

            # 만약에 head를 지울떄
            if cur == self.head:
                self.head = cur.next
                cur.next.prev = None
                return True

            # 만약에 tail을 지울때
            if cur == self.tail:
                self.tail = cur.prev
                cur.prev.next =None
                return True

            cur.prev.next = cur.next
            cur.next.prev = cur.prev
            return True

        return False

        
    def search(self,data):
        if self.head is None:
            return
        cur = self.head

        while cur.data != data and cur.next is not None:
            cur= cur.next

        if cur.data == data:
            return cur.data
        else:
            return
    def pop_front(self):
        if self.head is None:
            # 에러를 잘 몰라서 indexError를 띄우도록 함
            raise IndexError

        popped_node = self.head
        if popped_node.next is None:
            self.head = None
            self.tail = None
            return popped_node

        self.head = popped_node.next
        return popped_node
    
    def pop_tail(self):
        if self.head is None:
            raise IndexError
        
        popped_node = self.tail
        if self.head == self.tail:
            self.tail = None
            self.head = None 
            return popped_node

        self.tail = popped_node.prev
        popped_node.prev.next = None
        
    def read(self):
        if not self.head:
            return None
        return self.head