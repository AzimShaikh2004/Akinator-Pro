import React, { useMemo } from "react";

const PARTICLE_COUNT = 35;

const COLORS = ["purple", "cyan", "white"];
const SIZES = ["sm", "md", "lg"];

export default function ParticleBackground() {
  const particles = useMemo(() => {
    return Array.from({ length: PARTICLE_COUNT }, (_, i) => {
      const color = COLORS[i % COLORS.length];
      const size = SIZES[Math.floor(Math.random() * SIZES.length)];
      const left = Math.random() * 100;
      const delay = Math.random() * 20;
      const duration = 15 + Math.random() * 25;
      const opacity = 0.3 + Math.random() * 0.5;

      return { id: i, color, size, left, delay, duration, opacity };
    });
  }, []);

  return (
    <>
      {/* Ambient glow orbs */}
      <div className="glow-orb glow-orb--1" />
      <div className="glow-orb glow-orb--2" />
      <div className="glow-orb glow-orb--3" />

      {/* Floating particles */}
      <div className="particle-bg">
        {particles.map((p) => (
          <div
            key={p.id}
            className={`particle particle--${p.size} particle--${p.color}`}
            style={{
              left: `${p.left}%`,
              animationDelay: `${p.delay}s`,
              animationDuration: `${p.duration}s`,
              opacity: p.opacity,
            }}
          />
        ))}
      </div>
    </>
  );
}
