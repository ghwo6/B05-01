# B05-01 MoSCoW + Parking Lot 작업 보드

> **운영 규칙**
> 1. **작업 중**: 곁가지 생각이나 미루고 싶은 항목이 떠오르면 분류 고민 없이 맨 아래 **Parking Lot**에 한 줄만 적고 5초 안에 원래 작업으로 복귀한다.
> 2. **하루 마무리 (3분)**: `Parking Lot` 항목을 `Must / Should / Could / Won't`로 옮기거나 삭제한다.
> 3. **철칙**: `Doing`은 최대 1~2개만 두고, **`Must`가 100% 끝나기 전에는 `Could`에 손대지 않는다.**

---

## 🔥 Doing (지금 집중 중 — 최대 1~2개)
- [ ] 

---

## 🔴 Must (필수 과제 — 완료 전까지 Could 보류)
- [ ] 이중 연결 리스트 직접 구현 (`prev`, `next`, `data` / 모든 주요 연산 `O(1)`)
- [ ] 해시맵 직접 구현 (직접 해시 함수 + 체이닝 + 로드 팩터 `0.75` 초과 시 2배 리사이징)
- [ ] 최소 힙 직접 구현 (`push`, `pop`, `peek`, `size`, `_heapify_up`, `_heapify_down`)
- [ ] String 기본 명령어 6종 (`SET`, `GET`, `DEL`, `EXISTS`, `DBSIZE`, `KEYS`) + `O(1)` LRU 연동
- [ ] 메모리 관리 (`CONFIG SET maxmemory`, `INFO memory`, UTF-8 `used_memory`, LRU 자동 제거 + OOM 에러)
- [ ] 힙 기반 TTL 관리 (`EXPIRE`, `TTL`, 만료 자동 정리 및 엣지 케이스 4종)
- [ ] CLI REPL (`mini-redis> `, `exit`/`quit`, 따옴표 파싱, 표준 에러 4종)

---

## 🟠 Should (필수 직후 품질·검증 챙기기)
- [ ] PDF 8절 실행 예시 및 에러 예시 시나리오 100% 재현 확인
- [ ] 엣지 케이스 단위 테스트 작성 (`unittest` + `FakeClock`)
- [ ] AST 스크립트로 `dict`, `set`, `collections`, `heapq` 미사용 최종 감사
- [ ] 각 자료구조 독립 모듈 분리 및 핵심 클래스·함수 docstring 정리

---

## 🟡 Could (여유 있을 때 — 보너스 과제 & 심화)
- [ ] 보너스 1: 동적 배열 직접 구현 (`capacity * 2` 확장) 및 적용
- [ ] 보너스 2: 스택/큐/덱 개념 조사 및 `STACK_QUEUE_DEQUE.md` 작성
- [ ] 보너스 3: 이진 트리 및 전위/중위/후위/레벨 순회 구현
- [ ] 보너스 4: 이진 탐색 트리(BST) 삽입/탐색/삭제/중위 순회 구현
- [ ] 보너스 5: `PUBLISH` / `SUBSCRIBE` 채널 메시징 구현
- [ ] `shlex` 대신 직접 상태 머신 토크나이저 작성해보기

---

## ⚪ Won't (이번 과제 범위 제외 — 욕심 방지선)
- 네트워크 소켓 통신 (오직 CLI REPL만 구현)
- 데이터 영속성 (RDB/AOF 파일 저장)
- Redis 복잡 자료형 (`List`, `Set`, `Sorted Set`)
- 멀티스레딩 / 락(Lock) 동시성 처리

---

## 🅿️ Parking Lot (작업 중 떠오른 잡생각·미룰 것 임시 보관함)
- [ ] 

---

## ✅ Done (완료)
- [x] `.gitignore` 점검 및 GitHub SSH 첫 푸시
- [x] `todolist/todolists.md` 전체 실행 체크리스트 작성
- [x] Python 3.12 주요 모듈(`time`, `sys`, `unittest`, `REPL`, `shlex`) 가이드 확보
