import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "../App.css";

export default function Register() {

    const navigate = useNavigate();

    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");

    const [loading, setLoading] = useState(false);

    const handleRegister = async () => {

        if (!name || !email || !password) {

            alert("Please fill all fields");
            return;
        }

        try {

            setLoading(true);

            await api.post(
                "/register",
                {
                    name,
                    email,
                    password
                }
            );

            alert("Registration Successful");

            navigate("/");

        } catch (error) {

            console.log(error);

            alert(
                error?.response?.data?.detail ||
                "Registration Failed"
            );

        } finally {

            setLoading(false);
        }
    };

    return (

        <div className="app-container">

            <div className="glass-card">

                <h1 className="main-title">
                    ✨ Create Account
                </h1>

                <p className="subtitle">
                    Join your AI Learning Assistant and start learning smarter.
                </p>

                <input
                    type="text"
                    className="page-input"
                    placeholder="Full Name"
                    value={name}
                    onChange={(e) =>
                        setName(e.target.value)
                    }
                />

                <input
                    type="email"
                    className="page-input"
                    placeholder="Email Address"
                    value={email}
                    onChange={(e) =>
                        setEmail(e.target.value)
                    }
                />

                <input
                    type="password"
                    className="page-input"
                    placeholder="Password"
                    value={password}
                    onChange={(e) =>
                        setPassword(e.target.value)
                    }
                />

                <button
                    className="upload-button"
                    onClick={handleRegister}
                    disabled={loading}
                >
                    {
                        loading
                            ? "Creating Account..."
                            : "🚀 Create Account"
                    }
                </button>

                <br />
                <br />

                <button
                    className="back-button"
                    onClick={() =>
                        navigate("/")
                    }
                >
                    ← Back To Login
                </button>

            </div>

        </div>
    );
}