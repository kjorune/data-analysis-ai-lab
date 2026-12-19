# Claude 에이전트 · Windows 실습

웹 데모를 실행한 채 패키지를 다시 설치할 때 Windows가 실행 파일을 잠갔다. Python에서 모듈을 직접 실행하는 방법을 추가했다. 외부 도구 연결 설정(MCP)을 읽는 테스트도 경로를 운영체제에 맞게 비교하도록 고쳤다.

## 최종 결과물

| 로컬 변경 | 어떻게 고쳤나 | 테스트에서 확인한 내용 |
| --- | --- | --- |
| 웹 데모 실행 · `8d1af8d` | `python -m agentkit.web`으로 시작할 수 있게 했다. | 모듈을 실행하면 지정한 포트 8123이 서버 실행 함수에 전달된다. |
| MCP 설정 · `a223f21` | 예상 경로를 Python의 `Path`로 만들었다. | 설정의 경로 변수가 실제 경로로 바뀌고, 활성화한 연결과 비활성화한 연결이 구분된다. |

두 테스트 모두 통과했다.

## 배운 점

웹 테스트에서는 서버 실행 함수를 대신할 함수를 두고 포트 번호가 맞는지 확인했다. 이 테스트가 통과해도 브라우저에서 대화가 되는지는 따로 확인해야 한다. MCP 테스트도 설정을 제대로 읽는지까지만 확인했고 외부 서버에는 접속하지 않았다.

## 실행 방법

[Claude Agent Class 원본 저장소](https://github.com/falcons-eyes/claude-agent-class)는 접근 권한이 필요하다. 아래 명령은 위 두 변경을 적용한 실습 저장소에서 쓴다. 이 포트폴리오에는 수업 코드와 개인 연결 설정을 넣지 않았다.

```sh
uv run python -m pytest -q tests/test_web.py::test_web_runs_as_module tests/test_models_mentions.py::test_load_mcp_config_placeholders_and_enabled
uv run python -m agentkit.web --port 8000
```

[AI 실습 목록](../README.md) · [매장 자동화 구상](<../../automation(자동화)/README.md>)
