import { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import ReactMarkdown from "react-markdown";
import api from "../services/api";
import "../App.css";

export default function Interview() {

    const { sourceType } = useParams();

    const navigate = useNavigate();

    const [difficulty, setDifficulty] =
        useState("Beginner");

    const [questions, setQuestions] =
        useState("");

    const [loading, setLoading] =
        useState(false);

    const generateQuestions = async () => {

        try {

            setLoading(true);

            const response = await api.post(
                `/${sourceType}/interview`,
                {
                    difficulty,
                    previous_questions:
                        questions
                }
            );

            if (questions) {

                setQuestions(
                    questions +
                    "\n\n---\n\n" +
                    response.data.questions
                );

            } else {

                setQuestions(
                    response.data.questions
                );
            }

        } catch (error) {

            console.log(error);

            alert(
                "Question Generation Failed"
            );

        } finally {

            setLoading(false);
        }
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    🎯 {sourceType.toUpperCase()} Interview Questions
                </h1>

                <p className="subtitle">
                    Generate AI-powered interview questions to test your understanding and prepare for technical interviews.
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
                    <option>FAANG</option>
                </select>

                <br />
                <br />

                <button
                    className="upload-button"
                    onClick={generateQuestions}
                    disabled={loading}
                >
                    {
                        loading
                            ? "Generating..."
                            : questions
                                ? "✨ Generate More Questions"
                                : "🚀 Generate Questions"
                    }
                </button>

                <br />
                <br />

                {
                    questions && (

                        <div className="summary-box">

                            <ReactMarkdown>
                                {questions}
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