import { useEffect, useState, useMemo } from 'react';
import { useParams, Link } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeSlug from 'rehype-slug';
import './WikiPage.css';

// 마크다운에서 헤더 파싱 → TOC
function extractTOC(markdown) {
  return markdown.split('\n')
    .filter(line => /^#{1,3} /.test(line))
    .map(line => {
      const level = line.match(/^#+/)[0].length;
      const text = line.replace(/^#+\s/, '').replace(/\*\*/g, '');
      const id = text
        .toLowerCase()
        .replace(/\s+/g, '-')
        .replace(/[^\w가-힣-]/g, '');
      return { level, text, id };
    });
}

// 기본 정보 섹션을 인포박스 테이블로 변환
function InfoBox({ content }) {
  const lines = content.split('\n').filter(l => l.trim().startsWith('-'));
  const rows = lines.map(l => {
    const clean = l.replace(/^-\s*/, '').replace(/\*\*/g, '');
    const colonIdx = clean.indexOf(':');
    if (colonIdx === -1) return null;
    return {
      key: clean.slice(0, colonIdx).trim(),
      val: clean.slice(colonIdx + 1).trim()
    };
  }).filter(Boolean).filter(r => r.val);

  if (rows.length === 0) return null;

  return (
    <table className="wiki-infobox">
      <thead>
        <tr><th colSpan="2">기본 정보</th></tr>
      </thead>
      <tbody>
        {rows.map((r, i) => (
          <tr key={i}>
            <td className="infobox-key">{r.key}</td>
            <td className="infobox-val">{r.val}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

// 섹션 분리: "## 2. 기본 정보" 블록만 추출
function splitSections(markdown) {
  const lines = markdown.split('\n');
  const sections = {};
  let currentKey = null;
  let buf = [];

  for (const line of lines) {
    const h2 = line.match(/^##\s+(.+)/);
    if (h2) {
      if (currentKey) sections[currentKey] = buf.join('\n');
      currentKey = h2[1].replace(/\d+\.\s*/, '').trim();
      buf = [];
    } else {
      buf.push(line);
    }
  }
  if (currentKey) sections[currentKey] = buf.join('\n');
  return sections;
}

export default function WikiPage() {
  const { id } = useParams();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    fetch(`/api/schools/${id}`)
      .then(r => r.json())
      .then(json => { setData(json); setLoading(false); })
      .catch(() => setLoading(false));
  }, [id]);

  // 크롤링 중 폴링
  useEffect(() => {
    if (!data || data.content) return;
    const timer = setInterval(() => {
      fetch(`/api/schools/${id}`)
        .then(r => r.json())
        .then(json => { if (json.content) { setData(json); clearInterval(timer); } });
    }, 5000);
    return () => clearInterval(timer);
  }, [data, id]);

  const toc = useMemo(() => data?.content ? extractTOC(data.content) : [], [data]);
  const sections = useMemo(() => data?.content ? splitSections(data.content) : {}, [data]);
  const infoSection = sections['기본 정보'] || sections['기본정보'] || '';

  // 인포박스 섹션을 본문에서 제거
  const cleanedContent = useMemo(() => {
    if (!data?.content) return '';
    return data.content.replace(
      /^##\s+\d*\.?\s*기본\s*정보[\s\S]*?(?=^##\s|\Z)/m,
      ''
    );
  }, [data]);

  if (loading) return (
    <main className="wiki-page">
      <div className="wiki-container">
        <div className="skeleton wiki-title-skeleton" />
        <div className="wiki-layout">
          <div className="wiki-main">
            {[...Array(5)].map((_,i) => (
              <div key={i} style={{marginBottom:'1rem'}}>
                <div className="skeleton" style={{height:'1.4em',width:'40%',marginBottom:'0.5rem'}} />
                <div className="skeleton skeleton-text" />
                <div className="skeleton skeleton-text" />
                <div className="skeleton skeleton-text" style={{width:'70%'}} />
              </div>
            ))}
          </div>
        </div>
      </div>
    </main>
  );

  if (!data) return <main className="wiki-page"><div className="wiki-container"><p>학교를 찾을 수 없습니다.</p></div></main>;

  return (
    <main className="wiki-page">
      <div className="wiki-container">
        {/* 브레드크럼 */}
        <nav className="wiki-breadcrumb" aria-label="경로">
          <Link to="/">대학위키</Link>
          <span aria-hidden="true"> › </span>
          <span>{data.school?.name}</span>
        </nav>

        {/* 제목 */}
        <h1 className="wiki-title">{data.school?.name}</h1>
        <div className="wiki-title-divider" />

        <div className="wiki-layout">
          <div className="wiki-main">
            {/* 인포박스 (우측 float) */}
            {infoSection && <InfoBox content={infoSection} />}

            {/* 목차 */}
            {toc.length > 0 && (
              <div className="wiki-toc">
                <button
                  className="wiki-toc-title"
                  onClick={e => e.currentTarget.closest('.wiki-toc').classList.toggle('collapsed')}
                  aria-label="목차 접기/펴기"
                >
                  목차
                  <span className="toc-toggle">[접기]</span>
                </button>
                <ol className="toc-list">
                  {toc.map((item, i) => (
                    <li key={i} className={`toc-item toc-lv${item.level}`}>
                      <a href={`#${item.id}`}>{item.text}</a>
                    </li>
                  ))}
                </ol>
              </div>
            )}

            {/* 본문 */}
            {data.content ? (
              <div className="wiki-content">
                <ReactMarkdown
                  remarkPlugins={[remarkGfm]}
                  rehypePlugins={[rehypeSlug]}
                  components={{
                    h2: ({ children, id }) => (
                      <h2 className="wiki-h2" id={id}>
                        <span className="heading-anchor">{children}</span>
                      </h2>
                    ),
                    h3: ({ children, id }) => (
                      <h3 className="wiki-h3" id={id}>{children}</h3>
                    ),
                    table: ({ children }) => (
                      <div className="wiki-table-wrap">
                        <table className="wiki-table">{children}</table>
                      </div>
                    ),
                    blockquote: ({ children }) => (
                      <blockquote className="wiki-quote">{children}</blockquote>
                    ),
                    a: ({ href, children }) => (
                      <a href={href} target="_blank" rel="noopener noreferrer">{children}</a>
                    ),
                  }}
                >
                  {cleanedContent}
                </ReactMarkdown>
              </div>
            ) : (
              <div className="wiki-pending">
                <div className="pending-spinner" />
                <p>⏳ 위키 초안을 생성 중입니다. 자동으로 업데이트됩니다.</p>
              </div>
            )}
          </div>
        </div>

        {/* 편집 링크 */}
        <div className="wiki-footer">
          <span>이 문서를 개선하고 싶으신가요?</span>
          <Link to={`/wiki/${id}/edit`} className="edit-link">편집하기</Link>
        </div>
      </div>
    </main>
  );
}
