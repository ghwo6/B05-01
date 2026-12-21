from my_node import Node

# 삽입 :        append / insert             (1 , 1)
# 삭제 :        delete / remove             (0 , 0)
# 탐색 및 출력 :  find  /  display          (1,1)

class linkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        print(f"{data}를 추가합니다.")
        if self.head == None:
            # self.head == Node(data)           # <--- ??????
            self.head = Node(data)
        else:
            cur : Node = self.head

                # while cur != None & cur.next != None 으로 할까 햇지만
                # 이미 head가 None일경우에는 제거를 했으니 cur.next == None을 해도 되지 않을까?
            while cur.next != None:
                cur = cur.next
            cur.next = Node(data)
            print(f"cur.next 에 {data}를 추가합니다.")

    def insert(self,index,data):
        ind = 0
        if index < 0:
            return

        # 음수 인덱스 제외함
        
        # head == None일떄 insert
        if self.head ==None:
            # 0 = head에 추가할때
            if index ==0:
                self.append(data)    # index insert(0,data) 추가하기
            # head 이외에 저장할때
            else:
                print(f"아직 {self.find_length()}밖에 없어요.")

        # head != None 일때
        else:
            insert_node = Node(data)
            prev_node = None
            current_node = self.head
            next_node = None
            # 넣을 인덱스가 0일떄
            if index == 0:
                next_node = self.head
                self.head = insert_node
                insert_node.next = next_node

            # 넣을 인덱스가 있을때 while
            else:
                while index > ind and current_node.next != None:
                    prev_node = current_node
                    current_node = current_node.next
                    ind +=1

                # insert할 index에 도달 했을떄
                if index == ind:
                    prev_node.next = insert_node
                    insert_node.next = current_node

                # (AI) 맨 끝 바로 다음 칸에 넣고자 할때 -> 로직을 추가해 elif로 변경함
                elif index == ind + 1:
                    current_node.next = insert_node

                # insert할 index에 도달하지 못했을때
                else:
                    pass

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
            return cur_length + 1
        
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

        while cur.next != None:
            cur_index += 1
            cur : Node | None = cur.next
            print(f"{cur.data} -- {cur_index}")

        print("print_linkedList를 종료합니다.")
    def find(self,data):
        if self.head == None:
            return False
        else:
            cur = self.head
            while cur.next != None and cur.data != data:
                cur = cur.next
            if cur.data == data:
                return True
            
            # return 은 제외 되었으니   # self.head ==None or (self.head != None and cur.data == data)
            return False
    def remove(self,data):
        if self.head == None:
            return
        if self.head.data == data:
            # AI 도움으로 해결
            # del self.head
            # return도 뺴먹음
            self.head.data = None
            self.head= self.head.next
            return
        prev_node : Node | None
        cur = self.head
        while cur.next != None and cur.data != data:
            prev_node = cur
            cur = cur.next

        if cur.data == data:
            prev_node.next = cur.next
            del(cur)
        

if __name__ == "__main__":
    
    ll = linkedList()

    ll.append("강아지")
    ll.append("고양이")
    ll.append("고양이2")
    ll.append("고양이3")
    ll.insert(0,"insert_head")
    ll.insert(1,"insert_1")
    ll.insert(2,"insert_2")
    ll.print_linkedList()
    print(ll.find_length())