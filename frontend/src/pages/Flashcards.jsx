import { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import ReactMarkdown from "react-markdown";

import api from "../services/api";
import "../App.css";

export default function Flashcards() {

    const { sourceType } = useParams();

    const navigate = useNavigate();

    const [difficulty, setDifficulty] =
        useState("Beginner");

    const [flashcards, setFlashcards] =
        useState("");

    const [loading, setLoading] =
        useState(false);

    const generateFlashcards = async () => {

        try {

            setLoading(true);

            const response = await api.post(
                `/${sourceType}/flashcards`,
                {
                    difficulty,
                    previous_flashcards:
                        flashcards
                }
            );

            if (flashcards) {

                setFlashcards(
                    flashcards +
                    "\n\n---\n\n" +
                    response.data.flashcards
                );

            } else {

                setFlashcards(
                    response.data.flashcards
                );
            }

        } catch (error) {

            console.log(error);

            alert(
                "Flashcard Generation Failed"
            );

        } finally {

            setLoading(false);
        }
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    🧠 {sourceType.toUpperCase()} Flashcards
                </h1>

                <p className="subtitle">
                    Generate AI-powered flashcards for revision and interview preparation.
                </p>

                <select
                    className="difficulty-select"
                    value={difficulty}
                    onChange={(e) =>
                        setDifficulty(
                            e.target.value
                        )
                    }
                >
                    <option>Beginner</option>
                    <option>Intermediate</option>
                    <option>Advanced</option>
                    <option>Interview</option>
                </select>

                <br />
                <br />

                <button
                    className="upload-button"
                    onClick={generateFlashcards}
                    disabled={loading}
                >
                    {
                        loading
                            ? "Generating..."
                            : flashcards
                                ? "✨ Generate More"
                                : "🚀 Generate Flashcards"
                    }
                </button>

                <br />
                <br />

                {
                    flashcards && (

                        <div className="summary-box">

                            <ReactMarkdown>
                                {flashcards}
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