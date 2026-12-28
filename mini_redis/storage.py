from .my_hash_map import HashMap
from .my_min_heap import BinaryTree,TreeNode
from .my_dll import DoubleLinkedList,Node
from .erorr_print import *
from time import monotonic
class MiniRedis:

    def __init__(self):
        self.hashmap = HashMap()

        self.lru : DoubleLinkedList = DoubleLinkedList()
        self.lru_map :HashMap = HashMap()

        self.ttl = BinaryTree()

        # 메모리 사이즈
        self.mem_size = 0

        # 설정한 메모리 사이즈
        self.max_memory_limit = 0

    def check_ttl(self):
        """제한시간을 넘겨 ttl과 최소힙의 규칙에 따라 삭제한다."""
        now = monotonic()

        # (expire_at,key) 로 나열된다.
        while self.ttl._root and self.ttl.peek()[0] < now:
            key = self.ttl.pop()[1]
            value = self.hashmap.get(key)
            self.lru.delete(key)
            self.lru_map.remove(key)
            self.hashmap.remove(key)
            self.mem_size -= data_size(key,value)
        return

    def usage_of_mem(self):
        return self.mem_size
    def set_max_memory(self,max_memory:int):
        self.max_memory_limit = max_memory
    def set(self,key,value):
        self.check_ttl()
        p_value = self.hashmap.get(key)
        if p_value is not None:
            self.mem_size += data_size_gap(value,p_value)
        else:
            self.mem_size += data_size(key,value)

        self.hashmap.put(key,value)
        if p_value is not None:
            lru_node = self.lru_map.get(key)

            self.lru.move_to_front(lru_node)
        else:
            lru_node = self.lru.insert_front(key,value)
            self.lru_map.put(key,lru_node)
        

        

    def get(self,key):
        self.check_ttl()
        value = self.hashmap.get(key)
        lru_node = self.lru_map.get(key)
        if lru_node:
            self.lru.move_to_front(lru_node)
            return value
        else:
            return None
    def delete(self,key):
        self.check_ttl()
        value = self.hashmap.get(key)
        if value is None:
            return False
        lru_node = self.lru_map.get(key)
        self.lru.remove_node(lru_node)
        self.lru_map.remove(key)
        self.hashmap.remove(key)
        self.mem_size -=data_size(key,value)
        return True

    def exists(self,key):
        self.check_ttl()
        return self.hashmap.contains(key)

    def dbsize(self):
        self.check_ttl()
        return self.hashmap.size()
    def keys(self):
        self.check_ttl()
        return self.hashmap.keys()

# (AI)확인해보니 utf-8로 변환한 크기를 기준으로 해야할것 같다.
def data_size(key:str,value:str) -> int:
    """key와 value값의 utf-8 바이트 수 합을 반환한다."""
    return len(key.encode()) + len(value.encode())

def data_size_gap(new_value:str,pre_value:str) -> int:
    """value1과 value2의 값의 차이를 가져옵니다."""
    return len(new_value.encode())-len(pre_value.encode())

