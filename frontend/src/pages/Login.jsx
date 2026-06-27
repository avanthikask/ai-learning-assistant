import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "../App.css";

export default function Login() {

    const navigate = useNavigate();

    const [email, setEmail] =
        useState("");

    const [password, setPassword] =
        useState("");

    const handleLogin = async () => {

        try {

            await api.post(
                "/login",
                {
                    email,
                    password
                }
            );

            alert(
                "Login Successful"
            );

            navigate(
                "/dashboard"
            );

        } catch (error) {

            console.log(error);

            alert(
                "Login Failed"
            );
        }
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    ✨ Welcome Back
                </h1>

                <p className="subtitle">
                    Sign in to continue your AI learning journey.
                </p>

                <input
                    type="email"
                    className="page-input"
                    placeholder="Email Address"
                    value={email}
                    onChange={(e) =>
                        setEmail(
                            e.target.value
                        )
                    }
                />

                <input
                    type="password"
                    className="page-input"
                    placeholder="Password"
                    value={password}
                    onChange={(e) =>
                        setPassword(
                            e.target.value
                        )
                    }
                />

                <button
                    className="upload-button"
                    onClick={handleLogin}
                >
                    🚀 Login
                </button>

                <br />
                <br />

                <button
                    className="back-button"
                    onClick={() =>
                        navigate(
                            "/register"
                        )
                    }
                >
                    Create Account
                </button>

            </div>

        </div>
    );
}