# 참고 내용은 가장 하단에 작성함

class Node():
    def __init__(self,key=None,value=None):
        self.key = key
        self.value = value
        self.next = None

class HashMap:
    def __init__(self,capacity = 8,loadfactor = 0.75):
        self.front = None

# 1: 해시맵 : 구글에서 블로그에 해시맵에 대한 내용을 참고했다. : https://velog.io/@bis0417/HashMap-%EA%B0%9C%EB%B3%84-%EC%B2%B4%EC%9D%B4%EB%8B%9D-%EB%B0%A9%EC%8B%9D
# 2: 해시맵 : 해시맵에 대한 내용은 /AI_DOC/help/2026-12-18_1138_이중연결리스트_해시맵_최소힙_핵심개념_총정리_질문.md 를 참고하였다.
# 3. 구글 해시맵 참고 : 구글에서 검색해보니 내장된 gemini가 자동으로 hashmap을 구현해주더라 -> /STUDY/01_EXAMPLE/02_data_structure/HashMap_Chaining/참고자료/hashmap.py
# 4. 백준 해시함수 참고 : https://acmicpc.net/problem/15829 #제목 : Hashing

# 1에서 참고한 블로그에서는 python의 내장된 colletion을 그대로 쓰길래 3의 방법을 참고해봄
# 로드 팩터와 캐패시터를 HashMap에 던더 init에 넣어두더라
# 해시맵에 쓰는 해시함수도 구현해야할것같다. -> 이는 최근에 본


## /STUDY/01_EXAMPLE/02_data_structure/HashMap_Chaining/참고자료/hashmap.py 참고