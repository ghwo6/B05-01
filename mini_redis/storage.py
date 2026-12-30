from .my_hash_map import HashMap
from .my_min_heap import BinaryTree,TreeNode
from .my_dll import DoubleLinkedList,Node
from .erorr_print import *
from math import ceil
from time import monotonic

class MiniRedis:
    """직접 구현한 HashMap, DoubleLinkedList, BinaryTree(최소 힙)를 조합한 Mini Redis 저장소 엔진."""

    def __init__(self):
        self.hashmap = HashMap()

        self.lru : DoubleLinkedList = DoubleLinkedList()
        self.lru_map :HashMap = HashMap()

        self.ttl = BinaryTree()

        # 메모리 사이즈
        self.mem_size = 0

        # 설정한 메모리 사이즈
        self.max_memory_limit = 0

        self.evicted_keys = 0

    def check_ttl(self):
        """만료 시각이 지난 키들을 최소 힙에서 꺼내 삭제한다. (만료 키 1개당 O(log M))"""
        now = monotonic()

        # (expire_at,key) 로 나열된다.
        while self.ttl._root and self.ttl.peek()[0] <= now:
            key = self.ttl.pop()[1]

            # 이미 무효화되었거나 삭제되었으면 넘어간다.
            if key is None:
                continue
            value = self.hashmap.get(key)
            if value is None:
                continue
            lru_node = self.lru_map.get(key)
            self.lru.remove_node(lru_node)
            self.lru_map.remove(key)
            self.hashmap.remove(key)
            self.mem_size -= data_size(key,value)
        return

    def _clear_ttl(self, key: str):
        """힙에 남아 있는 기존 TTL 노드를 무효화(Lazy Deletion)한다."""
        old_ttl = self.ttl.find(key)
        if old_ttl:
            old_ttl.data = None

    def get_ttl(self, key: str) -> int:
        """키의 남은 만료 시간(초)을 반환한다. (키 없음: -2, 만료 미설정: -1, 시간 복잡도: O(M))"""
        self.check_ttl()
        if not self.hashmap.contains(key):
            return -2
        node = self.ttl.find(key)
        if node is None:
            return -1
        return max(0, ceil(node.expire_at - monotonic()))

    def expire(self,key:str,seconds:int):
        """키에 초 단위 만료 시간(TTL)을 설정하거나 갱신한다. (신규 삽입 O(log M), 갱신 탐색 O(M))"""
        self.check_ttl()

        if not self.hashmap.contains(key):
            return False
        
        if seconds <= 0:
            if self.delete(key):
                return True
        else:
            expire_at = monotonic() + seconds
            node = self.ttl.find(key)
            if node:

                if node.expire_at < expire_at:
                    node.expire_at = expire_at
                    self.ttl._heapify_down(node)
                else:
                    node.expire_at = expire_at
                    self.ttl._heapify_up(node)

            else:
                self.ttl.push(key,expire_at)
            return True
            
    def usage_of_mem(self):
        """만료된 키를 먼저 정리한 뒤 현재 사용 중인 메모리 바이트(used_memory)를 반환한다. (O(1))"""
        self.check_ttl()
        return self.mem_size
    
    def set_max_memory(self,max_memory:int):
        """최대 메모리 상한(maxmemory, 0=무제한)을 설정하고 초과 시 LRU 퇴거를 수행한다."""
        if self.max_memory_limit >0 and max_memory>0:
            while max_memory < self.mem_size:
                self.lru_delete()

        self.max_memory_limit = max_memory

        return

    def set(self,key,value):
        """키-값을 저장하고 LRU 최신 위치로 갱신하며, maxmemory 초과 시 O(1) LRU 퇴거를 수행한다. (평균 O(1))"""
        self.check_ttl()

        if self.max_memory_limit > 0 and self.max_memory_limit < data_size(key,value):
            return False
        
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

        self._clear_ttl(key)

        while self.max_memory_limit > 0 and self.mem_size > self.max_memory_limit:
            self.lru_delete()
        return True

    def get(self,key):
        """키의 값을 조회하고 성공 시 LRU 맨 앞으로 이동시킨다. (평균 O(1))"""
        self.check_ttl()
        value = self.hashmap.get(key)
        lru_node = self.lru_map.get(key)
        if lru_node:
            self.lru.move_to_front(lru_node)
            return value
        else:
            return None
        
    def delete(self,key):
        """데이터 해시맵, LRU 리스트, TTL에서 키를 모두 삭제하고 메모리를 차감한다. (평균 O(1))"""
        self.check_ttl()
        value = self.hashmap.get(key)
        if value is None:
            return False
        lru_node = self.lru_map.get(key)
        self.lru.remove_node(lru_node)
        self.lru_map.remove(key)
        self.hashmap.remove(key)
        self._clear_ttl(key)
        self.mem_size -=data_size(key,value)
        return True

    def exists(self,key):
        """키가 존재하는지 확인한다. (평균 O(1))"""
        self.check_ttl()
        return self.hashmap.contains(key)

    def dbsize(self):
        """현재 유효한 전체 키 개수를 반환한다. (O(1))"""
        self.check_ttl()
        return self.hashmap.size()
    
    def keys(self):
        """현재 유효한 모든 키 목록을 반환한다. (O(N))"""
        self.check_ttl()
        return self.hashmap.keys()
    
    def lru_delete(self):
        """가장 오래 사용되지 않은(LRU tail) 키 1개를 O(1)로 제거하고 evicted_keys를 증가시킨다. (평균 O(1))"""
        lru_node = self.lru.remove_back()
        key = lru_node.data[0]
        value = self.hashmap.get(key)
        self.lru_map.remove(key)
        self.hashmap.remove(key)
        self._clear_ttl(key)

        self.mem_size -= data_size(key,value)

        self.evicted_keys +=1
        return

# (AI)확인해보니 utf-8로 변환한 크기를 기준으로 해야할것 같다.
def data_size(key:str,value:str) -> int:
    """key와 value값의 utf-8 바이트 수 합을 반환한다."""
    return len(key.encode()) + len(value.encode())

def data_size_gap(new_value:str,pre_value:str) -> int:
    """value1과 value2의 값의 차이를 가져옵니다."""
    return len(new_value.encode())-len(pre_value.encode())

