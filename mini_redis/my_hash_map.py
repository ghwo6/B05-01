from .my_dll import DoubleLinkedList,Node

class HashMap:
    """직접 설계한 다항 롤링 해시와 이중 연결 리스트 체이닝 기반 해시맵 (로드 팩터 0.75 초과 시 2배 확장)."""
    def __init__(self):
        self.capacity = 8
        # self.buckets : list[DoubleLinkedList] = [DoubleLinkedList()] * self.capacity
        self.buckets : list[DoubleLinkedList] = [DoubleLinkedList() for _ in range(self.capacity)]
        self.load_factor : float = 0.75
        self._size = 0

    def _hash(self,key:str):
        """문자열의 UTF-8 바이트에 다항 롤링 해시(31)를 적용해 버킷 인덱스를 계산한다. (시간 복잡도: O(L), L=키 길이)"""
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
        """키-값을 삽입하거나 기존 값을 덮어쓰며, 적재율 0.75 초과 시 2배 리사이징한다. (평균 시간 복잡도: O(1))"""

        index = self._hash(key)
        bucket = self.buckets[index]

        node : Node = bucket.search(key)
        if node:
            bucket.move_to_front(node)
            node.set(key,value)
            return
        else:
            bucket.insert_front(key,value)
            self._size +=1

            if self._size > self.capacity * self.load_factor:
                self.size_up()
            return
    def get(self,key:str) -> str | None:
        """찾으려는 key에 대한 value값을 반환한다. (평균 시간 복잡도: O(1))"""

        index = self._hash(key)
        bucket :DoubleLinkedList= self.buckets[index]

        node : Node = bucket.search(key)
        if node:
            # 노드는 tuple로 key, value
            return node.get()
        else:
            return None
    def remove(self,key)->bool:
        """키에 해당하는 항목을 삭제하고 성공 여부를 반환한다. (평균 시간 복잡도: O(1))"""
        if self._size ==0:
            return False
        
        index = self._hash(key)
        bucket :DoubleLinkedList= self.buckets[index]

        success:bool = bucket.delete(key)
        if success:
            self._size -=1
            return True
        else:
            return False
        # 성공과 실패에 대해 어떻게 출력해야하는지 모름

    def contains(self,key)->bool:
        """키의 존재 여부를 반환한다. (평균 시간 복잡도: O(1))"""
        index = self._hash(key)
        bucket : DoubleLinkedList = self.buckets[index]
        if bucket.search(key):
            return True
        else:
            return False
    def size(self):
        """현재 저장된 전체 키 개수를 반환한다. (시간 복잡도: O(1))"""
        return self._size
    def keys(self)-> list[str]:
        """저장된 모든 키를 리스트로 반환한다. (시간 복잡도: O(N + C), N=키 수, C=버킷 수)"""
        if self._size ==0:
            return []
        key_list = []
        for b in self.buckets:
            cur :Node= b.head
            while cur != None:
                key_list.append(cur.data[0])
                cur = cur.next
        return key_list
    
    def size_up(self):
        """버킷 용량을 2배로 확장하고 모든 기존 항목을 새 용량 기준으로 재해싱(Rehashing)한다. (시간 복잡도: O(N))"""
        self.capacity *=2
        k_v_list = []

        for b in self.buckets:
            if b.head:
                cur = b.head
                while cur and cur.data:
                    if len(cur.data) ==2 :
                        k_v_list.append((cur.data[0],cur.data[1]))
                    self._size -= 1
                    cur = cur.next
        # self._size = 0
        self.buckets = [DoubleLinkedList() for _ in range(self.capacity)]

        for li in k_v_list:
            self.put(li[0],li[1])
        return