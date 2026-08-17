import React, { useState } from "react";
import "./Login.css";

function Login({ onLogin }) {

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = (e) => {

    e.preventDefault();

    if (
      username === "admin" &&
      password === "admin123"
    ) {

      onLogin();

    } else {

      alert(
        "Invalid username or password"
      );

    }

  };

  return (

    <div className="login-page">

      <div className="login-card">

        <div className="login-logo">
          🤖
        </div>

        <h1>
          AI Support
        </h1>

        <p>
          Agent Login
        </p>

        <form onSubmit={handleLogin}>

          <label>
            Username
          </label>

          <input
            type="text"
            placeholder="Enter username"
            value={username}
            onChange={(e) =>
              setUsername(e.target.value)
            }
          />


          <label>
            Password
          </label>

          <input
            type="password"
            placeholder="Enter password"
            value={password}
            onChange={(e) =>
              setPassword(e.target.value)
            }
          />


          <button type="submit">
            Login
          </button>

        </form>

        <div className="demo-login">

          <small>
            Demo Login
          </small>

          <p>
            Username: <strong>admin</strong>
          </p>

          <p>
            Password: <strong>admin123</strong>
          </p>

        </div>

      </div>

    </div>

  );

}

export default Login;