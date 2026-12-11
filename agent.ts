import { query } from "@anthropic-ai/claude-agent-sdk";

// 에이전트 루프: 클로드가 작업하는 동안 메시지를 스트리밍
for await (const message of query({
  prompt:
    // "util.py 파일을 검토하여 프로그램이 강제 종료되는 원인이 될 수 있는 버그가 있는지 확인하십시오. 발견된 문제는 모두 수정하십시오.",
    // "utils.py에 있는 모든 함수에 docstring을 추가하세요.",
    // "utils.py 파일의 모든 함수에 타입 힌트를 추가하세요",
    // "utils.py에 포함된 함수들을 설명하는 README.md 파일을 작성하세요.",
    "utils.py에 대한 단위 테스트를 작성하고, 실행한 뒤, 실패한 부분이 있으면 수정하세요.",
  options: {
    allowedTools: ["Read", "Edit", "Glob"], // 이 도구들을 자동으로 승인
    permissionMode: "acceptEdits", // 파일 수정 내용 자동 승인
    systemPrompt:
      "당신은 선임 파이썬 개발자입니다. 항상 PEP 8 스타일 가이드라인을 따르십시오.",
  },
})) {
  // 사람이 읽을 수 있는 출력 결과 표시
  if (message.type === "assistant" && message.message?.content) {
    for (const block of message.message.content) {
      if ("text" in block) {
        console.log(block.text); // 클로드의 추론
      } else if ("name" in block) {
        console.log(`Tool: ${block.name}`); // 호출 중인 도구
      }
    }
  } else if (message.type === "result") {
    console.log(`Done: ${message.subtype}`); // 최종 결과
  }
}
