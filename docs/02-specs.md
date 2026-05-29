# 2) Specs (FastAPI & React)

본 문서는 학교 정보 위키 서비스 구현에 사용하는 기술 스펙과 운영 규칙을 정의합니다.

---

## A. Runtime / Core

### Backend

- **프레임워크**: FastAPI (Python 기반 고성능 웹 프레임워크)
- **런타임**: Python 3.11+
- **데이터베이스 ORM**: SQLAlchemy
- **패키지 매니저**: pip (requirements.txt 관리)

### Frontend

- **프레임워크**: React (SPA 기반 CSR)
- **빌드 및 스크립트**: Create React App (react-scripts 5.0.1)
- **라우팅**: React Router v6 (`react-router-dom`)
- **패키지 매니저**: npm (package.json 관리)

---

## B. Data Fetching & State

### Backend State / Database Connection

- **DB 세션 제어**: FastAPI Dependency Injection 구조 활용 (`Depends(get_db)`)을 통한 세션 라이프사이클 관리.
- **스키마 매핑**: 요청/응답 형식 검증 및 자동 문서화를 위한 Pydantic v2 스키마 사용.

### Frontend State / API Call

- **API Call**: 기본 `fetch` API 및 Proxy(`http://localhost:8000`)를 활용한 백엔드 엔드포인트 호출.
- **클라이언트 상태**: React Local State (`useState`, `useEffect`)를 기반으로 한 단순하고 직관적인 상태 제어.

---

## C. Wiki Parser & Markdown

- **마크다운 에디터**: `@uiw/react-md-editor` (유저가 자유롭게 마크다운 형태로 위키 수정 가능)
- **마크다운 렌더러**: `react-markdown` (등록된 본문을 예쁘고 정확하게 사용자에게 전달)
- **플러그인**: `remark-gfm` (GFM 스타일의 테이블 등 렌더링 지원), `rehype-slug` (헤더 자동 ID 할당 및 슬러그 지원)

---

## D. API Layer & 스타일링 규칙

- **API 호출 주소**: 모든 API 요청은 프론트엔드의 proxy를 통해 `/api/...` 절대 경로 형식을 유지합니다.
- **스타일링**: 순수 CSS 기반 구조를 유지하며, 컴포넌트 단위 CSS 파일 구조(`SchoolList.css`, `WikiPage.css`, `EditPage.css` 등) 및 `global.css` 전역 스타일 방식을 준수합니다.
