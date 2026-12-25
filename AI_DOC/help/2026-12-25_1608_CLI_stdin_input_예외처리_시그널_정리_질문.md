# CLI 입력(`stdin` vs `input`) · 단축키 시그널(`Ctrl+C/D/Z`) · 예외 처리 총정리

- **질문 일시**: 2026-12-25 16:08
- **질문 내용**: CLI REPL에서 `stdin.readline()`과 `input()` 차이, 프롬프트 출력, `Ctrl+C`/`Ctrl+D`/`Ctrl+Z` 처리, 스택 트레이스 방지, `ValueError` 재귀 대신 루프 처리 등 같이 얘기한 내용을 md 형태로 정리해줘.

---

## 답변

## 1. 프롬프트 출력: `stdout.write` + `stdin.readline()` vs `input()`

### 왜 `stdout.write("mini-redis> ")`만 쓰면 프롬프트가 안 보일까?
- 표준 출력(`sys.stdout`)은 성능을 위해 **줄바꿈(`\n`)이 나올 때까지 버퍼에 임시로 모아두는(Line Buffering)** 성질이 있습니다.
- 따라서 `stdout.write("mini-redis> ")` 뒤에 줄바꿈이 없다면 **`stdout.flush()`**를 호출해 버퍼를 강제로 비워주어야 입력 대기 전에 프롬프트가 화면에 나타납니다.

### 두 방식 비교

| 구분 | `input("mini-redis> ")` | `stdout.write()` + `stdin.readline()` |
| :--- | :--- | :--- |
| **프롬프트 출력** | 괄호 안 문자열을 **자동으로 출력 + flush** | `stdout.write(...)` 후 **`stdout.flush()` 직접 호출 필요** |
| **방향키 / 히스토리** | `import readline`과 함께 쓰면 **자동 지원** | 방향키 입력 시 깨진 제어 문자(`^[[D`) 출력 |
| **줄 끝 개행(`\n`)** | 자동으로 제거된 문자열 반환 | 끝에 `"\n"`이 붙어서 반환됨 (빈 엔터 = `"\n"`) |
| **중복 주의** | 한 함수 안에 `stdin.readline()`과 `input()`을 같이 쓰면 입력을 **2번** 받게 되므로 하나만 선택해야 함 | 동일 |

---

## 2. 터미널 단축키(`Ctrl+C`, `Ctrl+D`, `Ctrl+Z`) 동작 원리

| 단축키 | 정체 | `input()` 사용 시 | `stdin.readline()` 사용 시 |
| :---: | :--- | :--- | :--- |
| **`Ctrl+C`** | 인터럽트 시그널 (`SIGINT`) | **`KeyboardInterrupt`** 예외 발생 | **`KeyboardInterrupt`** 예외 발생 |
| **`Ctrl+D`** | 입력 끝 (EOF) | **`EOFError`** 예외 자동 발생 | 예외 없음 → **완전 빈 문자열 `""`** 반환 *(그냥 엔터는 `"\n"`)* |
| **`Ctrl+Z`** | OS 일시 정지 시그널 (`SIGTSTP`) | 파이썬 예외가 아님 (`try/except`로 못 잡음) | 동일 |

### `stdin.readline()`에서 `Ctrl+D`(EOF)를 놓치면 생기는 일
- `if not user_input:`으로 EOF를 감지했더라도, **`print("EOF감지됨")`만 찍고 `raise EOFError()`나 종료 플래그(`exit_flag = True`) 처리를 하지 않으면** 그대로 아래로 흘러내려가 `while` 루프가 끝나지 않고 무한 반복됩니다.

### `Ctrl+Z` 막기 (`signal` 모듈)
`Ctrl+Z`는 macOS/Linux OS가 프로세스를 백그라운드로 멈추는 `SIGTSTP` 시그널이므로, 표준 `signal` 모듈로 무시(`SIG_IGN`) 등록을 해야 막을 수 있습니다.

```python
import signal

# macOS/Linux(POSIX) 전용 시그널이므로 hasattr로 OS 호환성 방어
if hasattr(signal, "SIGTSTP"):
    signal.signal(signal.SIGTSTP, signal.SIG_IGN)
```
*(참고: 이미 `Ctrl+Z`로 터미널에서 `suspended` 상태가 되었다면 터미널에 `fg`로 복귀하거나 `kill %1`로 종료할 수 있습니다.)*

---

## 3. 스택 트레이스(Traceback)가 뜨는 원리와 막는 방법

### 핵심 원리
- 파이썬에서 스택 트레이스는 **"발생한 예외가 어떤 `except`에도 잡히지 않고 프로그램 맨 바깥까지 흘러나갔을 때"**만 출력됩니다.
- 따라서 `f_read()` 안에서 `raise EOFError()`를 직접 던지더라도, 바깥쪽(`__main__.py` 또는 `repl()`)에 `except EOFError:`가 기다리고 있어 **잡은 뒤 다시 `raise`하지 않고 정상 종료하면 스택 트레이스는 절대 뜨지 않습니다.**

### 자주 실수하는 2가지 함정
1. **예외 이름 착각**: `Ctrl+C`는 `InterruptedError`가 아니라 **`KeyboardInterrupt`**입니다.
2. **실행 진입점(`__main__.py` vs `cli.py`) 불일치**:
   - `python3.12 -m mini_redis`로 실행하면 `cli.py`의 `if __name__ == "__main__":` 블록은 실행되지 않고 **`__main__.py`가 실행**됩니다.
   - 따라서 `KeyboardInterrupt` / `EOFError` 처리는 `__main__.py`에 정확히 맞춰 두거나, **`repl()` 함수 자체 안**에 두어 어디서 실행하든 동일하게 동작하도록 통일하는 것이 안전합니다.

---

## 4. 종료할 예외 vs 계속 실행할 예외의 위치 분리

REPL에서는 예외를 **성격에 따라 잡는 위치**를 분리해야 합니다.

| 예외 성격 | 예시 | 잡아야 할 위치 | 처리 방법 |
| :--- | :--- | :--- | :--- |
| **프로그램을 종료할 예외** | `KeyboardInterrupt`, `EOFError` | `while` 루프 **바깥** (`__main__.py` 또는 `repl()` 외부) | 안내 문구 출력 후 루프 탈출 / 종료 |
| **에러만 찍고 계속 실행할 예외** | `shlex.split()`의 `ValueError` (닫히지 않은 따옴표) | `while` 루프 **안쪽** (`f_read()` 내부) | 에러 메시지 출력 후 **빈 리스트 `[]` 반환** |

### 왜 `return f_read()` 재귀 대신 `return []`가 나을까?
- 이미 `repl()`에 `while not exit_flag:` 루프가 돌고 있고, `f_eval()` 첫 줄에서 빈 리스트(`len(u_input_list) == 0`)를 무시하도록 되어 있습니다.
- `ValueError` 시 `return f_read()`로 자기 자신을 재귀 호출하면, 잘못된 입력이 누적될수록 호출 스택이 쌓여(최악의 경우 `RecursionError`) 비효율적입니다.
- 대신 **`return []`**를 돌려주면 스택이 전혀 쌓이지 않고 `repl()`의 `while` 루프가 자연스럽게 다음 프롬프트를 띄워줍니다.
