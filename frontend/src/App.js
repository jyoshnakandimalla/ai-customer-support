import React, { useState } from "react";
import "./App.css";

function App() {
  const [subject, setSubject] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState("");
  const [priority, setPriority] = useState("");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const createTicket = async (e) => {
    e.preventDefault();

    setMessage("");
    setError("");

    if (!subject.trim() || !description.trim()) {
      setError("Please enter both subject and description.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:5000/create-ticket", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          subject: subject,
          description: description,
        }),
      });

      if (!response.ok) {
        throw new Error("Server error");
      }

      const data = await response.json();

      setCategory(data.category || "General");
      setPriority(data.priority || "Medium");

      setMessage(
        data.message || "Ticket created successfully!"
      );

      setSubject("");
      setDescription("");
    } catch (err) {
      console.error("Error:", err);

      setError(
        "Failed to fetch. Please make sure the Flask backend is running on port 5000."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <div className="container">
        <h1>AI Customer Support</h1>

        <p className="subtitle">
          Create a support ticket and let AI classify it automatically.
        </p>

        <form onSubmit={createTicket}>
          <div className="form-group">
            <label>Ticket Subject</label>

            <input
              type="text"
              placeholder="Enter ticket subject"
              value={subject}
              onChange={(e) => setSubject(e.target.value)}
            />
          </div>

          <div className="form-group">
            <label>Ticket Description</label>

            <textarea
              placeholder="Describe your problem..."
              rows="6"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
            />
          </div>

          <button type="submit" disabled={loading}>
            {loading ? "Creating Ticket..." : "Create Ticket"}
          </button>
        </form>

        {message && (
          <div className="success">
            <h3>✓ Ticket Created</h3>
            <p>{message}</p>

            <div className="result">
              <p>
                <strong>Category:</strong>{" "}
                {category}
              </p>

              <p>
                <strong>Priority:</strong>{" "}
                {priority}
              </p>
            </div>
          </div>
        )}

        {error && (
          <div className="error">
            <strong>Error:</strong> {error}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;