from my_dll import DoubleLinkedList,Node
from erorr_print import *
class MiniRedis:

    def __init__(self):
        self.capacity = 8
        # self.buckets : list[DoubleLinkedList] = [DoubleLinkedList()] * self.capacity
        self.buckets : list[DoubleLinkedList] = [DoubleLinkedList() for _ in range(self.capacity)]
        self.load_factor = 0.75
        self.size = 0
        self.max_memory_limit = 0

    def _hash(self,key:str):
        print(f"원본 데이터 = {key}")
        S :int= 0
        for idx , byte in enumerate(key.encode()):

            # S는
            # 1) byte ** idx 한값에다가
            # 2) ( 1)에서) idx를 곱하고
            # self.capacity 로 나눈값이다. -> 이것을 기준으로 여러 버킷중에 하나로 이동한다.

            # 값이 클거 같아서 더할때마다 나눠서 더함
            # S += (idx * (byte ** idx)) % self.capacity

            # len(글자)가 길어지면 성능의 하락이 염려된다고 해서 바꿈
            S = (S * 31 + byte) % self.capacity

            # idx = index
            # byte = int

            # byte가 int로 들어오는것을 확인함
            # print(f"idx = {idx} , byte = {byte}, type(byte) = {type(byte)}")

        return S % self.capacity

    def set(self,key:str,value:str):

        index = self._hash(key)
        bucket = self.buckets[index]

        node : Node = bucket.search(key)
        if node:
            bucket.move_to_front(node)
            node.set((key,value))
            return
        else:
            bucket.insert_front((key,value))
            return
    def get(self,key:str):
        """찾으려는 key에 대한 value값을 반환한다."""

        index = self._hash(key)
        bucket :DoubleLinkedList= self.buckets[index]

        node : Node = bucket.search(key)
        if node:
            return node.get()
        else:
            print("(nil)")

    def set_max_memory(self,memory_upper:int):  
        if not isinstance(memory_upper,int):
            print("0 이상의 자연수로 입력해주세요")

        if memory_upper < 0:
            # 개발자들에게는 필요할거 같음
            print("메모리 상한선을 잘못 입력했습니다. (자연수로 입력해주세요.)")

        elif memory_upper == 0:
            self.max_memory_limit = 0
        else:
            self.max_memory_limit = memory_upper
        return



# if __name__ == "__main__":
#     redis = MiniRedis()

#     test_line = \
#         """안녕하세요.
#         user:1
#         user:3
#         test2jk239s난"""
#     for line in test_line.split("\n"):

#         redis._hash(line.strip())
    