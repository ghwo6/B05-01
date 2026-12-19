from ..linked_list.double_linked_list import DoubleLinkedList

class Queue:
    def __init__(self):
        self.data =DoubleLinkedList()

    def enqueue(self,data):
        self.data.append(data)

    def dequeue(self):
        self.data.delete(data)
    