## ai_writer/writer.py
from transformers import pipeline, set_seed

generator = pipeline('text-generation', model='gpt2')
set_seed(42)

def rewrite_text(text):
    prompt = "Rewrite this text in a better and expressive way:\n" + text
    generated = generator(prompt, max_length=200, num_return_sequences=1)
    return generated[0]['generated_text'].replace(prompt, "").strip()


def ai_rewrite_chapter(raw_text: str) -> str:
    """
    Simulates AI rewriting of the input chapter text.
    Replace common words to simulate paraphrasing.
    """
    replacements = {
        "said": "remarked",
        "man": "individual",
        "woman": "lady",
        "house": "dwelling",
        "child": "young one",
        "walked": "strolled",
        "looked": "glanced",
        "big": "large",
        "small": "tiny",
        "happy": "joyful"
    }

    rewritten = raw_text
    for word, new_word in replacements.items():
        rewritten = rewritten.replace(f" {word} ", f" {new_word} ")

    return rewritten


def rewrite_chapter_file(input_path: str, output_path: str):
    """
    Reads chapter from input file, rewrites using AI simulation, and saves to output.
    """
    with open(input_path, 'r', encoding='utf-8') as f:
        raw_text = f.read()

    rewritten = ai_rewrite_chapter(raw_text)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(rewritten)

    print(f"✅ Chapter rewritten and saved to: {output_path}")


# --- Run this script directly to test standalone ---
if __name__ == "__main__":
    sample_text = """
    The man walked into the house. He said he was happy to see the child. 
    The woman looked at the big room and smiled.
    """
    print("🔁 Rewritten Text:\n")
    print(ai_rewrite_chapter(sample_text))

    # Optional test with file read/write
    with open("chapter_sample.txt", "w", encoding='utf-8') as f:
        f.write(sample_text)

    rewrite_chapter_file("chapter_sample.txt", "chapter_sample_rewritten.txt")
