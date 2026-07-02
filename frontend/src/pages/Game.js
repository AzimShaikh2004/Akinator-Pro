import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import Genie from "../components/Genie";
import AnswerButtons from "../components/AnswerButtons";
import ConfidenceMeter from "../components/ConfidenceMeter";
import QuestionCounter from "../components/QuestionCounter";
import Confetti from "../components/Confetti";
import useGameAPI from "../hooks/useGameAPI";

export default function Game() {
  const navigate = useNavigate();
  const playerName = localStorage.getItem("akinator_player") || "Player";

  const {
    question,
    questionNumber,
    totalQuestions,
    confidence,
    guess,
    guessImage,
    isConfirming,
    gameOver,
    loading,
    error,
    startGame,
    sendAnswer,
    confirmGuess,
    teachCharacter,
    endSession,
  } = useGameAPI();

  const [genieState, setGenieState] = useState("idle");
  const [showConfetti, setShowConfetti] = useState(false);
  const [result, setResult] = useState(null); // "correct" | "wrong" | null
  const [teaching, setTeaching] = useState(false);
  const [newCharName, setNewCharName] = useState("");
  const [questionKey, setQuestionKey] = useState(0);

  // Start game on mount
  useEffect(() => {
    if (!localStorage.getItem("akinator_player")) {
      navigate("/");
      return;
    }
    startGame();
    return () => {
      endSession();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Update genie state based on game state
  useEffect(() => {
    if (loading) {
      setGenieState("thinking");
    } else if (result === "correct") {
      setGenieState("excited");
    } else if (result === "wrong") {
      setGenieState("sad");
    } else if (isConfirming) {
      setGenieState("excited");
    } else {
      setGenieState("idle");
    }
  }, [loading, result, isConfirming]);

  const handleAnswer = async (answer) => {
    await sendAnswer(answer);
    setQuestionKey((k) => k + 1);
  };

  const handleConfirm = async (correct) => {
    const res = await confirmGuess(correct, playerName);
    setResult(res);

    if (res === "correct") {
      setShowConfetti(true);
      new Audio("https://cdn.pixabay.com/download/audio/2021/08/04/audio_0625c1539c.mp3").play().catch(e => console.log(e));
    } else if (res === "wrong") {
      setTeaching(true);
      new Audio("https://cdn.pixabay.com/download/audio/2021/08/04/audio_c6ccf3232f.mp3").play().catch(e => console.log(e));
    }
  };

  const handleTeach = async () => {
    if (!newCharName.trim()) return;
    await teachCharacter(newCharName.trim());
    setTeaching(false);
    setResult("taught");
  };

  const handlePlayAgain = () => {
    setResult(null);
    setShowConfetti(false);
    setTeaching(false);
    setNewCharName("");
    setQuestionKey(0);
    startGame();
  };

  const handleGoHome = () => {
    endSession();
    navigate("/");
  };

  return (
    <div className="page-wrapper fade-in" style={{ paddingTop: "5rem" }}>
      <Confetti active={showConfetti} />

      <div className="glass-card glass-card--glow" style={{ padding: "2rem 2rem", maxWidth: "560px", width: "100%", textAlign: "center" }}>

        {/* Player greeting */}
        <p className="text-caption" style={{ marginBottom: "0.5rem" }}>
          Playing as <strong style={{ color: "var(--clr-primary-300)" }}>{playerName}</strong>
        </p>

        {/* Question counter */}
        {!gameOver && !isConfirming && questionNumber > 0 && (
          <div style={{ display: "flex", justifyContent: "center" }}>
            <QuestionCounter current={questionNumber} total={totalQuestions} />
          </div>
        )}

        {/* Genie */}
        <Genie state={genieState} />

        {/* Error display */}
        {error && (
          <div style={{
            background: "rgba(239, 68, 68, 0.1)",
            border: "1px solid rgba(239, 68, 68, 0.3)",
            borderRadius: "var(--radius-md)",
            padding: "0.75rem 1rem",
            marginBottom: "1rem",
            color: "#fca5a5",
            fontSize: "0.9rem"
          }}>
            {error}
          </div>
        )}

        {/* === QUESTION STATE === */}
        {!isConfirming && !gameOver && !loading && (
          <div className="question-card" key={questionKey}>
            <p className="question-text">{question}</p>
          </div>
        )}

        {/* Loading indicator */}
        {loading && (
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: "0.75rem", margin: "1rem 0" }}>
            <div className="spinner" />
            <p className="text-caption">Thinking...</p>
          </div>
        )}

        {/* Answer Buttons */}
        {!isConfirming && !gameOver && (
          <AnswerButtons onAnswer={handleAnswer} disabled={loading} />
        )}

        {/* Confidence Meter */}
        {!gameOver && confidence > 0 && (
          <ConfidenceMeter value={confidence} />
        )}

        {/* === GUESS CONFIRMATION === */}
        {isConfirming && !gameOver && (
          <div className="guess-reveal" style={{ marginTop: "1rem" }}>
            <p className="heading-md" style={{ marginBottom: "0.5rem" }}>
              I think your character is...
            </p>

            {guessImage && (
              <img
                src={guessImage}
                alt={guess}
                className="guess-image"
                onError={(e) => { e.target.style.display = "none"; }}
              />
            )}

            <p className="guess-name">{guess}</p>

            <p className="text-body" style={{ margin: "1rem 0" }}>
              Am I right?
            </p>

            <div style={{ display: "flex", justifyContent: "center", gap: "1rem" }}>
              <button
                id="confirm-yes-btn"
                className="answer-btn answer-btn--yes"
                onClick={() => handleConfirm(true)}
              >
                Yes!
              </button>
              <button
                id="confirm-no-btn"
                className="answer-btn answer-btn--no"
                onClick={() => handleConfirm(false)}
              >
                No
              </button>
            </div>
          </div>
        )}

        {/* === RESULT: CORRECT === */}
        {result === "correct" && (
          <div className="slide-up" style={{ marginTop: "1rem" }}>
            <p className="heading-lg" style={{ marginBottom: "0.5rem" }}>
              I knew it!
            </p>
            <p className="text-body">The Genie never fails. Well... almost never.</p>

            {guessImage && (
              <img
                src={guessImage}
                alt={guess}
                className="guess-image"
                onError={(e) => { e.target.style.display = "none"; }}
              />
            )}
            <p className="guess-name">{guess}</p>
          </div>
        )}

        {/* === RESULT: WRONG + TEACH === */}
        {result === "wrong" && teaching && (
          <div className="teach-section" style={{ marginTop: "1rem" }}>
            <p className="heading-md" style={{ marginBottom: "0.5rem" }}>
              I was wrong!
            </p>
            <p className="text-body" style={{ marginBottom: "1rem" }}>
              Who were you thinking of? Help me learn!
            </p>

            <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: "0.75rem" }}>
              <input
                id="teach-character-input"
                type="text"
                placeholder="Character name..."
                value={newCharName}
                onChange={(e) => setNewCharName(e.target.value)}
                className="input-field"
                onKeyDown={(e) => e.key === "Enter" && handleTeach()}
                autoFocus
                maxLength={100}
              />
              <button
                id="teach-btn"
                className="btn-primary"
                onClick={handleTeach}
                style={{ opacity: newCharName.trim() ? 1 : 0.5 }}
              >
                Teach Me
              </button>
            </div>
          </div>
        )}

        {/* === RESULT: TAUGHT === */}
        {result === "taught" && (
          <div className="slide-up" style={{ marginTop: "1rem" }}>
            <p className="heading-md" style={{ marginBottom: "0.5rem" }}>
              Thanks for teaching me!
            </p>
            <p className="text-body">
              I'll remember that character next time.
            </p>
          </div>
        )}

        {/* === PLAY AGAIN / HOME === */}
        {(result === "correct" || result === "taught") && (
          <div style={{ display: "flex", justifyContent: "center", gap: "1rem", marginTop: "2rem" }}>
            <button
              id="play-again-btn"
              className="btn-primary"
              onClick={handlePlayAgain}
            >
              Play Again
            </button>
            <button
              className="btn-secondary"
              onClick={handleGoHome}
            >
              Home
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
