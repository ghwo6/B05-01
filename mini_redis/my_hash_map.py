from my_dll import DoubleLinkedList,Node

class hashmap:
    def __init__(self):
        self.capacity = 8
        # self.buckets : list[DoubleLinkedList] = [DoubleLinkedList()] * self.capacity
        self.buckets : list[DoubleLinkedList] = [DoubleLinkedList() for _ in range(self.capacity)]
        self.load_factor : float = 0.75
        self.size = 0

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
