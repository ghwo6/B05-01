# import argparse
from sys import stdin,stdout
import signal
import storage

# readline을 사용하면 input() 을 쓸떄 전에 입력한 명령어를 빠르게 입력할 수 있다고 함
# import readline

import shlex

exit_flag = False

# zsh에서 ctrl + z입력시 백그라운드로 돌아가서 막아둠
if hasattr(signal,"SIGTSTP"):
    signal.signal(signal.SIGTSTP,signal.SIG_IGN)

def repl():
    """REPL 형식으로 입력하는 명령어에 따라 동작을 수행합니다."""

    while not exit_flag:
        u_input = f_read()
        f_eval(u_input)

def f_read(user_input=None):
    """유저가 입력하는 명령어를 입력받고 이를 리스트의 형태로 받환하여줌"""

    global exit_flag

    # user_input = shlex.split(stdin.readline().strip("\n"))
    if user_input == None:
        stdout.write("MINI_REDIS > ")

        # sydout.flush()를 사용해야 'MINI_REDIS > '가 출력된 환경에서 입력을 받을수 있다.
        stdout.flush()

        user_input = stdin.readline()

        print(f"user_input = {user_input}")

        if not user_input:
            print("\n","EOF감지됨")
            exit_flag = True
            return []
        
        # user_input = input("mini-redis> ")

        try:
            user_input = shlex.split(user_input)

        # set a "1 과 같이 괄호를 않닫으면 에러를 발생한다.
        except ValueError:
            print("값을 잘못 입력하셨습니다.")
            return []
    return user_input

def f_eval(u_input_list):
    """유저가 입력한 명령어를 해석하고 이를 수행합니다."""
    # 함수 밖에 있는 exit_flag를 쓰기 위해 사용함
    global exit_flag

    if len(u_input_list) == 0:
        return
    
    if len(u_input_list) > 0:
        u_input_list = [s.lower() for s in u_input_list]

        func = u_input_list[0]

        print(f"func = {func}")
        print(u_input_list)


    if func in ["quit","exit"]:
        exit_flag = True
        return
    
    elif func == "set":
        ...
    elif func == "get":
        ...
    elif func == "del":
        ...
    elif func == "exists":
        ...
    elif func == "dbsize":
        ...
    elif func == "keys":
        ...
    elif func == "config":
        config(u_input_list)
    elif func == "info":
        ...
    elif func == "expire":
        ...
    elif func == "ttl":
        ...


def config(user_input_list:list[str]):
    if len(user_input_list) == 4:
        if user_input_list[1] == "set" and user_input_list[2]=="maxmemory":
            max_memory :str= user_input_list[3]
            if max_memory.isdigit():
                storage.set_max_memory(max_memory)
                return
            else:
                stdout.write("(error) ERR value is not an integer or out of range")
                stdout.flush()

    ...

if __name__ == "__main__":
    config(["config","set","maxmemory", "abc"])
    config(["config","set","maxmemory", "11"])