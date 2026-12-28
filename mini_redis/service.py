from sys import stdout
from .storage import MiniRedis
from .erorr_print import *

redis = MiniRedis()

''' 함수 블루프린트

func : 함수
input_list -> 우리가 입력한 내용 by small letter
command -> 사용자가 이용하는 명령 (cli단에서 input_list는 통과했다고 가정하자)
N -> 우리가 필요한 문자열의 수
---
인자의 갯수가 부족한것들 입력함
다른 사항들에 대해서는 고민한바가 없어 이정도로만 작성해보았음
---

def func(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != N:
        argumentNumberError(command)
        return
    # 함수 작성


'''


def f_set(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 3:
        argumentNumberError(command)
        return
    # 함수작성
    redis.set(input_list[1],input_list[2])
    stdout.write("OK\n")
    stdout.flush()

def f_get(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수작성
    value = redis.get(input_list[1])
    if value is not None:
        stdout.write(f"{value}\n")
        stdout.flush()
        return
    else:
        stdout.write("(nil)\n")
        stdout.flush()
        return
    
    
    
def f_del(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수 작성
    is_deleted = redis.delete(input_list[1])
    if is_deleted:
        stdout.write("(integer) 1")
        stdout.flush()
        return
    else:
        stdout.write("(integer) 0")
        stdout.flush()


def exists(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수 작성
    found = redis.exists(input_list[1])
    if found:
        stdout.write("(integer) 1")
        stdout.flush()
    else:
        stdout.write("(integer) 0")
        stdout.flush()


def dbsize(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 1:
        argumentNumberError(command)
        return
    # 함수 작성

def keys(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 1:
        argumentNumberError(command)
        return
    # 함수 작성

def info(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수 작성
    elif input_list[3].lower() != "memory":
        unknownCommandError()

def expire(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 3:
        argumentNumberError(command)
        return
    # 함수 작성

def ttl(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수 작성


def config(user_input_list:list[str]):
    if len(user_input_list) == 4:
        if user_input_list[1] == "set" and user_input_list[2]=="maxmemory":
            max_memory :str= user_input_list[3]
            if max_memory.isdigit():
                max_memory = int(max_memory)
                if max_memory < 0:
                    stdout.write("메모리 상한선을 잘못 입력했습니다. (자연수로 입력해주세요.)")
                    stdout.flush()

                # 0도 포함
                redis.set_max_memory(max_memory)
                return

            else:
                argumentIsNotIntError()
                return
    else:
        argumentNumberError("config")
        return

    




if __name__ == "__main__":
    f_set(["set","a","1"])
    f_set(["set","a","1","2"])