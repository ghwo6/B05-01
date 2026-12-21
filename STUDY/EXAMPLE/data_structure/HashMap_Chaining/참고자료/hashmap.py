# 구글 검색 AI
class _Node:
    def __init__(self, key, value, next_node=None):
        self.key = key
        self.value = value
        self.next = next_node


class HashMapChaining:

    # __init__,_hash,_resize,put,get,remove,__contains__,__len__

    def __init__(self, capacity: int = 8, load_factor: float = 0.75):
        self.capacity = max(1, capacity)
        self.load_factor = load_factor
        self.size = 0
        self.buckets: list[_Node | None] = [None] * self.capacity

    def _hash(self, key) -> int:
        # 음수/양수 및 문자열·튜플 등 해시 가능 키 지원
        return hash(key) % self.capacity

    def _resize(self, new_capacity: int) -> None:
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = [None] * self.capacity
        self.size = 0

        for head in old_buckets:
            cur = head
            while cur is not None:
                self.put(cur.key, cur.value)
                cur = cur.next

        # 분석과정
        # 버킷을 old_buckets로 옮김
        # 크기를 새로 지정하는 크기로 변견
        # 버킷들을 새로운 크기의 리스트로 초기화함
        # Hashmap의 size 필드를 0으로 초기화함

        # while은 get과 put을 일단 보고 해석하도록함

        # (get, put 이해 후)
        # self.bucket : list[Node]
        #                   각 Node들은 안에서 연결리스트를 취함
        # 버킷을 늘려서 새로운 버킷에 대한 해시를 취해 key와 value를 다시 넣음

        # 분석 내용
        '''
        늘려진 길이에 
        '''



    def put(self, key, value) -> None:
        idx = self._hash(key)
        cur = self.buckets[idx]

        # 만약에 cur안에 같은 키가 있다면
        while cur is not None:
            if cur.key == key:
                cur.value = value
                return
            cur = cur.next

        # 새 노드를 체인 맨 앞에 삽입 (미리 작성됨)
        self.buckets[idx] = _Node(key, value, self.buckets[idx])
        self.size += 1

        if self.size / self.capacity > self.load_factor:
            self._resize(self.capacity * 2)

    # 분석 과정
    # 해시 함수에 key를 넣어 idx를 구함
    # idx번쨰에 있는 버킷을 봄(cur)

    # while
    # cur에 대한 key를 보고 찾는 key가 아니면 cur.next로 이동함
    # 아니면 다음으로 넘어감

    # 새 노드를 버킷에 넣음 ---------------------------------------------> 생각의 흐름
    # size필드를 1늘림

    # 만약에 size / 크기 가 로드팩터(ex) 0.75)보다 크다면 self.capacity를 2배 늘려서 resize함 

    # 분석 내용
    # key와 value를 버킷에 넣는다.
    # 넣고 난 이후에 버킷의 양이 작다면(?) 버킷 사이즈를 늘린다. ------------------------> 생각의흐름

    def get(self, key, default=None):
        idx = self._hash(key)
        cur = self.buckets[idx]


        # cur가 None이 아니면
        while cur is not None:
            # cur에 키가 일치하면
            if cur.key == key:
                # value를 반환함
                return cur.value
            # key가 일치하지 않으면 next로 넘어감
            cur = cur.next
            # 표준값을 반환함(?)          --------------> default에 지정된 값을 가져옴 기본값 : None
        return default
    
    # 분석 과정
        # key를 해시로 변환하여 idx를 구함
        # idx에 위치한 버킷을 cur로 가져옴
        # 일치하는 키가 있으면 그에 대한 value를 반환함
        # 없으면 defalut를 반환함
    # 분석 내용
        # 해시값으로 변환하여 변환된 버킷을 까봄
        # key가 있으면 value반환 , 없으면 default반환


    def remove(self, key) -> bool:
        idx = self._hash(key)
        cur = self.buckets[idx]
        prev = None

        # cur가 None이 아니면
        while cur is not None:
            # cur.key가 key와 일치하면
            if cur.key == key:
                # 이전이 None이면
                if prev is None:
                    # cur.next를 idx번쨰의 버킷의 첫번쨰에 넣음
                    self.buckets[idx] = cur.next
                # prev이 None이 아니면
                else:
                    # 이전노드의 다음을 지금의 다음으로 연결함
                    prev.next = cur.next
                    # 사이즈 하나 줄임
                self.size -= 1
                # 지웠음을 나타내는 값을 내보내나봄             (추측)
                return True
            # cur.key != key 일떄
            # 일치하지 않으면 다음으로 넘어가는 로직            (추측)
            # cur을 prev로 저장함
            prev = cur
            # cur을 cur.next로 넘어감
            cur = cur.next
        # 없으면 False
        return False
    # 분석 내용
    '''
    'remove()'
    key를 해시로 변환해 idx를 구함
    idx를 인덱스로 갖는 버킷을 cur로 가져옴
    prev라는 것을 선언함
    while을 거치며 키에 해당하는 찾아
    지웠으면 True
    지우지 못했으며 False를 반환함
    '''
    # 분석 과정
    '''
    위와 동일

    키를 해시로 변환
    버킷을 탐험 노드를 순회, 해당 노드는 지우지 않으나 노드상으로는 연결되지 않도록 반환함              -->  (생각의이음)
    '''
    # 생각의 이음

    def __contains__(self, key) -> bool:
        return self.get(key, _SENTINEL := object()) is not _SENTINEL

    def __len__(self) -> int:
        return self.size

# 분석 내용
'''
해시함수를 통해 지정된 버킷에 key를 관리함
해당 버킷에서 key와 value을 가져오거나 저장함

'''

# 생각의 흐름
'''
get -> Redis에서는 이중연결리스트를 사용
get -> 버킷의 크기가 작다고 작성했는데 이가 모호함
        혹시 해시충돌을 방지하기 위해서 이러한 로직이 작동하는것일까?

remove -> 지우는 함수인데 연결리스트상에 안보이는것뿐이지 메모리상에서 지우는 과정이 아닌것으로 보인다. 레디스에서도 마찬가지일까? 구글 검색 AI의 빠른 생성의 한계일까?
resize 로직 이해 아직 못함 self.size와 관계는 있으나 단순히 데이터의 수를 의미하는데 put하면 1증가 remove하면 1감소
결국에는 자료 구조에 데이터의 개수만을 의미하는지
버킷에 들어가는 데이터와 비둘기집의 논리를 생각하며 고민됨

AI와의 질문함 --> /AI_DOC/help/2026-12-18_1415_해시맵_체이닝_코드분석_궁금증_및_보충정리_질문.md

'''

# init에 로드팩터(loadfactor)와 capacity(크기). 버켓을 리스트로 받는 형식으로 사용하였다.
# 우리의 REDIS를 구현하기 위해서는 이를 이중연결리스트로 구현하면 되는가?
# 해시 함수가 있어서 key를 넣으면 키에 대한 해시값을구함
# 해시값을 가지고 capaticy로 나머지 연산하여 idx를 구함
# idx를 가지고 지정된 버킷에 내용을 저장 또는 