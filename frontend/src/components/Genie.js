import React from "react";
import geniePng from "../assets/genie.png";

/**
 * Animated Genie component with different states:
 * - idle: gentle floating animation
 * - thinking: pulsing with cyan glow
 * - excited: bouncing with green glow (correct guess)
 * - sad: drooping with red tint (wrong guess)
 */
export default function Genie({ state = "idle" }) {
  return (
    <div className={`genie-container genie--${state}`}>
      <div className="genie-glow" />
      <img
        src={geniePng}
        alt="Akinator Genie"
        className="genie-img"
        draggable={false}
      />
    </div>
  );
}
