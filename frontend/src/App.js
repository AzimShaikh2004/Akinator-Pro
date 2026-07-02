import React from "react";
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from "react-router-dom";
import ParticleBackground from "./components/ParticleBackground";
import Home from "./pages/Home";
import Game from "./pages/Game";
import LeaderboardPage from "./pages/LeaderboardPage";

function NavBar() {
  const location = useLocation();
  const isGame = location.pathname === "/play";

  // Hide nav during gameplay for immersion
  if (isGame) return null;

  return (
    <nav className="nav-bar">
      <Link to="/" className="nav-logo">
        Akinator Pro
      </Link>
      <div className="nav-links">
        <Link
          to="/"
          className={`nav-link ${location.pathname === "/" ? "nav-link--active" : ""}`}
        >
          Home
        </Link>
        <Link
          to="/leaderboard"
          className={`nav-link ${location.pathname === "/leaderboard" ? "nav-link--active" : ""}`}
        >
          Leaderboard
        </Link>
      </div>
    </nav>
  );
}

function App() {
  return (
    <Router>
      <div className="app-container">
        <ParticleBackground />
        <NavBar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/play" element={<Game />} />
          <Route path="/leaderboard" element={<LeaderboardPage />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;