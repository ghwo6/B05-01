# import argparse
from sys import stdin,stdout
import signal

from . import service

# readline을 사용하면 input() 을 쓸떄 전에 입력한 명령어를 빠르게 입력할 수 있다고 함
# import readline

import shlex

exit_flag = False

# zsh에서 ctrl + z입력시 백그라운드로 돌아가서 막아둠
if hasattr(signal,"SIGTSTP"):
    signal.signal(signal.SIGTSTP,signal.SIG_IGN)

def repl():
    """REPL 형식으로 입력하는 명령어에 따라 동작을 수행합니다."""

    # Loop를 구현함
    while not exit_flag:
        u_input = f_read()
        f_eval(u_input)

def f_read(user_input=None):
    """유저가 입력하는 명령어를 입력받고 이를 리스트의 형태로 받환하여줌"""

    global exit_flag

    # user_input = shlex.split(stdin.readline().strip("\n"))
    if user_input == None:
        stdout.write("mini-redis> ")

        # stdout.flush()를 사용해야 'mini-redis> '가 출력된 환경에서 입력을 받을수 있다.
        stdout.flush()

        user_input = stdin.readline()

        # print(f"user_input = {user_input}")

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
        func = u_input_list[0].lower()

        # print(f"func = {func}")
        # print(u_input_list)


    if func in ["quit","exit"]:
        exit_flag = True
        return
    
    elif func == "set":
        service.f_set(u_input_list)
    elif func == "get":
        service.f_get(u_input_list)
    elif func == "del":
        service.f_del(u_input_list)
    elif func == "exists":
        service.exists(u_input_list)
    elif func == "dbsize":
        service.dbsize(u_input_list)
    elif func == "keys":
        service.keys(u_input_list)
    elif func == "config":
        service.config(u_input_list)
    elif func == "info":
        service.info(u_input_list)
    elif func == "expire":
        service.expire(u_input_list)
    elif func == "ttl":
        service.ttl(u_input_list)

    else:
        service.unknownCommandError(u_input_list[0])