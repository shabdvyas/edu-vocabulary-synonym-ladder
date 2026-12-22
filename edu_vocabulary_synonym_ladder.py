"""Vocabulary Synonym Ladder - climb from plain words to precise ones."""
import random

# Each ladder runs mild -> strong; every rung: (word, shade of meaning)
LADDERS = {
    "happy": [("pleased", "quietly satisfied"), ("glad", "warmly happy"),
              ("delighted", "very pleased"), ("thrilled", "excited and happy"),
              ("ecstatic", "overwhelmingly joyful")],
    "big": [("large", "above average size"), ("huge", "very large"),
            ("enormous", "extremely large"), ("gigantic", "like a giant"),
            ("colossal", "immense, awe-inspiring")],
    "sad": [("down", "low in spirits"), ("gloomy", "darkly sad"),
            ("miserable", "deeply unhappy"), ("heartbroken", "grief-stricken"),
            ("devastated", "completely shattered")],
    "say": [("mention", "say briefly"), ("state", "say formally"),
            ("declare", "say with confidence"), ("proclaim", "announce publicly"),
            ("exclaim", "cry out suddenly")],
    "walk": [("stroll", "walk leisurely"), ("stride", "walk with long steps"),
             ("march", "walk in step, purposefully"),
             ("trudge", "walk wearily"), ("trek", "walk a long, hard journey")],
    "smart": [("bright", "quick to learn"), ("clever", "skilful and quick"),
              ("intelligent", "able to reason well"),
              ("brilliant", "exceptionally intelligent"),
              ("genius-level", "extraordinarily gifted")],
}
ANTONYMS = {"happy": "sad", "big": "small", "sad": "happy", "smart": "foolish"}


def ladder(base):
    if base not in LADDERS:
        raise KeyError(f"no ladder for {base!r}; try {sorted(LADDERS)}")
    return LADDERS[base]


def rung_of(base, word):
    """1-based intensity rank of a synonym on its ladder, or None."""
    for index, (synonym, _) in enumerate(ladder(base), start=1):
        if synonym == word:
            return index
    return None


def stronger_than(base, word):
    rank = rung_of(base, word)
    if rank is None:
        raise ValueError(f"{word!r} is not on the {base!r} ladder")
    return [synonym for synonym, _ in ladder(base)[rank:]]


def pick_for_intensity(base, intensity):
    """intensity 1 (mildest) .. 5 (strongest)."""
    rungs = ladder(base)
    if not 1 <= intensity <= len(rungs):
        raise ValueError(f"intensity must be 1..{len(rungs)}")
    return rungs[intensity - 1]


def upgrade_sentence(sentence, base, intensity):
    """Replace the plain base word with a stronger synonym."""
    word, _ = pick_for_intensity(base, intensity)
    if base not in sentence:
        raise ValueError(f"{base!r} not found in sentence")
    return sentence.replace(base, word, 1)


def show_ladder(base):
    lines = [f"Ladder for '{base}' (mild -> strong):"]
    for index, (word, shade) in enumerate(ladder(base), start=1):
        lines.append(f"  {index}. {'#' * index:<5} {word:<14} {shade}")
    return "\n".join(lines)


def make_quiz(count=6, seed=4):
    rng = random.Random(seed)
    quiz = []
    for _ in range(count):
        base = rng.choice(sorted(LADDERS))
        rungs = ladder(base)
        index = rng.randrange(len(rungs))
        word, shade = rungs[index]
        kind = rng.choice(["meaning", "stronger", "rank"])
        if kind == "meaning":
            quiz.append((f"Which '{base}' synonym means '{shade}'?", word))
        elif kind == "stronger" and index < len(rungs) - 1:
            quiz.append((f"Name a stronger synonym than '{word}' ({base} ladder).",
                         rungs[index + 1][0]))
        else:
            quiz.append((f"On the '{base}' ladder, what rank (1-5) is '{word}'?",
                         str(index + 1)))
    return quiz


def grade(quiz, answers):
    results = [(q, given, expected,
                given.strip().lower() == expected.lower())
               for (q, expected), given in zip(quiz, answers)]
    return sum(1 for *_, ok in results if ok), results


def word_bank():
    return {base: [word for word, _ in rungs] for base, rungs in LADDERS.items()}


def demo():
    for base in ["happy", "walk"]:
        print(show_ladder(base))
        print()
    print("Stronger than 'glad':", stronger_than("happy", "glad"))
    print("Intensity 4 for 'big':", pick_for_intensity("big", 4))
    sentence = "The big elephant walked past, and the crowd felt happy."
    print("Original:", sentence)
    upgraded = upgrade_sentence(sentence, "big", 3)
    upgraded = upgrade_sentence(upgraded, "happy", 4)
    print("Upgraded:", upgraded)
    print("Antonyms:", ANTONYMS)
    print("Word bank sizes:", {k: len(v) for k, v in word_bank().items()})
    quiz = make_quiz()
    simulated = [answer if i != 3 else "unknown" for i, (_, answer) in enumerate(quiz)]
    score, results = grade(quiz, simulated)
    print("\nSample quiz (simulated learner):")
    for question, given, expected, ok in results:
        print(f"  {'OK ' if ok else 'MISS'} {question} gave {given}, answer {expected}")
    print(f"Score: {score}/{len(quiz)}")


if __name__ == "__main__":
    demo()
