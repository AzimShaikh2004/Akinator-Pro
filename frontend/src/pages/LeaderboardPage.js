import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../utils/api";

export default function LeaderboardPage() {
  const navigate = useNavigate();
  const [leaderboard, setLeaderboard] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await api.get("/leaderboard");
        setLeaderboard(res.data);
      } catch (err) {
        console.error("Failed to fetch leaderboard:", err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const getRankBadgeClass = (rank) => {
    if (rank === 1) return "rank-badge rank-badge--gold";
    if (rank === 2) return "rank-badge rank-badge--silver";
    if (rank === 3) return "rank-badge rank-badge--bronze";
    return "rank-badge rank-badge--default";
  };

  const getRankEmoji = (rank) => {
    if (rank === 1) return "\uD83E\uDD47";
    if (rank === 2) return "\uD83E\uDD48";
    if (rank === 3) return "\uD83E\uDD49";
    return rank;
  };

  return (
    <div className="page-wrapper fade-in" style={{ paddingTop: "5rem" }}>
      <div className="glass-card glass-card--glow" style={{ padding: "2.5rem 2rem", maxWidth: "600px", width: "100%" }}>

        <div style={{ textAlign: "center", marginBottom: "2rem" }}>
          <h1 className="heading-lg" style={{ marginBottom: "0.25rem" }}>
            Leaderboard
          </h1>
          <p className="text-caption">Top players who outsmarted the genie</p>
        </div>

        {loading ? (
          <div style={{ display: "flex", justifyContent: "center", padding: "2rem" }}>
            <div className="spinner" />
          </div>
        ) : leaderboard.length === 0 ? (
          <div style={{ textAlign: "center", padding: "2rem" }}>
            <p className="text-body">No games played yet. Be the first!</p>
          </div>
        ) : (
          <table className="leaderboard-table">
            <thead>
              <tr>
                <th>Rank</th>
                <th>Player</th>
                <th>Wins</th>
                <th>Games</th>
                <th>Win Rate</th>
              </tr>
            </thead>
            <tbody>
              {leaderboard.map((player) => (
                <tr key={player.rank} className="leaderboard-row">
                  <td>
                    <span className={getRankBadgeClass(player.rank)}>
                      {getRankEmoji(player.rank)}
                    </span>
                  </td>
                  <td style={{ fontWeight: 600 }}>{player.player}</td>
                  <td>
                    <span className="text-gradient" style={{ fontWeight: 700 }}>
                      {player.wins}
                    </span>
                  </td>
                  <td style={{ color: "var(--clr-text-secondary)" }}>
                    {player.games}
                  </td>
                  <td style={{ color: "var(--clr-text-secondary)" }}>
                    {player.win_rate}%
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}

        <div style={{ display: "flex", justifyContent: "center", marginTop: "2rem" }}>
          <button
            className="btn-primary"
            onClick={() => navigate("/")}
          >
            Back to Home
          </button>
        </div>
      </div>
    </div>
  );
}
