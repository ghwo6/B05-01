## shlex는 SHell LEXical analyzer
## 유닉스 쉘(sh) 문법에 맞춰 문자열을 토큰 단위로 쪼개는 어휘(lex) 분석를 수행한다는 뜻
## shlex는 보통 subprocess와 함께 사용된다.

import shlex

# 1. 따옴표를 유지하며 명령어 분리
cmd = 'python script.py --name "hello" --count 3'
print("cmd",end="")
print(shlex.split(cmd))

# ['python', 'script.py', '--name', 'hello', '--count', '3']

# 2. 외부 입력값을 안전하게 이스케이프
filename = "my file; rm -rf /"
safe_cmd = f"ls -l {shlex.quote(filename)}"
print(f"safe_cmd = {safe_cmd}")

# ls -l 'my file; rm -rf /'