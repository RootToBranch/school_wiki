# TODO List

> `docs/todos`에 있는 후속 작업을 한 줄씩 요약합니다.
> 에이전트는 작업 시작 전 이 파일을 먼저 확인하고, 관련 항목이 있으면 해당 TODO 문서를 함께 읽어야 합니다.

- [TODO] `signup-complete-access-control.md` | 시점: 로그인/회원가입 API 연결 시 | 목표: 회원가입 완료 후 뒤로가기/재진입을 차단하고 잘못된 접근은 로그인으로 유도

---

# 📋 프로젝트 할 일 목록 (Todo List)

이 문서는 학교 정보 위키 프로젝트의 진행 상황을 추적합니다. 각 단계가 완료되면 상세 작업 내용을 `docs/todos/XX-task-name.md`에 기록하고 체크하십시오.

---

## Phase 1: 개발 환경 구축 및 기초 뼈대 (Setup)

- [ ] **Task 01: 프로젝트 초기화**
    - [x] Backend: FastAPI 기본 구조 및 `main.py` 설정
    - [x] Frontend: React 프로젝트 생성 및 Proxy 설정 (package.json)
    - [x] `AGENTS.md` 규칙에 따른 폴더 구조 생성
- [ ] **Task 02: 데이터베이스 및 기본 모델 설계**
    - [x] SQLAlchemy 엔진 및 `SessionLocal` 설정 (`database.py`)
    - [x] 기본 테이블 설계: `School`, `User`, `Revision` (수정 이력) 모델 작성
    - [x] Pydantic 스키마 정의 (`schemas/`)

## Phase 2: 핵심 위키 기능 구현 (MVP)

- [ ] **Task 03: 학교 목록 및 검색 API**
    - [ ] 전국 대학교 기본 데이터 수집/임포트 스크립트 작성
    - [ ] 학교 리스트 조회 및 이름 기반 검색 엔드포인트 구현 (기본 완료, 보강 필요)
- [ ] **Task 04: 위키 상세 조회 및 렌더링**
    - [ ] `react-markdown`을 이용한 위키 본문 렌더링 페이지 (`WikiPage.js`)
    - [ ] 최종 수정일 및 작성자 정보 표시
- [ ] **Task 05: 마크다운 에디터 및 수정 기능**
    - [ ] `@uiw/react-md-editor` 기반 편집 페이지 구현 (`EditPage.js`)
    - [ ] 수정 시 신규 Revision 생성 및 기존 데이터 업데이트 로직 (Backend)

## Phase 3: 시스템 고도화 (Advanced)

- [ ] **Task 06: 이미지 업로드 시스템**
    - [ ] 이미지 업로드 API 구현 (Local Storage 또는 S3)
    - [ ] 마크다운 에디터 내 이미지 삽입 가이드/기능 추가
- [ ] **Task 07: 수정 이력(History) 관리 및 비교**
    - [ ] 특정 학교의 모든 Revision 목록 조회 API
    - [ ] 이전 버전으로 되돌리기(Rollback) 기능
- [ ] **Task 08: 사용자 인증 및 권한 관리**
    - [ ] JWT 기반 로그인/회원가입 기능 (`core/auth.py` 등)
    - [ ] 편집 시 유저 세션 확인 및 기여도 기록

## Phase 4: 안정화 및 최적화 (Polishing)

- [ ] **Task 09: 검색 필터링 및 SEO 최적화**
    - [ ] 지역별, 학교 유형별 필터링 기능 추가
    - [ ] `react-helmet-async`를 이용한 페이지별 메타 태그 설정
- [ ] **Task 10: 배포 및 최종 점검**
    - [ ] Docker Compose를 이용한 백엔드/프론트엔드 컨테이너화
    - [ ] 전체 기능 테스트 및 README 업데이트
