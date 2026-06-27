import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "../App.css";

export default function YoutubeUpload() {

    const navigate = useNavigate();

    const [url, setUrl] = useState("");
    const [loading, setLoading] = useState(false);
    const [processed, setProcessed] = useState(false);

    useEffect(() => {

        const uploaded =
            sessionStorage.getItem(
                "youtube_uploaded"
            );

        const savedUrl =
            sessionStorage.getItem(
                "youtube_url"
            );

        if (
            uploaded === "true" &&
            savedUrl
        ) {

            setProcessed(true);
            setUrl(savedUrl);
        }

    }, []);

    const processYoutube = async () => {

        if (!url) {

            alert(
                "Please enter a YouTube URL"
            );

            return;
        }

        try {

            setLoading(true);

            await api.post(
                `/upload/youtube?url=${encodeURIComponent(url)}`
            );

            sessionStorage.setItem(
                "youtube_uploaded",
                "true"
            );

            sessionStorage.setItem(
                "youtube_url",
                url
            );

            setProcessed(true);

            alert(
                "YouTube Processed Successfully"
            );

        } catch (error) {

            console.log(error);

            alert(
                "YouTube Processing Failed"
            );

        } finally {

            setLoading(false);
        }
    };

    const processNewVideo = () => {

        sessionStorage.removeItem(
            "youtube_uploaded"
        );

        sessionStorage.removeItem(
            "youtube_url"
        );

        setProcessed(false);

        setUrl("");
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    🎥 Learn From YouTube
                </h1>

                <p className="subtitle">
                    Transform YouTube videos into summaries,
                    flashcards and interview preparation.
                </p>

                {
                    !processed && (

                        <>

                            <input
                                type="text"
                                className="page-input"
                                placeholder="https://youtube.com/watch?v=..."
                                value={url}
                                onChange={(e) =>
                                    setUrl(
                                        e.target.value
                                    )
                                }
                            />

                            <button
                                className="upload-button"
                                onClick={processYoutube}
                                disabled={loading}
                            >
                                {
                                    loading
                                        ? "Processing..."
                                        : "🚀 Process Video"
                                }
                            </button>

                        </>
                    )
                }

                {
                    processed && (

                        <div className="result-box">

                            <h2>
                                ✅ Video Processed Successfully
                            </h2>

                            <br />

                            <div className="button-group">

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/summary/youtube"
                                        )
                                    }
                                >
                                    📝 Summary
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/flashcards/youtube"
                                        )
                                    }
                                >
                                    🧠 Flashcards
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/interview/youtube"
                                        )
                                    }
                                >
                                    🎯 Interview Questions
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={
                                        processNewVideo
                                    }
                                >
                                    🔄 Process New Video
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