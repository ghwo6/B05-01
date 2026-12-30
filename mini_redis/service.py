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
    result = redis.set(input_list[1],input_list[2])
    if result:
        stdout.write(f"OK\n")
    else:
        StorageOutOfMemoryError()
    stdout.flush()

def f_get(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수작성
    value = redis.get(input_list[1])
    if value is not None:
        stdout.write(f'"{value}"\n')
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
        stdout.write("(integer) 1\n")
        stdout.flush()
        return
    else:
        stdout.write("(integer) 0\n")
        stdout.flush()


def exists(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수 작성
    found = redis.exists(input_list[1])
    if found:
        stdout.write("(integer) 1\n")
        stdout.flush()
    else:
        stdout.write("(integer) 0\n")
        stdout.flush()


def dbsize(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 1:
        argumentNumberError(command)
        return
    # 함수 작성
    data_count = redis.dbsize()
    stdout.write(f"(integer) {data_count}\n")
    stdout.flush()


def keys(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 1:
        argumentNumberError(command)
        return
    # 함수 작성
    list_of_keys = redis.keys()
    if list_of_keys == []:
        stdout.write("(empty array)\n")
        stdout.flush()
        return
    else:
        for i,key in enumerate(list_of_keys,1):
            stdout.write(f'{i}) "{key}"\n')
            stdout.flush()


def info(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    # 함수 작성
    elif input_list[1].lower() != "memory":
        unknownCommandError(command)
        return
    stdout.write(f"used_memory:{redis.usage_of_mem()}\n")
    stdout.write(f"maxmemory:{redis.max_memory_limit}\n")
    stdout.write(f"evicted_keys:{redis.evicted_keys}\n")
    stdout.flush()
    return

def expire(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 3:
        argumentNumberError(command)
        return
    try:
        seconds = int(input_list[2])
    except ValueError:
        argumentIsNotIntError()
        return

    result = redis.expire(input_list[1], seconds)
    stdout.write(f"(integer) {1 if result else 0}\n")
    stdout.flush()

def ttl(input_list:list[str]=[""]):
    command = input_list[0].upper()
    if len(input_list) != 2:
        argumentNumberError(command)
        return
    remain = redis.get_ttl(input_list[1])
    stdout.write(f"(integer) {remain}\n")
    stdout.flush()


def config(user_input_list:list[str]):
    command = user_input_list[0].upper()
    if len(user_input_list) == 4:
        if user_input_list[1].lower() == "set" and user_input_list[2].lower() == "maxmemory":
            max_memory :str= user_input_list[3]
            if max_memory.isdigit():
                max_memory = int(max_memory)
                # 0도 포함 (0 = 무제한)
                redis.set_max_memory(max_memory)
                stdout.write("OK\n")
                stdout.flush()
                return
            else:
                argumentIsNotIntError()
                return
        else:
            unknownCommandError(command)
            return
    else:
        argumentNumberError(command)
        return

    




if __name__ == "__main__":
    f_set(["set","a","1"])
    f_set(["set","a","1","2"])