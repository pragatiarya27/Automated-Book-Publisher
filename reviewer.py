# ai_writer/reviewer.py
# reviewer.py

# ai_reviewer/reviewer.py

def ai_review_chapter(rewritten_text: str) -> str:
    """
    Simulates AI-based review of the rewritten chapter.
    This mock version improves word flow and adds light grammar correction.
    """
    review_fixes = {
        "He remarked he was joyful": "He expressed his happiness",
        "young one": "child",
        "lady": "woman",
        "large room": "spacious room",
        "glanced": "observed",
        "strolled": "walked slowly"
    }

    reviewed = rewritten_text
    for wrong, fix in review_fixes.items():
        reviewed = reviewed.replace(wrong, fix)

    return reviewed


def review_chapter_file(input_path: str, output_path: str):
    """
    Reads rewritten chapter, reviews it, and saves the final reviewed version.
    """
    with open(input_path, 'r', encoding='utf-8') as f:
        rewritten = f.read()

    reviewed = ai_review_chapter(rewritten)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(reviewed)

    print(f"✅ Chapter reviewed and saved to: {output_path}")


# --- Test the review independently ---
if __name__ == "__main__":
    with open("chapter_sample_rewritten.txt", "r", encoding="utf-8") as f:
        rewritten_text = f.read()

    reviewed_text = ai_review_chapter(rewritten_text)
    print("📘 Final Reviewed Text:\n")
    print(reviewed_text)

    review_chapter_file("chapter_sample_rewritten.txt", "chapter_sample_final.txt")
