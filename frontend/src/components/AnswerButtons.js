import React from "react";

const ANSWERS = [
  { value: 1, label: "Yes", className: "answer-btn--yes" },
  { value: 0, label: "No", className: "answer-btn--no" },
  { value: 2, label: "Probably", className: "answer-btn--probably" },
  { value: 3, label: "Probably Not", className: "answer-btn--probably-not" },
  { value: 4, label: "Don't Know", className: "answer-btn--dont-know" },
];

export default function AnswerButtons({ onAnswer, disabled }) {
  return (
    <div className="answer-buttons">
      {ANSWERS.map((ans) => (
        <button
          key={ans.value}
          id={`answer-btn-${ans.value}`}
          className={`answer-btn ${ans.className}`}
          onClick={() => onAnswer(ans.value)}
          disabled={disabled}
          style={{ opacity: disabled ? 0.5 : 1 }}
        >
          {ans.label}
        </button>
      ))}
    </div>
  );
}
