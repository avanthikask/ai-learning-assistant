import { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../services/api";
import "../App.css";
import ReactMarkdown from "react-markdown";

export default function Summary() {

    const { sourceType } = useParams();

    const navigate = useNavigate();

    const [summary, setSummary] = useState("");

    const [loading, setLoading] = useState(false);

    const generateSummary = async () => {

        try {

            setLoading(true);

            const response = await api.post(
                `/${sourceType}/summary`
            );

            let formattedSummary =
                response.data.summary;

            formattedSummary =
                formattedSummary
                    .replace(/^#\s/gm, "")
                    .replace(/^##\s/gm, "")
                    .replace(/^###\s/gm, "");

            setSummary(
                formattedSummary
            );

        } catch (error) {

            console.log(error);

            alert(
                "Summary Generation Failed"
            );

        } finally {

            setLoading(false);
        }
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    📝 AI Summary
                </h1>

                <p className="subtitle">
                    Generate a concise AI-powered summary
                    from your uploaded content.
                </p>

                <button
                    className="upload-button"
                    onClick={generateSummary}
                >
                    {
                        loading
                            ? "Generating..."
                            : "✨ Generate Summary"
                    }
                </button>

                <br />
                <br />

                {
                    summary && (

                        <div className="summary-box">

                            <ReactMarkdown>
                                {summary}
                            </ReactMarkdown>

                        </div>
                    )
                }

                <br />

                <button
                    className="back-button"
                    onClick={() =>
                        navigate(-1)
                    }
                >
                    ← Back
                </button>

            </div>

        </div>
    );
}