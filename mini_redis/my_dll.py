

class Node:
    def __init__(self,data:tuple | None):
        self.data :tuple[str] = data
        self.next:Node | None = None
        self.prev:Node | None = None

    def get(self):
        if len(self.data) == 2:
            return self.data[1]
        else:
            ...
    def set(self,key,value):
        self.data = (key,value)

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
        self.size = 0


    def insert_front(self,key,value):
        """버킷의 DLL의 처음에 (key,value)로 저장합니다."""
        insert_node = Node((key,value))

        
        if not self.head:
            self.head = insert_node
            self.tail = insert_node 
            self.size =1
            return insert_node
        else:
            prev_head_node = self.head

            self.head = insert_node

            prev_head_node.prev = insert_node
            insert_node.next = prev_head_node
            self.size +=1
            return insert_node

            
            
    def insert_back(self,key,value):
        """버킷의 DLL의 마지막에 (key,value)로 저장합니다."""
        insert_node = Node(key,value)
        if not self.tail:
            self.head = insert_node
            self.tail = insert_node
            self.size = 1
            return insert_node
        else:
            prev_tail_node = self.tail

            prev_tail_node.next = insert_node
            insert_node.prev = prev_tail_node
            self.tail = insert_node
            self.size +=1
            return insert_node


    def remove_front(self):
        if not self.head:
            raise IndexError("버킷이 비엇습니다.")
        else:
            remove_node=self.head

            if self.tail == remove_node:
                self.head = None
                self.tail = None

                self.size =0

                return remove_node.data
            
            # 다른 node가 존재함
            self.head = remove_node.next

            remove_node.next.prev = None

            self.size -=1

            return remove_node.data

        
    def remove_back(self):
        if not self.tail:
            raise IndexError("버킷이 비었습니다")
        else:
            remove_node = self.tail

            if remove_node == self.head:
                self.head = None
                self.tail = None
                self.size = 0
                return remove_node.data
            
            self.tail=remove_node.prev
            remove_node.prev.next = None
            self.size -=1
            return remove_node
        
    def move_to_front(self,node:Node):
        if self.size ==0:
            raise IndexError("버킷이 텅 비어있음")
        elif self.size ==1:
            return
        else:
            if self.head == node:
                return

        # size >1 and self.head != node:

        prev_head_node = self.head
        prev_head_node.prev = node

        # node 주위 정렬
        if node.next:
            node.prev.next = node.next
            node.next.prev = node.prev
        else:
            self.tail = node.prev
            node.prev.next = None

        self.head = node

        node.prev = None
        node.next = prev_head_node

        return

    def search(self,key):
        if self.head is None:
            return
        cur = self.head

        while cur.data[0] != key and cur.next is not None:
            cur= cur.next

        if cur.data[0] == key:
            return cur
        else:
            return
    def delete(self,key):
        delete_node = self.search(key)
        if not delete_node:
            return False
        
        prev_nove = delete_node.prev

        # 생각해 보니 아래 3줄을 그 아래 1줄로 바꿔도 됨 어차피 None이면 None 입력될것임

        # if delete_node.next:
        #     next_node = delete_node.next
        # next_node = delete_node.next if delete_node.next else None

        next_node = delete_node.next
        if delete_node == self.head and delete_node == self.tail:

            self.head = None
            self.tail = None

            self.size = 0
            return True

        # 아래 4줄도 더 아래에 있는 4줄로 교체하였다.

        # if not prev_nove:
        #     self.head = next_node or None
        # if not next_node:
        #     self.tail = prev_nove or None
        
        
        # if not prev_nove:
        #     self.head = next_node
        #     next_node.prev = None
        # else:
        #     prev_nove.next = next_node

        # if not next_node:
        #     self.tail = prev_nove
        #     prev_nove.next = None
        # else:
        #     next_node.prev = prev_nove

        # 노드가 두개 이상 있음
        

        if not prev_nove:
            self.head = next_node

        if not next_node:
            self.tail = prev_nove

        if prev_nove:
            prev_nove.next = next_node

        if next_node:
            next_node.prev = prev_nove

        
        delete_node.prev = None
        delete_node.next = None

        self.size -=1

        return True


    def read(self):
        if not self.head:
            return None
        return self.head

    def __iter__(self):
        if self.head is None:
            return None
        cur = self.head

        # yield cur.data

        # while cur.next != None:
        #     cur = cur.next
        #     yield cur.data

        # (AI조언) while문으로 cur.next 이후에 yield를 쓰지 말고
        # cur is not None일 경우에 yield하자

        while cur is not None:
            yield cur.data
            cur = cur.next

    def remove_node(self,node:Node):
        if len(node.data) == 0:
            return
        return self.delete(node.data[0])