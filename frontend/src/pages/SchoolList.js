import { useEffect, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import "./SchoolList.css";

export default function SchoolList() {
    const [schools, setSchools] = useState([]);
    const [loading, setLoading] = useState(true);
    const [searchParams] = useSearchParams();
    const q = searchParams.get("q") || "";

    useEffect(() => {
        setLoading(true);
        const url = q
            ? `/api/schools/?q=${encodeURIComponent(q)}`
            : "/api/schools/";
        fetch(url)
            .then((r) => r.json())
            .then((data) => {
                console.log(data);
                setSchools(data);
                setLoading(false);
            })
            .catch(() => setLoading(false));
    }, [q]);

    return (
        <main className="list-page">
            <div className="list-container">
                <h1 className="list-title">
                    {q ? `"${q}" 검색 결과` : "전체 대학교 목록"}
                </h1>
                {loading ? (
                    <div className="school-grid">
                        {[...Array(6)].map((_, i) => (
                            <div key={i} className="school-card skeleton-card">
                                <div className="skeleton skeleton-heading" />
                                <div className="skeleton skeleton-text" />
                                <div
                                    className="skeleton skeleton-text"
                                    style={{ width: "60%" }}
                                />
                            </div>
                        ))}
                    </div>
                ) : schools.length === 0 ? (
                    <div className="empty-state">
                        <svg
                            width="48"
                            height="48"
                            viewBox="0 0 24 24"
                            fill="none"
                            stroke="currentColor"
                            strokeWidth="1.5"
                        >
                            <path d="M12 3L2 9l10 6 10-6-10-6z" />
                            <path d="M2 17l10 6 10-6" />
                            <path d="M2 13l10 6 10-6" />
                        </svg>
                        <h3>등록된 대학교가 없습니다</h3>
                        <p>
                            아직 위키에 등록된 대학교가 없거나 검색 결과가
                            없습니다.
                        </p>
                    </div>
                ) : (
                    <div className="school-grid">
                        {schools.map((school) => (
                            <Link
                                key={school.id}
                                to={`/wiki/${school.id}`}
                                className="school-card"
                            >
                                <div className="school-card-icon">
                                    {school.name.charAt(0)}
                                </div>
                                <div className="school-card-info">
                                    <h2 className="school-card-name">
                                        {school.name}
                                    </h2>
                                    {school.region && (
                                        <p className="school-card-region">
                                            📍 {school.region}
                                        </p>
                                    )}
                                    {school.homepage_url && (
                                        <p className="school-card-url">
                                            {school.homepage_url}
                                        </p>
                                    )}
                                </div>
                            </Link>
                        ))}
                    </div>
                )}
            </div>
        </main>
    );
}
