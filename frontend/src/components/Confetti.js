import React, { useEffect, useState, useMemo } from "react";

const CONFETTI_COLORS = [
  "#7c3aed", "#06b6d4", "#22c55e", "#f59e0b",
  "#ec4899", "#3b82f6", "#f97316", "#a855f7",
];

function ConfettiPiece({ color, left, delay, duration, size }) {
  return (
    <div
      className="confetti-piece"
      style={{
        left: `${left}%`,
        animationDelay: `${delay}s`,
        animationDuration: `${duration}s`,
        width: `${size}px`,
        height: `${size * 0.4}px`,
        backgroundColor: color,
        borderRadius: "2px",
        transform: `rotate(${Math.random() * 360}deg)`,
      }}
    />
  );
}

export default function Confetti({ active }) {
  const [show, setShow] = useState(false);

  useEffect(() => {
    if (active) {
      setShow(true);
      const timer = setTimeout(() => setShow(false), 4000);
      return () => clearTimeout(timer);
    }
  }, [active]);

  const pieces = useMemo(() => {
    return Array.from({ length: 60 }, (_, i) => ({
      id: i,
      color: CONFETTI_COLORS[i % CONFETTI_COLORS.length],
      left: Math.random() * 100,
      delay: Math.random() * 1.5,
      duration: 2 + Math.random() * 2,
      size: 8 + Math.random() * 10,
    }));
  }, []);

  if (!show) return null;

  return (
    <div className="confetti-container">
      {pieces.map((p) => (
        <ConfettiPiece key={p.id} {...p} />
      ))}
    </div>
  );
}
