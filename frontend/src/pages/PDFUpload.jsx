import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "../App.css";

export default function PDFUpload() {

    const navigate = useNavigate();

    const [file, setFile] = useState(null);

    const [loading, setLoading] =
        useState(false);

    const [uploaded, setUploaded] =
        useState(false);

    useEffect(() => {

        const uploadedStatus =
            localStorage.getItem(
                "pdf_uploaded"
            );

        if (
            uploadedStatus === "true"
        ) {

            setUploaded(true);
        }

    }, []);

    const uploadPDF = async () => {

        if (!file) {

            alert(
                "Please select a PDF"
            );

            return;
        }

        try {

            setLoading(true);

            const formData =
                new FormData();

            formData.append(
                "file",
                file
            );

            await api.post(
                "/upload/pdf",
                formData,
                {
                    headers: {
                        "Content-Type":
                            "multipart/form-data"
                    }
                }
            );

            localStorage.setItem(
                "pdf_uploaded",
                "true"
            );

            setUploaded(true);

            alert(
                "PDF Uploaded Successfully"
            );

        } catch (error) {

            console.log(error);

            alert(
                "PDF Upload Failed"
            );

        } finally {

            setLoading(false);
        }
    };

    const processNewPDF = () => {

        localStorage.removeItem(
            "pdf_uploaded"
        );

        setUploaded(false);

        setFile(null);
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    📄 Learn From PDF
                </h1>

                <p className="subtitle">
                    Transform PDFs into summaries,
                    flashcards and interview preparation.
                </p>

                {
                    !uploaded && (

                        <>

                            <input
                                type="file"
                                accept=".pdf"
                                className="page-input"
                                onChange={(e) =>
                                    setFile(
                                        e.target.files[0]
                                    )
                                }
                            />

                            <button
                                className="upload-button"
                                onClick={uploadPDF}
                                disabled={loading}
                            >
                                {
                                    loading
                                        ? "Uploading..."
                                        : "🚀 Upload PDF"
                                }
                            </button>

                        </>
                    )
                }

                {
                    uploaded && (

                        <div className="result-box">

                            <h2>
                                ✅ PDF Uploaded Successfully
                            </h2>

                            <br />

                            <div className="button-group">

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/summary/pdf"
                                        )
                                    }
                                >
                                    📝 Summary
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/flashcards/pdf"
                                        )
                                    }
                                >
                                    🧠 Flashcards
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={() =>
                                        navigate(
                                            "/interview/pdf"
                                        )
                                    }
                                >
                                    🎯 Interview Questions
                                </button>

                                <button
                                    className="ai-button"
                                    onClick={
                                        processNewPDF
                                    }
                                >
                                    🔄 Process New PDF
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