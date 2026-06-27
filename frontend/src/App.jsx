import { BrowserRouter, Routes, Route } from "react-router-dom";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";

import PDFUpload from "./pages/PDFUpload";
import WebsiteUpload from "./pages/WebsiteUpload";
import YoutubeUpload from "./pages/YoutubeUpload";

import Summary from "./pages/Summary";
import Flashcards from "./pages/Flashcards";
import Interview from "./pages/Interview";

function App() {
    return (
        <BrowserRouter>
            <Routes>

                <Route
                    path="/"
                    element={<Login />}
                />

                <Route
                    path="/register"
                    element={<Register />}
                />

                <Route
                    path="/dashboard"
                    element={<Dashboard />}
                />

                <Route
                    path="/pdf"
                    element={<PDFUpload />}
                />

                <Route
                    path="/website"
                    element={<WebsiteUpload />}
                />

                <Route
                    path="/youtube"
                    element={<YoutubeUpload />}
                />

                <Route
                    path="/summary/:sourceType"
                    element={<Summary />}
                />

                <Route
                    path="/flashcards/:sourceType"
                    element={<Flashcards />}
                />

                <Route
                    path="/interview/:sourceType"
                    element={<Interview />}
                />

            </Routes>
        </BrowserRouter>
    );
}

export default App;