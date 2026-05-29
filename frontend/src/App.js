import { Routes, Route } from "react-router-dom";
import SchoolList from "./pages/SchoolList";
import WikiPage from "./pages/WikiPage";
import Header from "./components/Header";
import EditPage from "./pages/EditPage";

function App() {
    return (
        <>
            <Header />

            <Routes>
                <Route path="/" element={<SchoolList />} />
                <Route path="/wiki/:id" element={<WikiPage />} />
                <Route path="/wiki/:id/edit" element={<EditPage />} />{" "}
                {/* ← 추가 */}
            </Routes>
        </>
    );
}

export default App;
