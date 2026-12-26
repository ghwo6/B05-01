from sys import stdout


# Error지만 출력만 함

# 알수없는 명령어
def unknownCommandError(command:str="None"):
    stdout.write(f"(error) ERR unknown command '{command}'")
    stdout.flush()
# argument의 숫자가 잘못됨
def argumentNumberError(command:str="None"):
    stdout.write(f"(error) ERR wrong number of arguments for '<{command}>' command")
    stdout.flush()

# arguement가 int가 아님
def argumentIsNotIntError():
    stdout.write(f"(error) ERR value is not an integer or out of range")
    stdout.flush()

# storage(MiniRedis)의 메모리를 벗어남
def StorageOutOfMemoryError():
    stdout.write(f"(error) OOM command not allowed when used_memory > 'maxmemory'")
    stdout.flush()
