import { useNavigate } from "react-router-dom";
import "../App.css";

export default function Dashboard() {

    const navigate = useNavigate();

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    AI Learning Assistant
                </h1>

                <p className="subtitle">
                    Learn Smarter with AI-Powered Study Tools
                </p>

                <div className="button-group">

                    <button
                        className="ai-button"
                        onClick={() => navigate("/pdf")}
                    >
                        📄 Learn From PDF
                    </button>

                    <button
                        className="ai-button"
                        onClick={() => navigate("/website")}
                    >
                        🌐 Learn From Website
                    </button>

                    <button
                        className="ai-button"
                        onClick={() => navigate("/youtube")}
                    >
                        🎥 Learn From YouTube
                    </button>

                </div>

            </div>

        </div>
    );
}