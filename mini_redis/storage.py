from .my_hash_map import HashMap
from .my_min_heap import BinaryTree,TreeNode
from .my_dll import DoubleLinkedList,Node
from .erorr_print import *
class MiniRedis:

    def __init__(self):
        self.hashmap = HashMap()
        self.lru = DoubleLinkedList()
        self.ttl = BinaryTree()

        # 메모리 사이즈
        self.mem_size = 0

        # 설정한 메모리 사이즈
        self.max_memory_limit = 0
        

    def usage_of_mem(self):
        return self.max_memory_limit
    def set_max_memory(self,max_memory:int):
        self.max_memory_limit = max_memory
    def set(self,key,value):
        ...
    def get(self,va)

# (AI)확인해보니 utf-8로 변환한 크기를 기준으로 해야할것 같다.
def data_size(key:str,value:str) -> int:
    """key와 value값의 utf-8 바이트 수 합을 반환한다."""
    return len(key.encode()) + len(value.encode())

