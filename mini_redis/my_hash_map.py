from .my_dll import DoubleLinkedList,Node

class HashMap:
    def __init__(self):
        self.capacity = 8
        # self.buckets : list[DoubleLinkedList] = [DoubleLinkedList()] * self.capacity
        self.buckets : list[DoubleLinkedList] = [DoubleLinkedList() for _ in range(self.capacity)]
        self.load_factor : float = 0.75
        self.size = 0

    def _hash(self,key:str):
        # print(f"원본 데이터 = {key}")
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
    
    def put(self,key:str,value:str):

        index = self._hash(key)
        bucket = self.buckets[index]

        node : Node = bucket.search(key)
        if node:
            bucket.move_to_front(node)
            node.set(key,value)
            return
        else:
            bucket.insert_front(key,value)
            self.size +=1
            return
    def get(self,key:str) -> str | None:
        """찾으려는 key에 대한 value값을 반환한다."""

        index = self._hash(key)
        bucket :DoubleLinkedList= self.buckets[index]

        node : Node = bucket.search(key)
        if node:
            # 노드는 tuple로 key, value
            return node.get()
        else:
            return None
    def remove(self,key)->bool:
        if self.size ==0:
            return False
        
        index = self._hash(key)
        bucket :DoubleLinkedList= self.buckets[index]

        success:bool = bucket.delete(key)
        if success:
            self.size -=1
            return True
        else:
            return False
        # 성공과 실패에 대해 어떻게 출력해야하는지 모름

    def contains(self,key)->bool:
        index = self._hash(key)
        bucket : DoubleLinkedList = self.buckets[index]
        if bucket.search(key):
            return True
        else:
            return False
    def size(self):
        return self.size
    def keys(self)-> list[str]:
        if self.size ==0:
            return []
        key_list = []
        for b in self.buckets:
            cur :Node= b.head
            while cur != None:
                key_list.append(cur.data[0])
                cur = cur.next
        return key_list
