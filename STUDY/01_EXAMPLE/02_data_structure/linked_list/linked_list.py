from node import Node

# 삽입 :        append / insert             (1 , 0)
# 삭제 :        delete / remove             (0 , 0)
# 탐색 및 출력 :  find  /  display          (0,0)

class linkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        # print(f"{data}를 추가합니다.")
        if self.head == None:
            self.head == Node(data)
        else:
            cur : Node = self.head

            # while cur != None & cur.next != None 으로 할까 햇지만
            # 이미 head가 None일경우에는 제거를 했으니 cur.next == None을 해도 되지 않을까?

            while cur.next != None:
                cur = cur.next
            cur.next = Node(data)
    def insert(self,index,data):
        ind = 0
        if self.head ==None:
            if index ==0:
                pass    # index insert(0,data) 추가하기
            else:
                print(f"아직 {self.find_length()}밖에 없어요.")

    # insert구현하다가 print문의 출력용으로 쓸려고 구현함 insert if self.head == None; if index ==0 else (...) 이 부분에서 필요함
    def find_length(self):
        if self.head == None:
            return 0
        else:
            cur : Node = self.head
            cur_length = 0
            while cur.next !=None:
                cur = cur.next
                cur_length+=1
            return cur_length
    def print_linkedList(self):
        print("print_linkedList를 시작합니다.")
        if self.head == None:
            print('출력 내용이 없습니다.')
            return
        cur : Node = self.head

        cur_index = 0       # head를 index 0으로 두기로 함
        print("head를 출력합니다.")
        # depth가 안쪽으로 들어가는게 불편하기에 return으로 head == None일 경우는 제외함
        print(f"{cur.data} <-- HEAD")

        while cur != None:
            cur_index += 1
            cur : Node = cur.next
            print(f"{cur.data} -- {cur_index}")

        print("print_linkedList를 종료합니다.")

if __name__ == "__main__":
    
    ll = linkedList()

    ll.append("강아지")
    ll.append("고양이")

    ll.print_linkedList()