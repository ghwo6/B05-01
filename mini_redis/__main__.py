from sys import argv,exit
from . import cli

if __name__ == "__main__":
    try:
        cli.repl()
    except KeyboardInterrupt:
        print()
        print("ctrl + c를 입력받았습니다.")
        exit()

    except (IOError,EOFError):
        print()
        print("긴급하게 종료합니다.")
        exit()




    # useage) sys.argv
    # print(argv[:])

    # python3.12 -m mini_redis 
    # ['/Users/ghwo61351/tasks_ghwo6/B05-01/mini_redis/__main__.py']
    
    #     ghwo61351@c6r3s8 B05-01 % python3.12 -m mini_redis 1 2 3
    # ['/Users/ghwo61351/tasks_ghwo6/B05-01/mini_redis/__main__.py', '1', '2', '3']