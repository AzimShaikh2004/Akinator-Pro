import React from "react";

export default function ConfidenceMeter({ value = 0 }) {
  const circumference = 2 * Math.PI * 40; // radius = 40
  const offset = circumference - (value / 100) * circumference;

  return (
    <div className="confidence-meter">
      <div className="confidence-ring">
        <svg viewBox="0 0 100 100">
          <defs>
            <linearGradient id="confidenceGradient" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stopColor="#7c3aed" />
              <stop offset="50%" stopColor="#3b82f6" />
              <stop offset="100%" stopColor="#06b6d4" />
            </linearGradient>
          </defs>
          <circle
            className="confidence-ring__bg"
            cx="50"
            cy="50"
            r="40"
          />
          <circle
            className="confidence-ring__fill"
            cx="50"
            cy="50"
            r="40"
            style={{ strokeDashoffset: offset }}
          />
        </svg>
        <span className="confidence-ring__text">{value}%</span>
      </div>
      <span className="confidence-label">Confidence</span>
    </div>
  );
}
