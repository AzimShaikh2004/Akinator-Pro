import React from "react";

export default function QuestionCounter({ current, total }) {
  return (
    <div className="question-counter">
      <span className="question-counter__number">Q{current}</span>
      <span className="question-counter__label">of ~{total}</span>
    </div>
  );
}
