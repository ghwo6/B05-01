from ..linked_list.my_double_linked_list import DoubleLinkedList

class Queue:
    def __init__(self):
        self.ddl =DoubleLinkedList()

    def enqueue(self,data):
        self.ddl.append(data)

    def dequeue(self):

        self.ddl.pop_front()

    def peek(self):
        if self.size() == 0:
            raise IndexError()
        return self.ddl.head.data

    def is_empty(self):
        if self.size() == 0:
            return True
        return False


    def rear(self):
        if self.size() == 0:
            raise IndexError()
        return self.ddl.tail.data

    def clear(self):
        if self.ddl.head is None:
            return
        while not self.is_empty():
            self.ddl.pop_front()
        return

    
    def __str__(self):
        if self.size() ==0:
            # return None
            # AI가 추천함 __str__에서는 무조건 문자열을 반환해야한다고함
            return "[]"

        # return self.ddl.__str__()
        # AI 추천 : 깔끔하다는 이유
        return str(self.ddl)

    def size(self):
        return self.ddl.size

    def __len__(self):
        return self.ddl.size
    