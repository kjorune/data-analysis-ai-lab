# Claude 에이전트 · Windows 실습 환경

Windows에서 웹 데모와 MCP 설정 테스트를 돌리면서 두 가지를 고쳤습니다.

| 문제 | 로컬 실습 저장소의 변경 |
| --- | --- |
| 웹 데모 실행 중 실행 파일이 잠겨 패키지 설치가 막힘 | `agentkit.web`을 Python 모듈로 실행할 수 있도록 진입점을 넣었습니다. 로컬 커밋 `8d1af8d`. |
| 테스트의 경로 문자열이 운영체제마다 다르게 해석됨 | MCP 설정 테스트의 기대값을 `Path` 객체에서 만들도록 고쳤습니다. 로컬 커밋 `a223f21`. |

원본 저장소는 접근 권한이 필요합니다. 원본에서는 `uv run agentkit-web`을 사용합니다. 아래 명령은 Python 모듈 진입점을 추가한 로컬 변경판에서 실행합니다. [Claude Agent Class 원본 저장소](https://github.com/falcons-eyes/claude-agent-class)

```sh
uv run python -m agentkit.web --port 8000
```
