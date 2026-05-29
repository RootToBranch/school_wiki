# Agent Working Agreement

This file is for any developer agent (Codex, Copilot, etc.) working in this repo.
The goal is to keep everyone aligned even when different agents are used.

## 반드시 읽기 (매 작업 전)

- `docs/01-folder-architecture.md`
- `docs/02-specs.md`
- `docs/03-product-plan.md`
- `docs/todos/00-todo-list.md`

## 작업 시작 체크리스트

- 위 필수 문서를 읽었는가
- `docs/todos/00-todo-list.md`를 확인했는가
- 작업이 '학교 정보 위키' 서비스의 핵심 목표/범위를 벗어나지 않는가
- 폴더 구조와 FastAPI (Back)/React (Front) 컴포넌트 분리 패턴 규칙을 지키는가
- API 사용은 `/api` 경로 및 백엔드 라우터 구조만 사용하는가
- UI/스타일링은 `index.css`, `global.css` 및 페이지별 CSS 파일 연동 방식을 준수하는가
- 현재 작업과 관련된 TODO가 있으면 해당 `docs/todos/*.md`를 읽고 사용자에게 먼저 알렸는가

## 코드 변경 규칙 (요약)

- **Backend**: 데이터베이스 세션은 `get_db` 의존성을 이용해 주입받아 사용하고, SQLALchemy 모델과 Pydantic 스키마를 분리해 적용합니다.
- **Frontend**: API 요청은 `/api` 프록시를 통해 전송하며, 마크다운의 파싱 및 에디팅을 위해 `@uiw/react-md-editor` 및 `react-markdown` 라이브러리를 바르게 활용합니다.

## 문서 업데이트 규칙

- 구조/스펙/기획 변경 시 해당 문서(01/02/03)를 반드시 업데이트
- 이번 작업이 문서 내용과 다르면 먼저 문서를 갱신한 뒤 코드 수정
- 중대한 변경사항/기록 필요 작업은 `docs/reports`에 `yymmdd-HHMM-number.md` 형식으로 기록
- 템플릿: `docs/reports/_template.md`
- 현재 바로 처리하지 못하지만 추후 반드시 진행해야 하는 작업이 생기면 `docs/todos`에 TODO 문서를 추가
- TODO 추가 시 `docs/todos/00-todo-list.md`에 한 줄 요약도 반드시 함께 갱신
- TODO와 관련된 요청을 받으면 우선 `docs/todos/00-todo-list.md`를 확인하고, 관련 항목이 있으면 해당 TODO 문서를 읽은 뒤 사용자에게 관련 TODO 존재 여부와 반영 범위를 먼저 알릴 것

## 참고

- 이 문서는 에이전트용이므로 간결하게 유지
- 필요 시 여기에 규칙을 추가하되 01/02/03의 내용과 충돌하면 01/02/03을 우선
