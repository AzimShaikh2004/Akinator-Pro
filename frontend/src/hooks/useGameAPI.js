import { useState, useCallback } from "react";
import api from "../utils/api";

export default function useGameAPI() {
  const [sessionId, setSessionId] = useState(null);
  const [question, setQuestion] = useState("");
  const [questionId, setQuestionId] = useState(null);
  const [questionNumber, setQuestionNumber] = useState(0);
  const [totalQuestions, setTotalQuestions] = useState(0);
  const [confidence, setConfidence] = useState(0);
  const [guess, setGuess] = useState(null);
  const [guessImage, setGuessImage] = useState(null);
  const [isConfirming, setIsConfirming] = useState(false);
  const [gameOver, setGameOver] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const startGame = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await api.get("/start");
      setSessionId(res.data.session_id);
      setQuestion(res.data.question);
      setQuestionId(res.data.question_id);
      setQuestionNumber(res.data.question_number);
      setTotalQuestions(res.data.total_questions);
      setConfidence(0);
      setGuess(null);
      setGuessImage(null);
      setIsConfirming(false);
      setGameOver(false);
      return true;
    } catch (err) {
      setError(err.message);
      return false;
    } finally {
      setLoading(false);
    }
  }, []);

  const sendAnswer = useCallback(
    async (answer) => {
      if (!sessionId || gameOver) return;

      setLoading(true);
      setError(null);
      try {
        const res = await api.post("/answer", {
          session_id: sessionId,
          question_id: questionId,
          answer: answer,
        });

        setConfidence(res.data.confidence || 0);
        setQuestionNumber(res.data.question_number || questionNumber);

        if (res.data.confirm) {
          setGuess(res.data.guess);
          setGuessImage(res.data.image);
          setIsConfirming(true);
        } else {
          setQuestion(res.data.question);
          setQuestionId(res.data.question_id);
          setTotalQuestions(res.data.total_questions || totalQuestions);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    },
    [sessionId, questionId, gameOver, questionNumber, totalQuestions]
  );

  const confirmGuess = useCallback(
    async (correct, playerName) => {
      setError(null);
      try {
        // Update leaderboard
        await api.post("/leaderboard", {
          player: playerName,
          win: correct,
        });

        if (correct) {
          setGameOver(true);
          return "correct";
        } else {
          setIsConfirming(false);
          setGuess(null);
          setGuessImage(null);
          setGameOver(true);
          return "wrong";
        }
      } catch (err) {
        setError(err.message);
        return "error";
      }
    },
    []
  );

  const teachCharacter = useCallback(async (name, description) => {
    setError(null);
    try {
      await api.post("/teach", {
        name: name,
        description: description || "User-taught character",
      });
      return true;
    } catch (err) {
      setError(err.message);
      return false;
    }
  }, []);

  const endSession = useCallback(async () => {
    if (sessionId) {
      try {
        await api.post(`/end/${sessionId}`);
      } catch {
        // ignore cleanup errors
      }
    }
    setSessionId(null);
  }, [sessionId]);

  const fetchLeaderboard = useCallback(async () => {
    try {
      const res = await api.get("/leaderboard");
      return res.data;
    } catch (err) {
      setError(err.message);
      return [];
    }
  }, []);

  return {
    // State
    sessionId,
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

    // Actions
    startGame,
    sendAnswer,
    confirmGuess,
    teachCharacter,
    endSession,
    fetchLeaderboard,
    setError,
    setGameOver,
  };
}
