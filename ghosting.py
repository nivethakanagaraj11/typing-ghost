import json
import random
import time
from pathlib import Path

SENTENCES = [
    "The quick brown fox jumps over the lazy dog.",
    "Practice makes progress, one word at a time.",
    "Small steps every day lead to big results.",
    "Consistency beats intensity when you are learning.",
    "Type slowly at first, then let your speed grow.",
]
SAVE_FILE = Path("best_run.json")

def load_best():
    if SAVE_FILE.exists():
        return json.loads(SAVE_FILE.read_text())
    return None

def save_best(run):
    SAVE_FILE.write_text(json.dumps(run, indent=2))

def edit_distance(a, b):
    # Minimum number of insertions, deletions, and substitutions
    # needed to turn string a into string b (Levenshtein distance).
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        current = [i]
        for j, cb in enumerate(b, start=1):
            cost = 0 if ca == cb else 1
            current.append(min(
                previous[j] + 1,         # delete from typed text
                current[j - 1] + 1,      # insert into typed text
                previous[j - 1] + cost,  # substitute a character
            ))
        previous = current
    return previous[-1]

def main():
    sentence = random.choice(SENTENCES)
    best = load_best()

    print("=== Typing Ghost ===")
    if best:
        print(f"Ghost to beat: {best['wpm']} WPM ({best['accuracy']}% accuracy)")

    print("\nType this sentence:\n")
    print(sentence)
    input("\nPress Enter when you're ready...")

    start = time.time()
    typed = input("> ")
    seconds = time.time() - start
    minutes = max(seconds, 0.01) / 60

    errors = edit_distance(typed, sentence)
    accuracy = round(max(0, 100 * (1 - errors / len(sentence))), 1)
    # Standard net WPM: 5 characters = 1 word, minus errors, per minute.
    net_wpm = round(max(0, (len(typed) / 5 - errors) / minutes))

    print(f"\nSpeed: {net_wpm} WPM | Accuracy: {accuracy}% | Errors: {errors} | Time: {seconds:.1f}s")

    if best is None or net_wpm > best["wpm"]:
        save_best({"wpm": net_wpm, "accuracy": accuracy})
        print("New best! The ghost has been updated.")
    else:
        print(f"The ghost wins this time. Your best is {best['wpm']} WPM.")

if _name_ == "_main_":
    main()
