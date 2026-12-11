# bug-fix-agent-test — Claude Agent SDK 에이전트: 버그 자동 수정

Claude Agent SDK로 **코드를 읽고 버그를 찾아 직접 고치는 에이전트**를 만들어 본 학습 기록입니다.
TypeScript 버전으로 실습했습니다.

---

## 학습 목표

- Agent SDK 설치
- `query()`로 에이전트 루프를 실행하고 메시지 스트림 처리
- `allowedTools`, `permissionMode`로 에이전트 권한 제어
- 사람의 개입 없이 에이전트가 파일을 읽고(Read) 수정(Edit)하는 흐름 이해

## 프로젝트 구조

```
bug-fix-agent-test/
├── utils.py        # 의도적으로 버그를 넣은 대상 파일
├── agent.py        # Python 에이전트
├── agent.ts        # TypeScript 에이전트
└── README.md
```

## 설치

### TypeScript

```bash
npm init -y
npm pkg set type=module          # 최상위 await 사용
npm install @anthropic-ai/claude-agent-sdk
npm install --save-dev tsx       # .ts 파일 바로 실행
```

> 💡 Claude Code 네이티브 바이너리를 함께 설치하므로 대부분 별도 설치가 필요 없습니다.

## 버그가 든 대상 파일 — `utils.py`

```python
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

def get_user_name(user):
    return user["name"].upper()
```

| 호출                    | 결과                |
| ----------------------- | ------------------- |
| `calculate_average([])` | `ZeroDivisionError` |
| `get_user_name(None)`   | `TypeError`         |

## 에이전트 코드

### TypeScript — `agent.ts`

```typescript
import { query } from "@anthropic-ai/claude-agent-sdk";

for await (const message of query({
  prompt:
    "Review utils.py for bugs that would cause crashes. Fix any issues you find.",
  options: {
    allowedTools: ["Read", "Edit", "Glob"],
    permissionMode: "acceptEdits",
  },
})) {
  if (message.type === "assistant" && message.message?.content) {
    for (const block of message.message.content) {
      if ("text" in block) console.log(block.text);
      else if ("name" in block) console.log(`Tool: ${block.name}`);
    }
  } else if (message.type === "result") {
    console.log(`Done: ${message.subtype}`);
  }
}
```

## 실행

```bash
npx tsx agent.ts
```

실행하면 추론 과정과 호출 도구가 출력되고 `Done: success`로 끝납니다.
이후 `utils.py`에는 빈 리스트와 `None` 입력을 처리하는 방어 코드가 추가되어 있습니다.

에이전트가 스스로 수행한 흐름:

1. `Read`로 `utils.py`를 읽어 코드 파악
2. 크래시를 일으킬 경계 조건 분석
3. `Edit`로 오류 처리 코드 추가

## 핵심 정리

### 코드 구성 3요소

| 요소      | 역할                                                                     |
| --------- | ------------------------------------------------------------------------ |
| `query`   | 에이전트 루프 진입점. 비동기 이터레이터로 메시지를 스트리밍              |
| `prompt`  | 에이전트에게 맡길 작업. 어떤 도구를 쓸지는 Claude가 결정                 |
| `options` | 도구, 권한 모드, 시스템 프롬프트, MCP 서버 등 설정 (Python은 snake_case) |

### 에이전트 루프

- 루프 한 바퀴마다 **추론 / 도구 호출 / 도구 결과 / 최종 결과** 중 하나의 메시지가 나옵니다.
- 오케스트레이션, 도구 실행, 컨텍스트 관리, 재시도는 SDK가 처리 → 개발자는 스트림만 소비하면 됩니다.
- 작업 완료 또는 오류 발생 시 루프가 종료됩니다.

### 에이전트 변형

| 목적             | 옵션 변경                                                                     |
| ---------------- | ----------------------------------------------------------------------------- |
| 터미널 명령 실행 | `allowedTools`에 `"Bash"` 추가                                                |
| 역할 부여        | `당신은 선임 파이썬 개발자입니다. 항상 PEP 8 스타일 가이드라인을 따르십시오.` |

`Bash`를 켜면 "테스트 작성 → 실행 → 실패 수정" 같은 작업까지 맡길 수 있습니다.

## 참고 문서

- [Agent SDK 빠른 시작 (공식)](https://code.claude.com/docs/ko/agent-sdk/quickstart)
- [Python SDK 레퍼런스](https://code.claude.com/docs/ko/agent-sdk/python)
- [TypeScript SDK 레퍼런스](https://code.claude.com/docs/ko/agent-sdk/typescript)
- [Claude Code 설치](https://code.claude.com/docs/ko/setup)
- [오류 참고](https://code.claude.com/docs/ko/errors)
