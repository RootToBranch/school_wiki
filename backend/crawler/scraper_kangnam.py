import httpx
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright
from sqlalchemy.orm import Session
from openai import AsyncOpenAI
from core.config import settings
from models.school import School, SchoolPage

ollama_client = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# 홈페이지에서 직접 확인한 주요 페이지 URL
KANGNAM_PAGES = {
    "대학소개": "https://web.kangnam.ac.kr/menu/7a73adebe8fa9563c252fcaba05cc52c.do",
    "단과대학목록": "https://web.kangnam.ac.kr/menu/9bff9ab75286a0ab29b9aa0eaf71ba95.do",
    "학사안내": "https://web.kangnam.ac.kr/menu/02be162adc07170ec7ee034097d627e9.do",
    "대학생활": "https://web.kangnam.ac.kr/menu/062e41fba927c0c76d1c0e929f931016.do",
}

# 단과대학 별도 서브도메인
KANGNAM_COLLEGES = {
    "복지융합대학": "https://wc.kangnam.ac.kr/index.jsp",
    "예체능대학": "https://ape.kangnam.ac.kr/index.jsp",
    "경영관리대학": "https://bam.kangnam.ac.kr/index.jsp",
    "글로벌문화콘텐츠대학": "https://gt.kangnam.ac.kr/index.jsp",
    "공과대학": "https://iwc.kangnam.ac.kr/index.jsp",
    "사범대학": "https://knedu.kangnam.ac.kr/index.jsp",
    "KNU참인재대학": "https://clas.kangnam.ac.kr/index.jsp",
}

# 홈페이지에서 바로 알 수 있는 정적 정보
KANGNAM_STATIC = {
    "name": "강남대학교",
    "president": "윤신일",
    "founded": "1946",
    "address": "경기도 용인시 기흥구 강남로 40(구갈동)",
    "tel": "031-280-3114",
    "homepage": "https://web.kangnam.ac.kr",
    "ideology": "경천애인(敬天愛人)",
}


async def fetch_page_text_playwright(url: str) -> str:
    """단일 페이지 텍스트 추출 (Playwright)"""
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(url, wait_until="networkidle", timeout=15000)
            text = await page.inner_text("body")
            await browser.close()
            # 빈 줄 정리
            return "\n".join(line.strip() for line in text.splitlines() if line.strip())
    except Exception as e:
        print(f"[크롤러] 실패 {url}: {e}")
        return ""


async def fetch_kangnam_all_pages() -> str:
    """강남대학교 주요 페이지 전체 수집"""
    combined = []

    # 1. 정적 기본 정보 (크롤링 없이 확정)
    combined.append("[기본정보]\n" + "\n".join(f"{k}: {v}" for k, v in KANGNAM_STATIC.items()))

    # 2. 주요 서브페이지 크롤링
    for name, url in KANGNAM_PAGES.items():
        print(f"[크롤러] 방문 중: {name} ({url})")
        text = await fetch_page_text_playwright(url)
        if text:
            combined.append(f"\n[{name}]\n{text[:3000]}")

    # 3. 단과대학 정보 (각 서브도메인)
    college_texts = []
    for college, url in KANGNAM_COLLEGES.items():
        print(f"[크롤러] 단과대학: {college}")
        text = await fetch_page_text_playwright(url)
        if text:
            college_texts.append(f"- {college}: {text[:500]}")
    
    if college_texts:
        combined.append("\n[단과대학 정보]\n" + "\n".join(college_texts))

    return "\n\n".join(combined)


async def structure_with_llm(raw_text: str) -> str:
    res = await ollama_client.chat.completions.create(
        model="exaone3.5:7.8b",
        messages=[
            {
                "role": "system",
                "content": "당신은 대학교 정보를 마크다운 위키 문서로 정리하는 도우미입니다. 확인된 정보만 작성하고, 불확실한 내용은 빈칸으로 남기세요."
            },
            {
                "role": "user",
                "content": f"""
아래 강남대학교 홈페이지에서 수집한 텍스트를 바탕으로 위키 문서를 작성해주세요.

## 1. 개요
(2~3줄 서술형 소개)

## 2. 기본 정보
- 설립연도:
- 총장:
- 소재지:
- 전화:
- 홈페이지:
- 건학이념:

## 3. 역사

## 4. 단과대학 및 학과

## 5. 캠퍼스 및 시설

## 6. 부속·부설기관

--- 수집된 텍스트 ---
{raw_text[:6000]}
"""
            }
        ]
    )
    return res.choices[0].message.content


# async def crawl_and_init_page(school_id: int, url: str, db: Session):
#     school = db.query(School).filter(School.id == school_id).first()
#     if not school:
#         return
    
#     print("0")

#     print(f"[크롤러] 강남대학교 전용 크롤러 시작")
#     raw_text = await fetch_kangnam_all_pages()
#     print("0.5")
#     structured_md = await structure_with_llm(raw_text)

#     print("1")

#     page = db.query(SchoolPage).filter(SchoolPage.school_id == school_id).first()
#     print("2")

#     print(page.content)
#     if page and page.content == "":
#         print("3")
#         page.content = structured_md
#         db.commit()
#         print(f"[크롤러] 완료")

async def crawl_and_init_page(school_id: int, url: str, db: Session):
    school = db.query(School).filter(School.id == school_id).first()
    if not school:
        print(f"[크롤러] school_id={school_id} 없음")
        return

    print(f"[크롤러] 강남대학교 전용 크롤러 시작")
    raw_text = await fetch_kangnam_all_pages()
    structured_md = await structure_with_llm(raw_text)

    page = db.query(SchoolPage).filter(SchoolPage.school_id == school_id).first()

    if page is None:
        # SchoolPage row가 없으면 새로 생성
        page = SchoolPage(school_id=school_id, content=structured_md)
        db.add(page)
        db.commit()
        print(f"[크롤러] 신규 페이지 생성 완료")
    elif not page.content:
        # row는 있지만 내용이 비어있으면 업데이트
        page.content = structured_md
        db.commit()
        print(f"[크롤러] 기존 페이지 업데이트 완료")
    else:
        print(f"[크롤러] 이미 내용이 있음, 스킵")