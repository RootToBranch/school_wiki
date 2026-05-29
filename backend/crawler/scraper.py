import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from playwright.async_api import async_playwright
from sqlalchemy.orm import Session
from openai import AsyncOpenAI
from core.config import settings
from models.school import School, SchoolPage

ollama_client = AsyncOpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

# 대학교 주요 서브페이지 키워드 (메뉴에서 이 단어 포함된 링크 우선 방문)
TARGET_KEYWORDS = [
    "소개", "개요", "연혁", "역사", "시설", "캠퍼스",
    "about", "history", "intro", "facility", "overview"
]


async def fetch_subpages_playwright(base_url: str, max_pages: int = 8) -> str:
    """
    Playwright로 메인 페이지 + 주요 서브페이지 텍스트를 수집합니다.
    """
    visited = set()
    combined_text = ""
    base_domain = urlparse(base_url).netloc

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (compatible; SchoolWikiBot/1.0)"
        )

        async def visit_page(url: str):
            nonlocal combined_text
            if url in visited or len(visited) >= max_pages:
                return
            print(f"[크롤러] 방문: {url}") 
            visited.add(url)

            try:
                page = await context.new_page()
                await page.goto(url, wait_until="networkidle", timeout=15000)

                # 텍스트 추출
                text = await page.inner_text("body")
                cleaned = "\n".join(
                    line.strip() for line in text.splitlines() if line.strip()
                )
                combined_text += f"\n\n[페이지: {url}]\n{cleaned[:3000]}"

                # 서브페이지 링크 수집
                if len(visited) == 1:  # 메인 페이지에서만 링크 수집
                    links = await page.eval_on_selector_all(
                        "a[href]", "els => els.map(e => ({href: e.href, text: e.innerText}))"
                    )
                    # 키워드 포함된 링크 우선 방문
                    priority, others = [], []
                    for link in links:
                        href = link.get("href", "")
                        text = link.get("text", "").lower()
                        if not href or urlparse(href).netloc != base_domain:
                            continue
                        if any(kw in text or kw in href for kw in TARGET_KEYWORDS):
                            priority.append(href)
                        else:
                            others.append(href)

                    # 우선순위 링크 먼저 방문
                    for href in (priority + others):
                        if len(visited) >= max_pages:
                            break
                        await visit_page(href)

                await page.close()

            except Exception as e:
                print(f"[크롤러] 페이지 오류 {url}: {e}")

        await visit_page(base_url)
        await browser.close()

    return combined_text


async def structure_with_llm(raw_text: str, school_name: str) -> str:
    res = await ollama_client.chat.completions.create(
        model="exaone3.5:7.8b",
        messages=[
            {
                "role": "system",
                "content": "당신은 대학교 정보를 마크다운으로 정리하는 문서화 도우미입니다."
            },
            {
                "role": "user",
                "content": f"""
아래는 '{school_name}' 홈페이지에서 추출한 텍스트입니다.
다음 마크다운 형식에 맞게 정보를 분류해주세요.
해당 정보가 없으면 항목만 남기고 비워두세요.

## 1. 개요
## 2. 기본 정보
- 설립연도:
- 소재지:
- 총장:
- 홈페이지:
- 학생 수:
## 3. 역사
## 4. 캠퍼스 및 시설
## 5. 단과대학 / 학과
## 6. 특징 및 교육과정

--- 추출 텍스트 ---
{raw_text[:5000]}
"""
            }
        ]
    )
    return res.choices[0].message.content


async def crawl_and_init_page(school_id: int, url: str, db: Session):
    school = db.query(School).filter(School.id == school_id).first()
    if not school:
        print(f"[크롤러] school_id={school_id} 없음, 스킵")
        return

    print(f"[크롤러] 시작: {school.name} ({url})")

    # 1. Playwright로 서브페이지 포함 크롤링
    raw_text = await fetch_subpages_playwright(url, max_pages=8)
    if not raw_text.strip():
        print(f"[크롤러] 텍스트 추출 실패, 스킵")
        return

    # 2. LLM으로 마크다운 구조화
    structured_md = await structure_with_llm(raw_text, school.name)

    # 3. DB 저장 (빈 초안일 때만)
    page = db.query(SchoolPage).filter(SchoolPage.school_id == school_id).first()
    if page and page.content == "":
        page.content = structured_md
        db.commit()
        print(f"[크롤러] 초안 저장 완료: {school.name}")