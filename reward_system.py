import os
import json
import difflib

def read_text(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read().strip()

def compute_similarity(text1, text2):
    seq = difflib.SequenceMatcher(None, text1, text2)
    return round(seq.ratio(), 4)  # Score between 0 and 1

def main():
    # File paths
    original_path = "chapter_sample.txt"
    rewritten_path = "chapter_sample_rewritten.txt"
    final_path = "chapter_sample_final.txt"

    # Read all three versions
    original = read_text(original_path)
    rewritten = read_text(rewritten_path)
    final = read_text(final_path)

    # Compute similarity scores
    rewritten_score = compute_similarity(original, rewritten)
    final_score = compute_similarity(original, final)

    # Display comparison
    print("\n📄 Original Text:\n")
    print(original)
    print("\n✍️ Rewritten Version (Score:", rewritten_score, "):\n")
    print(rewritten)
    print("\n📘 Final Version (Score:", final_score, "):\n")
    print(final)

    # Save reward log
    reward_log = {
        "rewritten_score": rewritten_score,
        "final_score": final_score
    }

    with open("reward_log.json", "w", encoding="utf-8") as f:
        json.dump(reward_log, f, indent=4)

    print("\n✅ Scores saved to: reward_log.json")

if __name__ == "__main__":
    main()
