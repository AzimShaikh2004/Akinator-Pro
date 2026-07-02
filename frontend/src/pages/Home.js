import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import Genie from "../components/Genie";

export default function Home() {
  const navigate = useNavigate();
  const [playerName, setPlayerName] = useState(
    localStorage.getItem("akinator_player") || ""
  );

  const handleStart = () => {
    if (!playerName.trim()) {
      return;
    }
    localStorage.setItem("akinator_player", playerName.trim());
    navigate("/play");
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") handleStart();
  };

  return (
    <div className="page-wrapper fade-in">
      <div className="glass-card glass-card--glow" style={{ padding: "3rem 2.5rem", maxWidth: "520px", width: "100%", textAlign: "center" }}>

        {/* Title */}
        <h1 className="heading-xl" style={{ marginBottom: "0.25rem" }}>
          Akinator Pro
        </h1>
        <p className="text-body" style={{ marginBottom: "1.5rem" }}>
          Think of a character. I'll read your mind.
        </p>

        {/* Genie */}
        <Genie state="idle" />

        {/* Name Input */}
        <div style={{ marginTop: "1.5rem", display: "flex", flexDirection: "column", alignItems: "center", gap: "1rem" }}>
          <input
            id="player-name-input"
            type="text"
            placeholder="Enter your name..."
            value={playerName}
            onChange={(e) => setPlayerName(e.target.value)}
            onKeyDown={handleKeyDown}
            className="input-field"
            autoComplete="off"
            maxLength={30}
          />

          <button
            id="start-game-btn"
            className="btn-primary"
            onClick={handleStart}
            style={{ opacity: playerName.trim() ? 1 : 0.5, pointerEvents: playerName.trim() ? "auto" : "none" }}
          >
            Start Playing
          </button>
        </div>

        {/* Quick links */}
        <div style={{ marginTop: "2rem", display: "flex", justifyContent: "center", gap: "1.5rem" }}>
          <button
            className="nav-link"
            onClick={() => navigate("/leaderboard")}
            style={{ background: "none", border: "none", cursor: "pointer" }}
          >
            Leaderboard
          </button>
        </div>
      </div>

      {/* Stats tagline */}
      <p className="text-caption" style={{ marginTop: "2rem", textAlign: "center" }}>
        Built by Mohammed Azim Ajaz Shaikh
      </p>
    </div>
  );
}
