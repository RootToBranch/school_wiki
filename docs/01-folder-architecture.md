# 1) 폴더 아키텍처 (FastAPI Layered + React Component-based)

본 문서는 **학교 정보 위키 (School Wiki)** 서비스의 폴더 아키텍처를 정의합니다.  
핵심 목표는 다음과 같습니다.

- 백엔드 레이어드 아키텍처(Router, Service/Controller, Models, Schemas) 분리 및 명확성 확보
- 프론트엔드 라우트 페이지별 컴포넌트 및 UI 컴포넌트 모듈화
- API와 클라이언트 사이의 효율적 통신 및 세션 관리 구조화

---

## A. Top-level 구조

```txt
root
├─ backend                               # ✅ FastAPI 백엔드 애플리케이션
│  ├─ core/                              # 설정 및 보안, 의존성 모듈
│  ├─ crawler/                           # 학교 정보 스크래퍼 및 크롤러
│  ├─ db/                                # 데이터베이스 관련 추가 자원
│  ├─ models/                            # SQLAlchemy ORM 모델 정의
│  ├─ routers/                           # API 엔드포인트 라우터들 (auth, schools, revisions 등)
│  ├─ schemas/                           # Pydantic 데이터 검증 및 입출력 스키마
│  ├─ database.py                        # DB 엔진 및 세션 연결 정의
│  ├─ main.py                            # FastAPI 애플리케이션 진입점
│  └─ requirements.txt                   # 백엔드 종속성 패키지
│
├─ frontend                              # ✅ React 프론트엔드 애플리케이션
│  ├─ public/                            # 정적 자원 폴더
│  ├─ src/                               # 프론트엔드 소스코드
│  │  ├─ components/                      # 공통 UI 및 레이아웃 컴포넌트 (Header 등)
│  │  ├─ pages/                           # 각 라우트별 주요 화면 컴포넌트 및 전용 스타일 CSS
│  │  ├─ styles/                          # 글로벌 스타일 시트 (global.css)
│  │  ├─ App.js                           # 라우터 매핑 및 메인 레이아웃 구성
│  │  └─ index.js                         # React 진입점
│  └─ package.json                       # 프론트엔드 종속성 및 스크립트
│
├─ docs                                  # ✅ AI 에이전트 컨텍스트 폴더
│  ├─ 01-folder-architecture.md
│  ├─ 02-specs.md
│  ├─ 03-product-plan.md
│  ├─ reports
│  │  └─ _template.md
│  └─ todos
│     ├─ _template.md
│     └─ 00-todo-list.md
│
└─ AGENTS.md                             # 에이전트 행동 강령 파일
```

---

## B. 상세 아키텍처 패턴

### Backend (Layered Architecture)

- `models/`: 데이터베이스 테이블 구조와 맵핑되는 SQLAlchemy 모델 정의.
- `schemas/`: 클라이언트 요청 및 응답 데이터 구조를 정의 및 검증하는 Pydantic 스키마.
- `routers/`: 라우팅 분리 및 각 비즈니스 도메인 기능 매핑.
- `core/`: 보안 기능 (JWT 토큰 생성, 인증 등) 및 애플리케이션 공통 의존성 관리.

### Frontend (Component-based)

- `pages/`: URL 라우팅 경로에 일대일 매핑되는 논리적 페이지 단위 컴포넌트 및 페이지 스타일(CSS).
- `components/`: 여러 페이지에서 재사용되거나 독립적인 UI 구조를 지닌 공통 헤더, 푸터 등의 컴포넌트.
- `styles/`: 공통 스타일링 변수 및 전역 스타일 선언.
