import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import MDEditor from "@uiw/react-md-editor";
import "./EditPage.css";

export default function EditPage() {
    const { id } = useParams();
    const navigate = useNavigate();
    const [content, setContent] = useState("");
    const [summary, setSummary] = useState("");
    const [saving, setSaving] = useState(false);
    const [error, setError] = useState("");

    useEffect(() => {
        fetch(`/api/schools/${id}`)
            .then((r) => r.json())
            .then((data) => setContent(data.content || ""));
    }, [id]);

    const handleSave = async () => {
        if (!summary.trim()) {
            setError("편집 요약을 입력해주세요.");
            return;
        }
        setSaving(true);
        const token = localStorage.getItem("token");
        const res = await fetch(`/api/schools/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({ content, edit_summary: summary }),
        });

        if (res.ok) {
            navigate(`/wiki/${id}`);
        } else if (res.status === 401) {
            setError("로그인이 필요합니다.");
        } else {
            setError("저장에 실패했습니다. 다시 시도해주세요.");
        }
        setSaving(false);
    };

    return (
        <main className="edit-page">
            <div className="edit-container">
                <h1 className="edit-title">문서 편집</h1>
                <div className="edit-notice">
                    ⚠️ 확인된 정보만 작성해주세요. 출처 불명의 내용은 삭제될 수
                    있습니다.
                </div>

                <MDEditor
                    value={content}
                    onChange={setContent}
                    height={600}
                    preview="live"
                />

                <div className="edit-footer">
                    <div className="edit-summary-wrap">
                        <label htmlFor="summary">편집 요약</label>
                        <input
                            id="summary"
                            value={summary}
                            onChange={(e) => setSummary(e.target.value)}
                            placeholder="예: 학과 정보 추가, 오류 수정 등"
                        />
                    </div>
                    {error && <p className="edit-error">{error}</p>}
                    <div className="edit-actions">
                        <button
                            className="btn-cancel"
                            onClick={() => navigate(`/wiki/${id}`)}
                        >
                            취소
                        </button>
                        <button
                            className="btn-save"
                            onClick={handleSave}
                            disabled={saving}
                        >
                            {saving ? "저장 중..." : "저장"}
                        </button>
                    </div>
                </div>
            </div>
        </main>
    );
}
