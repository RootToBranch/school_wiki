import { Link, useNavigate } from 'react-router-dom';
import { useState } from 'react';
import './Header.css';

export default function Header() {
  const [q, setQ] = useState('');
  const navigate = useNavigate();

  const handleSearch = (e) => {
    e.preventDefault();
    if (q.trim()) navigate(`/?q=${encodeURIComponent(q.trim())}`);
  };

  return (
    <header className="site-header">
      <div className="header-inner">
        <Link to="/" className="header-logo">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none" aria-label="대학위키 로고">
            <rect width="28" height="28" rx="4" fill="white" fillOpacity="0.15"/>
            <path d="M6 20 L14 8 L22 20" stroke="white" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            <path d="M9 16 L19 16" stroke="white" strokeWidth="2" strokeLinecap="round"/>
            <rect x="11" y="20" width="6" height="3" rx="1" fill="white"/>
          </svg>
          <span>대학위키</span>
        </Link>
        <form className="header-search" onSubmit={handleSearch}>
          <input
            value={q}
            onChange={e => setQ(e.target.value)}
            placeholder="대학교 검색..."
            aria-label="대학교 검색"
          />
          <button type="submit" aria-label="검색">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/>
            </svg>
          </button>
        </form>
      </div>
    </header>
  );
}
