import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "../App.css";

export default function WebsiteUpload() {

    const navigate = useNavigate();

    const [url, setUrl] = useState("");
    const [loading, setLoading] = useState(false);
    const [processed, setProcessed] = useState(false);

    useEffect(() => {

        const uploaded =
            sessionStorage.getItem(
                "website_uploaded"
            );

        const savedUrl =
            sessionStorage.getItem(
                "website_url"
            );

        if (
            uploaded === "true" &&
            savedUrl
        ) {

            setProcessed(true);

            setUrl(savedUrl);
        }

    }, []);

    const processWebsite = async () => {

        if (!url) {

            alert(
                "Please enter a Website URL"
            );

            return;
        }

        try {

            setLoading(true);

            await api.post(
                `/upload/website?url=${encodeURIComponent(url)}`
            );

            sessionStorage.setItem(
                "website_uploaded",
                "true"
            );

            sessionStorage.setItem(
                "website_url",
                url
            );

            setProcessed(true);

            alert(
                "Website Processed Successfully"
            );

        } catch (error) {

            console.log(error);

            alert(
                "Website Processing Failed"
            );

        } finally {

            setLoading(false);
        }
    };

    const processNewWebsite = () => {

        sessionStorage.removeItem(
            "website_uploaded"
        );

        sessionStorage.removeItem(
            "website_url"
        );

        setProcessed(false);

        setUrl("");
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    🌐 Learn From Website
                </h1>

                <p className="subtitle">
                    Transform websites into summaries,
                    flashcards and interview preparation.
                </p>

                {
                    !processed && (

                        <>

                            <input
                                type="text"
                                className="page-input"
                                placeholder="https://example.com"
                                value={url}
                                onChange={(e) =>
                                    setUrl(
                                        e.target.value
                                    )
                                }
                            />

                            <button
                                className="upload-button"
                                onClick={processWebsite}
                                disabled={loading}
                            >
                                {
                                    loading
                                        ? "Processing..."
                                        : "🚀 Process Website"
                                }
                            </button>

                        </>
                    )
                }

                {
                    processed && (

                        <div className="result-box">

                            <h2>
                                ✅ Website Processed Successfully
                            </h2>

                            <br />

                            <div className="button-group">

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/summary/website"
                                        )
                                    }
                                >
                                    📝 Summary
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/flashcards/website"
                                        )
                                    }
                                >
                                    🧠 Flashcards
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/interview/website"
                                        )
                                    }
                                >
                                    🎯 Interview Questions
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={
                                        processNewWebsite
                                    }
                                >
                                    🔄 Process New Website
                                </button>

                            </div>

                        </div>
                    )
                }

                <br />

                <button
                    className="back-button"
                    onClick={() =>
                        navigate("/dashboard")
                    }
                >
                    ← Back to Dashboard
                </button>

            </div>

        </div>
    );
}