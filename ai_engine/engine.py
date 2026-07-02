import math
from collections import defaultdict


class AkinatorEngine:
    """
    Bayesian inference engine for the Akinator guessing game.

    Uses probabilistic reasoning to narrow down characters by asking
    questions that maximize information gain (entropy reduction).
    """

    # Answer codes
    YES = 1
    NO = 0
    PROBABLY = 2
    PROBABLY_NOT = 3
    DONT_KNOW = 4

    # Likelihood weights for each answer match scenario
    LIKELIHOOD = {
        "exact_match": 0.92,
        "close_match": 0.70,       # e.g., answered "Probably" and expected "Yes"
        "neutral": 0.50,           # Don't Know / no data
        "close_mismatch": 0.25,    # e.g., answered "Probably Not" and expected "Yes"
        "exact_mismatch": 0.05,
    }

    # Guess confidence thresholds
    INITIAL_THRESHOLD = 0.65
    MIN_THRESHOLD = 0.40
    THRESHOLD_DECAY_AFTER = 12  # start lowering threshold after this many questions

    def __init__(self, characters, answers, questions):

        self.characters = characters
        self.answers = answers
        self.questions = questions
        self.asked_questions = set()
        self.answer_history = []

        # Uniform prior — every character equally likely
        n = len(characters)
        self.scores = defaultdict(float)

        for char in characters:
            self.scores[char["id"]] = 1.0 / n if n > 0 else 0


    # -----------------------------------
    # Calculate likelihood of a character
    # given the player's answer
    # -----------------------------------
    def _likelihood(self, expected_answer, player_answer):
        """
        Returns P(player_answer | character) based on how close
        the player's answer matches the character's known answer.
        Returns a normalized probability.
        """
        
        def get_raw_weight(exp, ans):
            if exp is None:
                return self.LIKELIHOOD["neutral"]
            if exp == ans:
                return self.LIKELIHOOD["exact_match"]
            
            close_pairs = {
                (self.YES, self.PROBABLY),
                (self.PROBABLY, self.YES),
                (self.NO, self.PROBABLY_NOT),
                (self.PROBABLY_NOT, self.NO),
            }
            if (exp, ans) in close_pairs:
                return self.LIKELIHOOD["close_match"]
                
            if ans == self.DONT_KNOW:
                return self.LIKELIHOOD["neutral"]
                
            close_mismatch_pairs = {
                (self.YES, self.PROBABLY_NOT),
                (self.PROBABLY, self.NO),
                (self.NO, self.PROBABLY),
                (self.PROBABLY_NOT, self.YES),
            }
            if (exp, ans) in close_mismatch_pairs:
                return self.LIKELIHOOD["close_mismatch"]
                
            return self.LIKELIHOOD["exact_mismatch"]
            
        # Calculate raw weights for all possible answers
        all_answers = [self.YES, self.NO, self.PROBABLY, self.PROBABLY_NOT, self.DONT_KNOW]
        total_weight = sum(get_raw_weight(expected_answer, ans) for ans in all_answers)
        
        # Return normalized likelihood
        return get_raw_weight(expected_answer, player_answer) / total_weight


    # -----------------------------------
    # Update probabilities after answer
    # -----------------------------------
    def answer(self, question_id, player_answer):
        """
        Bayesian update: P(char | answer) ∝ P(answer | char) × P(char)
        """

        self.asked_questions.add(question_id)
        self.answer_history.append((question_id, player_answer))

        new_scores = defaultdict(float)

        for char in self.characters:

            char_id = char["id"]
            prior = self.scores[char_id]

            expected = self.answers.get((char_id, question_id))
            likelihood = self._likelihood(expected, player_answer)

            new_scores[char_id] = prior * likelihood

        # Normalize
        total = sum(new_scores.values())

        if total == 0:
            # Avoid division by zero — keep old scores
            return

        for k in new_scores:
            new_scores[k] /= total

        self.scores = new_scores


    # -----------------------------------
    # Select best question (max info gain)
    # -----------------------------------
    def best_question(self):
        """
        Picks the question that maximizes expected information gain
        (expected reduction in entropy of the probability distribution).
        """

        current_entropy = self._entropy(self.scores)

        best_q = None
        best_gain = -1

        for q in self.questions:

            qid = q["id"]

            if qid in self.asked_questions:
                continue

            # Simulate each possible answer and compute expected entropy
            expected_entropy = 0

            for possible_answer in [self.YES, self.NO, self.PROBABLY, self.PROBABLY_NOT, self.DONT_KNOW]:

                # Compute posterior for this hypothetical answer
                hypothetical_scores = {}
                total = 0

                for char in self.characters:
                    char_id = char["id"]
                    expected = self.answers.get((char_id, qid))
                    lk = self._likelihood(expected, possible_answer)
                    score = self.scores[char_id] * lk
                    hypothetical_scores[char_id] = score
                    total += score

                if total == 0:
                    continue

                # Normalize
                for k in hypothetical_scores:
                    hypothetical_scores[k] /= total

                # Weight by probability of this answer occurring
                p_answer = sum(
                    self.scores[char["id"]] * self._likelihood(
                        self.answers.get((char["id"], qid)), possible_answer
                    )
                    for char in self.characters
                )

                expected_entropy += p_answer * self._entropy(hypothetical_scores)

            info_gain = current_entropy - expected_entropy

            if info_gain > best_gain:
                best_gain = info_gain
                best_q = q

        return best_q


    # -----------------------------------
    # Calculate entropy of distribution
    # -----------------------------------
    def _entropy(self, scores):
        """Shannon entropy of the probability distribution."""

        entropy = 0

        for p in scores.values():
            if p > 0:
                entropy -= p * math.log2(p)

        return entropy


    # -----------------------------------
    # Guess character (with dynamic threshold)
    # -----------------------------------
    def guess(self):
        """
        Returns the top character if its probability exceeds the
        dynamic threshold. Threshold decreases after many questions
        to avoid infinite question loops.
        """

        best_char = None
        best_prob = 0

        for char in self.characters:
            prob = self.scores[char["id"]]
            if prob > best_prob:
                best_prob = prob
                best_char = char

        # Dynamic threshold: lower it as more questions are asked
        questions_asked = len(self.asked_questions)
        threshold = self.INITIAL_THRESHOLD

        if questions_asked > self.THRESHOLD_DECAY_AFTER:
            decay = (questions_asked - self.THRESHOLD_DECAY_AFTER) * 0.03
            threshold = max(self.MIN_THRESHOLD, self.INITIAL_THRESHOLD - decay)

        if best_prob >= threshold:
            return best_char

        return None


    # -----------------------------------
    # Force guess (when out of questions)
    # -----------------------------------
    def force_guess(self):
        """Returns the top character regardless of confidence."""

        best_char = None
        best_prob = 0

        for char in self.characters:
            prob = self.scores[char["id"]]
            if prob > best_prob:
                best_prob = prob
                best_char = char

        return best_char


    # -----------------------------------
    # Get top N candidates
    # -----------------------------------
    def get_top_candidates(self, n=5):
        """Returns the top N most likely characters."""

        sorted_chars = sorted(
            self.characters,
            key=lambda c: self.scores[c["id"]],
            reverse=True,
        )

        return [
            {
                "name": c["name"],
                "image": c.get("image"),
                "probability": round(self.scores[c["id"]] * 100, 1),
            }
            for c in sorted_chars[:n]
        ]


    # -----------------------------------
    # Confidence (percentage)
    # -----------------------------------
    def confidence(self):
        """Returns current confidence as integer percentage."""

        if not self.scores:
            return 0

        best_prob = max(self.scores.values())
        return int(best_prob * 100)


    # -----------------------------------
    # Reset engine
    # -----------------------------------
    def reset(self):
        """Reset the engine for a new game."""

        self.asked_questions = set()
        self.answer_history = []

        n = len(self.characters)
        self.scores = defaultdict(float)

        for char in self.characters:
            self.scores[char["id"]] = 1.0 / n if n > 0 else 0